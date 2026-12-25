#!/usr/bin/env python3
"""Additive Exp 34 audit check comparing extra34.json (seed 20261221) against
results_by_width_step.csv (seed 20261220) at each width's peak step.

Runs purely on committed files (no external runs/ needed). Confirms exact
point-estimate identity and bounded discrete 8-seed bootstrap jitter (<= 0.50 pp; actual 0.2804 pp).
"""
import csv
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
extra = json.load(open(HERE / "extra34.json"))
rows = {(int(r["width"]), int(r["step"])): r for r in csv.DictReader(open(HERE / "results_by_width_step.csv"))}

max_pt_diff = 0.0
max_ci_diff = 0.0
out = {"peak_seed_comparison": {}}

for w_str, d in extra["peak_by_width"].items():
    w = int(w_str)
    step = int(d["peak_step"])
    r = rows[(w, step)]
    comp = {}
    for side in ("low", "high"):
        pt_e, lo_e, hi_e = d[side]
        pt_m = float(r[f"e_{side}"])
        lo_m = float(r[f"e_{side}_lo"])
        hi_m = float(r[f"e_{side}_hi"])
        pt_diff = abs(pt_e - pt_m)
        lo_diff = abs(lo_e - lo_m)
        hi_diff = abs(hi_e - hi_m)
        max_pt_diff = max(max_pt_diff, pt_diff)
        max_ci_diff = max(max_ci_diff, lo_diff, hi_diff)
        comp[side] = {
            "point_diff_pp": pt_diff,
            "lo_diff_pp": lo_diff,
            "hi_diff_pp": hi_diff,
            "main_seed_20261220": [pt_m, lo_m, hi_m],
            "extra_seed_20261221": [pt_e, lo_e, hi_e],
        }
    out["peak_seed_comparison"][w_str] = {"peak_step": step, **comp}

out["max_point_diff_pp"] = max_pt_diff
out["max_ci_bound_diff_pp"] = max_ci_diff
json.dump(out, open(HERE / "seed_sensitivity34.json", "w"), indent=2)

print(f"max_point_diff_pp={max_pt_diff:.3e}, max_ci_bound_diff_pp={max_ci_diff:.4f}")
if max_pt_diff > 1e-9 or max_ci_diff > 0.50:
    print("SEED_SENSITIVITY_34 FAIL")
    sys.exit(1)
print("SEED_SENSITIVITY_34 PASS")
