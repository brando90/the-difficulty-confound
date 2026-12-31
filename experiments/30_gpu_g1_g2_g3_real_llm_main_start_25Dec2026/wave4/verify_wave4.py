"""Independent replay of Wave 4 from the raw archives, without importing analyze."""
from collections import defaultdict
from hashlib import sha256
import json
import math
from pathlib import Path
import sys
import tarfile

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP))
import verify30


def same(actual, expected, path="root"):
    if isinstance(expected, dict):
        assert actual.keys() == expected.keys(), path
        for k in expected:
            same(actual[k], expected[k], path + "." + k)
    elif isinstance(expected, (list, tuple)):
        assert len(actual) == len(expected), path
        for i, item in enumerate(expected):
            same(actual[i], item, f"{path}[{i}]")
    elif isinstance(expected, (float, np.floating)):
        assert math.isclose(actual, expected, rel_tol=1e-10, abs_tol=1e-11), (path, actual, expected)
    else:
        assert actual == expected, path


def read_inputs():
    plans = verify30._indep_expected_plan_rids()
    targets = set.union(*plans.values())
    assert len(targets) == 49
    previous = EXP / "raw/metrics_21of49.tar.xz"
    assert sha256(previous.read_bytes()).hexdigest() == json.loads((EXP / "ARTIFACT_SHA256.json").read_text())[
        "raw/metrics_21of49.tar.xz"]
    marker = {}
    with tarfile.open(HERE / "raw/part00.tar.xz") as archive:
        receipt = json.load(archive.extractfile("receipt.json"))
    assert receipt["poetry_sha256"] == json.loads((EXP / "raw/data_manifest.json").read_text())[
        "evals"]["poetry_heldout"]["sha256"]
    assert len(set(receipt["poetry_ids"])) == 1000
    books = np.array([int(i.split("-")[1]) for i in receipt["poetry_ids"]])
    assert len(set(books)) == 15
    rows, new, n = defaultdict(dict), [], 0
    lengths = None
    for path in [previous, *sorted((HERE / "raw").glob("part*.tar.xz"))]:
        with tarfile.open(path) as archive:
            for name in archive.getnames():
                if not name.endswith("/metrics.jsonl"):
                    continue
                rid = name.split("/")[1]
                assert rid in targets and rid not in marker
                if path != previous:
                    new.append(rid)
                raw = archive.extractfile(name).read()
                marker[rid] = sha256(raw).hexdigest()
                assert archive.extractfile(f"runs/{rid}/DONE").read().decode().split()[0] == marker[rid]
                grid = [json.loads(line) for line in raw.splitlines()]
                is_base = rid.endswith("__base")
                generative = rid in plans["g1"] | plans["g2"]
                assert len(grid) == (10 if is_base else 65 if generative else 56)
                assert len({(r["kind"], r["set"], r["step"]) for r in grid}) == len(grid)
                n += len(grid)
                if rid not in plans["g2"]:
                    continue
                final, = [r for r in grid if r["set"] == "poetry_heldout" and r["step"] == (0 if is_base else 610)]
                if lengths is None:
                    lengths = final["bytes"]
                assert lengths == final["bytes"] and len(lengths) == len(final["per_item"]) == 1000
                tag = {"base": "base", "L1_gradeschool1": "E", "L3_olympiad1": "H",
                       "web1": "N", "poetry1": "P"}[rid.split("__")[1]]
                rows[tag][0 if is_base else int(rid[-1])] = np.array(final["per_item"])
    assert marker == receipt["done"] and len(marker) == 21 + len(new)
    missing = sorted(targets - marker.keys())
    assert 0 < len(missing) < 49, "This is an interim report. Use the frozen plan verifiers at completion."
    progress = dict(as_of_utc=receipt["as_of_utc"], n_done_registry=len(marker), n_total_registry=49,
                    n_pending_registry=len(missing), n_failed_registry=len(receipt["failed"]),
                    missing=missing, failed=receipt["failed"], claimed=receipt["claimed"], queue=receipt["queue"],
                    plan_progress={k: dict(n_done=len(v & marker.keys()), n_total=len(v)) for k, v in plans.items()},
                    new_ids=sorted(new), total_unique_metric_rows=n,
                    gates=dict.fromkeys("A1 A2 A_crossover A3a A3b B1 B2 C1 C2".split(),
                                        f"NOT_ESTABLISHED_PENDING_{len(missing)}_OF_49"))
    same(json.loads((HERE / "inventory.json").read_text()), progress)
    return progress, rows, np.array(lengths), books


def check_stats(summary):
    progress, x, sizes, books = read_inputs()
    seeds = sorted(x["P"].keys() & x["H"].keys() & x["E"].keys())
    web = sorted(set(seeds) & x["N"].keys())
    base = x["base"][0]

    def loss(tag, matched):
        return np.average(np.mean([x[tag][s] for s in matched], axis=0), weights=sizes)

    arms = {}
    for tag, subset in (("H", seeds), ("E", seeds), ("base", [0]), ("P", seeds), ("N", web)):
        if subset:
            value = loss(tag, subset)
            arms[tag] = {"loss": value, "gain": loss("base", [0]) - value}

    # Accumulate contrasts in bits before dividing. Reuse the same whole units
    # in each contrast. No ratios of per-document or per-book ratios.
    raw = np.array([[(base - x["P"][s]) * sizes, (base - x["H"][s]) * sizes,
                     (x["E"][s] - x["H"][s]) * sizes] for s in seeds])

    def ratios(sums, nbytes):
        den, num1, num2 = sums
        return {"D": den / nbytes, "B1": num1 / den if den > 0 else None,
                "B2": num2 / den if den > 0 else None}

    def sample(grouped):
        units = books if grouped else np.arange(len(sizes))
        _, idx = np.unique(units, return_inverse=True)
        count = max(idx) + 1
        repeats = 20000 if grouped else 10000
        rng = np.random.default_rng(20261230 if grouped else 20261018)
        selections = rng.integers(count, size=(repeats, count))
        results = []
        for selected in selections:
            # Convert the sampled labels to multiplicities for direct dot products.
            weights = np.bincount(selected, minlength=count)[idx]
            pooled = raw
            if grouped and len(seeds) > 1:
                pooled = raw[rng.integers(len(seeds), size=len(seeds))]
            results.append(ratios((pooled @ weights).mean(axis=0), sizes @ weights))
        bad = sum(r["D"] <= 0 for r in results)
        out = dict(draws=repeats, nonpositive_D=bad)
        for key in ("D", "B1", "B2"):
            if bad and key != "D":
                out[key] = None
                continue
            vals = [r[key] for r in results]
            out[key] = {"ci95": list(np.quantile(vals, [.025, .975]))}
            if grouped and key != "D":
                out[key]["ci97.5"] = list(np.quantile(vals, [.0125, .9875]))
        return out

    leave = [ratios(raw.mean(axis=0) @ (books != b), sizes @ (books != b)) for b in set(books)]
    spans = {}
    for k in ("D", "B1", "B2"):
        vs = [v[k] for v in leave]
        spans[k] = None if None in vs else [min(vs), max(vs)]
    gap = loss("E", range(3)) - loss("H", range(3))
    threshold = 20 * gap if gap > 0 else None
    remaining = None
    if threshold is not None and len(seeds) < 3:
        remaining = (3 * threshold - sum(loss("base", [0]) - loss("P", [s]) for s in seeds)) / (3 - len(seeds))
    expected = dict(inventory=progress, arms=arms, matched_seeds=seeds, web_seeds=web,
                    n_passages=1000, n_books=15, bytes=int(sum(sizes)),
                    point=ratios(raw.sum(axis=2).mean(axis=0), sizes.sum()),
                    document=sample(False), book=sample(True), leave_one_book_out=spans,
                    sensitivity=dict(E_minus_H_bpb_all_seeds=gap, **{"target_D_at_B2_0.05": threshold},
                                     required_mean_remaining_gain=remaining))
    same(summary, expected)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Verification requires Python assertions")
    hashes = json.loads((HERE / "ARTIFACT_SHA256.json").read_text())
    for path, sha in hashes.items():
        assert sha256((HERE / path).read_bytes()).hexdigest() == sha, path
    receipt = json.loads((HERE / "summary.json").read_text())
    check_stats(receipt)
    print("PASS: independent registry, row counts, all point estimates, denominators, intervals and sensitivity")
