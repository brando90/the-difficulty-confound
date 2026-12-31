"""Reconcile Experiment 30's published receipts and an optional local Wave 4 harvest."""

from argparse import ArgumentParser
from datetime import datetime
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "wave4"))
import inventory as inv

# Both submissions used the combined main-tier registry in the launch checkpoint.
ARRAYS = {
    "57067274": ("tdc_g1g2", (10, 11, 13, 14, 37, 38, 40, 41, 43, 44, 45, 47, 48)),
    "57067278": ("tdc_g3", (*range(9), *range(15, 36))),
}
COORDINATION = {
    "as_of_pacific": "12-31-2026 13:47–13:48",
    "complete": 22,
    "total": 49,
    "failed": 0,
    "queued": 27,
    "task_ids_and_digests_supplied": False,
}
TASK = re.compile(r"(\d+)_(?:(\d+)|\[([\d,-]+)(?:%\d+)?\])")


def read_receipt(paths):
    matches = []
    for path in paths:
        data = inv.files_from(path).get("receipt.json")
        if data is not None:
            matches.append(json.loads(data))
    inv.check(len(matches) == 1, "expected one harvest receipt")
    return matches[0]


def queue_states(lines):
    states = {}
    for line in lines:
        task, name, state, *_ = line.split()
        match = TASK.fullmatch(task)
        inv.check(match is not None and match[1] in ARRAYS, f"unknown array task: {task}")
        array, single, group = match.groups()
        expected_name, submitted = ARRAYS[array]
        inv.check(name == expected_name, f"unexpected job name: {line}")
        for item in (single or group).split(","):
            first, _, last = item.partition("-")
            indices = range(int(first), int(last or first) + 1)
            inv.check(bool(indices), f"reversed index range: {item}")
            for index in indices:
                key = f"{array}_{index}"
                inv.check(index in submitted and key not in states, f"unsubmitted or duplicate task: {key}")
                states[key] = state
    return states


def task_ledger(specs, receipt):
    order = sorted(specs)
    queue = queue_states(receipt["queue"])
    tasks = {}
    for array, (_, indices) in ARRAYS.items():
        for index in indices:
            key = f"{array}_{index}"
            rid = order[index]
            spec = specs[rid]
            status = "UNACCOUNTED"
            for field, label in (("claimed", "CLAIMED"), ("failed", "FAILED"), ("done", "DONE")):
                if rid in receipt[field]:
                    status = label
            if status == "UNACCOUNTED" and key in queue:
                status = "IN_QUEUE"
            tasks[key] = {
                "run_id": rid, "seed": spec["seed"], "arms": spec["used_by"],
                "artifact_status": status, "queue_state": queue.get(key),
            }
    submitted = {task["run_id"] for task in tasks.values()}
    inv.check(len(submitted) == len(tasks), "overlapping submissions")
    earlier = set(specs) - submitted
    inv.check(len(earlier) == 6 and earlier <= receipt["done"].keys(), "missing pre-array runs")
    return tasks


def coverage(specs, rows, done):
    by_plan = {}
    for plan in inv.runs.ALL_PLANS:
        arms = {}
        for rid, spec in specs.items():
            for tag in spec["used_by"]:
                tag_plan, arm = tag.split(":")
                if tag_plan == plan and spec["kind"] == "train":
                    arm_status = arms.setdefault(arm, {"complete_seeds": [], "missing_seeds": []})
                    field = "complete_seeds" if rid in done else "missing_seeds"
                    arm_status[field].append(spec["seed"])
        by_plan[plan] = arms
    return {"done": len(done), "rows": sum(len(rows[rid]) for rid in done), "arms_by_plan": by_plan}


def compare_receipts(previous, current):
    inv.check(datetime.fromisoformat(current["as_of_utc"]) >= datetime.fromisoformat(previous["as_of_utc"]),
              "harvest predates published cutoff")
    for field in ("revision", "poetry_sha256", "poetry_ids"):
        inv.check(previous[field] == current[field], f"changed harvest provenance: {field}")
    for rid, digest in previous["done"].items():
        inv.check(current["done"].get(rid) == digest, f"lost or changed verified run: {rid}")
    return sorted(current["done"].keys() - previous["done"].keys())


def reconcile(raw=None):
    pins = json.loads((inv.HERE / "ARTIFACT_SHA256.json").read_text())
    for name in ("raw/part00.tar.xz", "raw/part01.tar.xz", "cutoff.tar.xz", "inventory.json"):
        inv.check(inv.digest((inv.HERE / name).read_bytes()) == pins[name], f"published checksum: {name}")
    published_raw = inv.HERE / "raw"
    earlier = read_receipt([published_raw / "part00.tar.xz"])
    cutoff = read_receipt([inv.HERE / "cutoff.tar.xz"])
    inv.check(not compare_receipts(earlier, cutoff), "new runs between Wave 4 receipts")
    inv.check({k: v for k, v in earlier.items() if k != "as_of_utc"}
              == {k: v for k, v in cutoff.items() if k != "as_of_utc"}, "Wave 4 receipts differ")

    published, specs, rows, _ = inv.load()
    inv.check(published == json.loads((inv.HERE / "inventory.json").read_text()), "published inventory differs")
    old_done = cutoff["done"].keys() - set(published["new_ids"])
    before = coverage(specs, rows, old_done)
    wave4 = coverage(specs, rows, cutoff["done"])
    baseline = json.loads((EXP / "summary30.json").read_text())
    inv.check(before["done"] == baseline["n_done_registry"]
              and before["rows"] == baseline["total_unique_metric_rows"], "baseline count mismatch")
    for plan, progress in baseline["plan_progress"].items():
        expected = {rid for rid in old_done if any(tag.startswith(plan + ":") for tag in specs[rid]["used_by"])}
        inv.check(expected == set(progress["done_run_ids"]), f"baseline {plan} IDs differ")

    tasks = task_ledger(specs, cutoff)
    pending = {task["run_id"] for task in tasks.values() if task["queue_state"] == "PENDING"}
    inv.check(pending == set(published["missing"]), "Wave 4 queue does not account for missing runs")
    inv.check(
        (wave4["done"], len(specs), len(cutoff["failed"]), len(pending))
        == tuple(COORDINATION[key] for key in ("complete", "total", "failed", "queued")),
        "coordination counts conflict with Wave 4 totals",
    )

    current, progress = cutoff, published
    delta = []
    if raw is not None:
        current = read_receipt(sorted(raw.glob("part*.tar.xz")))
        delta = compare_receipts(cutoff, current)
        progress, _, rows, _ = inv.load(raw)
        tasks = task_ledger(specs, current)

    report = {
        "launch_revision": inv.REV,
        "coordination_counts_only": COORDINATION,
        "baseline_12_29": before,
        "wave4": {
            **wave4, "receipt_utc": earlier["as_of_utc"], "cutoff_utc": cutoff["as_of_utc"],
            "new_run_ids_since_baseline": published["new_ids"],
        },
        "selected_snapshot": {
            **coverage(specs, rows, current["done"]), "receipt_utc": current["as_of_utc"],
            "source": "supplied local harvest" if raw is not None else "published Wave 4 cutoff",
            "new_run_ids_since_wave4": delta, "frozen_plan_status": progress["gates"],
            "plan_progress": progress["plan_progress"],
        },
        "array_tasks": tasks,
        "eligible_for_plan_verifiers": len(current["done"]) == len(specs),
    }
    return report, current["done"]


def run_plan_verifiers(out_root, report_dir, done, manifest=inv.MANIFEST):
    expected = {s["run_id"] for s in inv.runs.expand("main", inv.runs.ALL_PLANS)}
    inv.check(done.keys() == expected, "all 49 verified runs are required before invoking any plan")
    for rid, sha in sorted(done.items()):
        run = inv.runs.run_dir(out_root, rid)
        inv.check((run / "DONE").read_text().split() == [sha, "metrics.jsonl"]
                  and inv.digest((run / "metrics.jsonl").read_bytes()) == sha, f"local run differs: {rid}")

    report_dir.mkdir(exist_ok=False)
    data_root = report_dir / "data"
    version_dir = data_root / inv.runs.load_suite()["data_version"]
    version_dir.mkdir(parents=True)
    (version_dir / "manifest.json").write_bytes(manifest.read_bytes())
    env = {**os.environ, "MPLCONFIGDIR": str(report_dir / ".matplotlib"), "PYTHONDONTWRITEBYTECODE": "1"}
    for plan in inv.runs.ALL_PLANS:
        folder = report_dir / plan
        folder.mkdir()
        args = ["--tier", "main", "--out-root", str(out_root), "--report-dir", str(folder)]
        if plan == "g3":
            args += ["--data-root", str(data_root)]
        with (folder / "analyze.log").open("x") as log:
            subprocess.run([sys.executable, str(inv.runs.PLAN_DIRS[plan] / "analyze.py"), *args],
                           env=env, stdout=log, stderr=subprocess.STDOUT, check=True)
        verification = subprocess.run(
            [sys.executable, str(inv.runs.COMMON / "verify.py"), "--plan", plan, *args],
            env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        )
        (folder / "verify.log").write_text(verification.stdout)
        inv.check(verification.returncode == 0 and verification.stdout.splitlines()[-1:] == ["VERIFY PASS"],
                  f"{plan} verification failed; see {folder / 'verify.log'}")
    (report_dir / "VERIFIED").write_text("g1\ng2\ng3\n")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--harvest", type=Path, help="local part*.tar.xz files from an authorized harvest")
    parser.add_argument("--verify-out-root", type=Path, help="authorized local tree containing runs/<id>")
    parser.add_argument("--report-dir", type=Path, help="unused output directory for the original verifiers")
    args = parser.parse_args()
    if bool(args.verify_out_root) != bool(args.report_dir):
        parser.error("--verify-out-root and --report-dir must be supplied together")
    try:
        report, done = reconcile(args.harvest)
        print(json.dumps(report, indent=2), flush=True)
        if args.verify_out_root:
            run_plan_verifiers(args.verify_out_root, args.report_dir, done)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"wave5: {exc}\n")


if __name__ == "__main__":
    main()
