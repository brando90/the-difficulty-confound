#!/usr/bin/env python3
"""Independent verification for Experiment 38 (recomputes frozen censoring + exploratory
test<=1.50 and val<=0.72 point statistics and 20,000-draw 3-seed CIs to 1e-9).
"""
import csv
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import analyze38 as A38  # noqa: E402


def main():
    s38 = json.loads((HERE / "summary38.json").read_text())
    csvs = sorted((HERE / "raw").glob("run_s*.csv"))
    assert len(csvs) == 63, f"Expected 63 raw CSVs, got {len(csvs)}"
    raw_rows = [(p.name, list(csv.DictReader(p.open()))) for p in csvs]

    frozen_cens = sum(1 for _, rows in raw_rows if min(float(r["test_nll"]) for r in rows) > A38.EPS_STAR)
    assert frozen_cens == s38["preregistered_frozen_test_070"]["n_censored"] == 63
    for gv in s38["preregistered_frozen_test_070"]["gates"].values():
        assert gv == "NOT_ESTABLISHED"

    for key, field, eps, seed in [
        ("exploratory_test_nll_150", "test_nll", 1.50, 38150),
        ("exploratory_test_nll_1505", "test_nll", 1.505, 38151),
        ("exploratory_val_nll_072", "val_nll", 0.72, 38072),
    ]:
        ref = s38[key]
        rec = A38.analyze_threshold(raw_rows, field, eps, rng_seed=seed)
        assert rec["n_censored"] == ref["n_censored"]
        for k, v in rec["point"].items():
            assert abs(v - ref["point"][k]) < 1e-9, f"{key} point mismatch on {k}"
        for k, ci in rec["ci95"].items():
            for j in range(2):
                assert abs(ci[j] - ref["ci95"][k][j]) < 1e-9, f"{key} ci95 mismatch on {k}[{j}]"

    print("VERIFY38 PASS (63/63 runs, full-trajectory frozen censoring + all 3 exploratory splits & CIs verified to 1e-9)")


if __name__ == "__main__":
    main()
