"""Reassemble the frozen archive plus a delta without extracting any paths."""
import hashlib
import json
import math
from pathlib import Path
import re
import sys
import tarfile

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent / "gpu/common"))
import runs

BASE = EXP / "raw/metrics_21of49.tar.xz"
MANIFEST = EXP / "raw/data_manifest.json"
MAN_SHA = "168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997"
OLD_SHA = "3c480024d98a91e8ea977f8603e9e36200da32a2999f62abae1fc22b003dfb3d"
REV = "a119c5d9d1bb18ec7b1f36d9928a9464486e80fd"
GATES = ("A1", "A2", "A_crossover", "A3a", "A3b", "B1", "B2", "C1", "C2")
NAMES = ("spec.json", "summary.json", "metrics.jsonl", "DONE")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check(ok, why):
    if not ok:
        raise ValueError(why)


def files_from(path):
    with tarfile.open(path, "r:xz") as archive:
        files = {}
        for entry in archive:
            if entry.isdir():
                continue
            check(entry.isfile() and entry.name not in files, f"duplicate or non-file {entry.name}")
            files[entry.name] = archive.extractfile(entry).read()
        return files


def validate(spec, files, receipt, evals):
    rid = spec["run_id"]
    actual = json.loads(files["spec.json"])
    # Some shared runs were launched by g1 alone. Only routing differs.
    tags = set(actual.pop("used_by"))
    check(tags and tags <= set(spec["used_by"]), rid + " routing")
    check(actual == {k: v for k, v in spec.items() if k != "used_by"}, rid + " spec")
    info = json.loads(files["summary.json"])
    check(info["run_id"] == rid and info["data_manifest_sha256"] == MAN_SHA, rid + " provenance")
    check(info["gpu"] == "NVIDIA H100 80GB HBM3" and info["torch"] == "2.6.0+cu124", rid + " device")
    if spec["kind"] == "train":
        check(info["tokens"] == 39976960 and set(info["realized_shares"]) == set(spec["mixture"])
              and all(abs(info["realized_shares"][k] - v) <= .01 for k, v in spec["mixture"].items()),
              rid + " budget or mixture")
    sha = digest(files["metrics.jsonl"])
    check(files["DONE"].decode().split() == [sha, "metrics.jsonl"] and receipt == sha, rid + " DONE")
    grid = {(i, key, "bpb") for i in spec["ckpt_steps"] for key in evals if key != "hellaswag"}
    grid.update((i, key, "mc" if key == "hellaswag" else "acc")
                for i in spec["gen_steps"] for key in ("gsm8k", "math500", "hellaswag"))
    rows = {}
    for line in files["metrics.jsonl"].splitlines():
        row = json.loads(line)
        key = (row["step"], row["set"], row["kind"])
        check(key in grid and key not in rows, f"{rid} duplicate/unexpected {key}")
        n = evals[row["set"]]["n"]
        check(row["n"] == n and row["tokens"] == 65536 * row["step"], rid + " n/tokens")
        if row["kind"] == "bpb":
            b, a = row["bytes"], row["per_item"]
            check(len(a) == len(b) == n and all(isinstance(x, int) and x > 0 for x in b)
                  and all(math.isfinite(x) and x >= 0 for x in a), rid + " items")
            metric = sum(x*y for x, y in zip(a, b)) / sum(b)
            archived = row["bpb"]
        else:
            check(len(row["correct"]) == n and set(row["correct"]) <= {0, 1}, rid + " labels")
            metric = sum(row["correct"]) / n
            archived = row["acc_norm" if key[2] == "mc" else "acc"]
        check(abs(metric - archived) < 1e-6, f"{rid} aggregate {key}")
        rows[key] = row
    check(grid == rows.keys(), rid + " missing rows")
    return rows


def load(raw=HERE / "raw"):
    check(digest(BASE.read_bytes()) == OLD_SHA and digest(MANIFEST.read_bytes()) == MAN_SHA, "old archive")
    evals = json.loads(MANIFEST.read_bytes())["evals"]
    files = files_from(BASE)
    check(files.pop("data_manifest.json") == MANIFEST.read_bytes(), "manifest")
    old_ids = {p.split("/")[1] for p in files if p.endswith("/DONE")}
    check(len(old_ids) == 21, "baseline")
    for path in sorted(raw.glob("part*.tar.xz")):
        incoming = files_from(path)
        check(not files.keys() & incoming.keys(), "overlapping runs or receipts")
        files.update(incoming)
    receipt = json.loads(files.pop("receipt.json"))
    check(receipt["revision"] == REV and receipt["poetry_sha256"] == evals["poetry_heldout"]["sha256"],
          "evaluation provenance")
    ids = receipt["poetry_ids"]
    check(len(set(ids)) == len(ids) == 1000 and all(re.fullmatch(r"gut-\d+-\d+", s) for s in ids),
          "poetry document identifiers")
    books = [int(x.split("-")[1]) for x in ids]
    check(len(set(books)) == 15, "book count")
    specs = {s["run_id"]: s for s in runs.expand("main", runs.ALL_PLANS)}
    done = set(receipt["done"])
    check(len(specs) == 49 and old_ids <= done <= specs.keys(), "unknown or lost runs")
    check(set(receipt["failed"] + receipt["claimed"]) <= specs.keys() - done, "conflicting states")
    rows = {}
    for rid in sorted(done):
        payload = {k: files.pop(f"runs/{rid}/{k}") for k in NAMES}
        rows[rid] = validate(specs[rid], payload, receipt["done"][rid], evals)
    check(not files, f"unexpected archive entries {list(files)[:3]}")
    base = rows["qwen2.5-0.5b__base"]
    for rid, grid in rows.items():
        for (_, key, kind), row in grid.items():
            if kind == "bpb":
                check(row["bytes"] == base[0, key, kind]["bytes"], rid + " byte alignment")
    missing = sorted(specs.keys() - done)
    plans = {}
    for plan in runs.ALL_PLANS:
        targets = {rid for rid, spec in specs.items() if any(tag.startswith(plan + ":") for tag in spec["used_by"])}
        plans[plan] = {"n_done": len(targets & done), "n_total": len(targets)}
    state = f"NOT_ESTABLISHED_PENDING_{len(missing)}_OF_49" if missing else "PENDING_FINAL_VERIFICATION"
    progress = dict(as_of_utc=receipt["as_of_utc"], n_done_registry=len(done), n_total_registry=len(specs),
                    n_pending_registry=len(missing), n_failed_registry=len(receipt["failed"]),
                    missing=missing, failed=receipt["failed"], claimed=receipt["claimed"], queue=receipt["queue"],
                    plan_progress=plans, new_ids=sorted(done-old_ids), gates=dict.fromkeys(GATES, state),
                    total_unique_metric_rows=sum(map(len, rows.values())))
    return progress, specs, rows, books


if __name__ == "__main__":
    print(json.dumps(load()[0], indent=2))
