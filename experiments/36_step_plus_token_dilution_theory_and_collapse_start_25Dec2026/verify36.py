#!/usr/bin/env python3
"""Independent verification for Experiment 36:
1. Enforces strict Lean 4 axiom whitelist ({propext, Classical.choice, Quot.sound}) on all 9 theorems.
2. Recomputes all 4 collapse splits (point metrics + 20,000-draw seed-block bootstrap 95% CIs) to 1e-9.
"""
import json
import math
import pathlib
import re
import sys
from collections import defaultdict

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E26_DIR = ROOT / "experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1"
sys.path.insert(0, str(E26_DIR))
import analyze26 as A26  # noqa: E402

ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def boot_ci(vals_by_seed, stat_fn, rng_seed, draws=20000):
    seeds = sorted(vals_by_seed.keys())
    rng = np.random.default_rng(rng_seed)
    idx = rng.integers(0, len(seeds), size=(draws, len(seeds)))
    out = []
    for row in idx:
        pts = []
        for i in row:
            pts.extend(vals_by_seed[seeds[i]])
        out.append(stat_fn(pts))
    arr = np.asarray(out, dtype=np.float64)
    return float(np.percentile(arr, 2.5)), float(np.percentile(arr, 97.5))


def log_rmse(pairs):
    err = np.array([math.log(a) - math.log(b) for a, b in pairs], dtype=np.float64)
    return float(np.sqrt(np.mean(err ** 2)))


def log_r2(pairs):
    y = np.array([math.log(a) for a, _ in pairs], dtype=np.float64)
    yh = np.array([math.log(b) for _, b in pairs], dtype=np.float64)
    return float(1.0 - np.sum((y - yh) ** 2) / np.sum((y - np.mean(y)) ** 2))


def main():
    summary = json.loads((HERE / "summary36.json").read_text())
    axioms_txt = (HERE / "lean/axioms_output_25Dec2026.txt").read_text()
    assert "sorryAx" not in axioms_txt, "sorryAx found in Lean axioms output!"

    found = {}
    for line in axioms_txt.splitlines():
        m = re.match(r"^'StepPlusTokenLaw\.([^']+)' depends on axioms: \[([^\]]*)\]$", line.strip())
        if m:
            ax = {x.strip() for x in m.group(2).split(",") if x.strip()}
            assert ax <= ALLOWED_AXIOMS, f"Disallowed axioms on {m.group(1)}: {ax - ALLOWED_AXIOMS}"
            found[m.group(1)] = ax
    for thm in summary["lean_theorems"]:
        assert thm in found, f"Missing Lean theorem receipt: {thm}"

    cfg26 = A26.load_config()
    res26 = E26_DIR / "results"
    runs26 = A26.read_runs(res26)
    tab26 = A26.tstar_table(runs26, cfg26["analysis"]["eps_star"], cfg26["grid"]["T_checkpoints"][-1])
    rows_a = A26.subgrid_a_rows(tab26)
    d26 = json.loads((res26 / "analysis.json").read_text())
    law_params = d26["reported"]["law_B128_params"]

    interior = set(summary["collapse"]["interior_cells"])
    boundary = set(summary["collapse"]["boundary_cells_T1_at_floor"])
    splits = {
        "out_of_sample_B16_B64_interior": (defaultdict(list), 20261225, 20261226),
        "in_sample_B128_interior": (defaultdict(list), 20261227, 20261228),
        "out_of_sample_B16_B64_all4cells": (defaultdict(list), 20261229, 20261230),
        "out_of_sample_B16_B64_M8_boundary": (defaultdict(list), 20261231, 20261232),
    }

    for r in rows_a:
        if r["status"] != 0:
            continue
        cell = f"{r['size']}|{r['K']}"
        p = law_params[cell]
        T_step = p["T0_tokens"] * (r["batch_docs"] / 128.0)
        pair = (math.exp(r["lnT"]) / T_step, 1.0 + (p["T1_tokens"] / r["alpha"]) / T_step)
        if r["batch_docs"] in (16, 64):
            splits["out_of_sample_B16_B64_all4cells"][0][r["seed"]].append(pair)
            if cell in boundary:
                splits["out_of_sample_B16_B64_M8_boundary"][0][r["seed"]].append(pair)
        if cell in interior:
            if r["batch_docs"] in (16, 64):
                splits["out_of_sample_B16_B64_interior"][0][r["seed"]].append(pair)
            else:
                splits["in_sample_B128_interior"][0][r["seed"]].append(pair)

    for name, (by_seed, s_rmse, s_r2) in splits.items():
        ref = summary["collapse"][name]
        flat = [x for v in by_seed.values() for x in v]
        assert len(flat) == ref["n_obs"], f"{name} n_obs mismatch"
        rmse = log_rmse(flat)
        r2 = log_r2(flat)
        rmse_ci = boot_ci(by_seed, log_rmse, s_rmse)
        r2_ci = boot_ci(by_seed, log_r2, s_r2)
        assert abs(rmse - ref["log_rmse"]) < 1e-9, f"{name} rmse mismatch"
        assert abs(r2 - ref["log_r2"]) < 1e-9, f"{name} r2 mismatch"
        for j in range(2):
            assert abs(rmse_ci[j] - ref["log_rmse_ci95"][j]) < 1e-9, f"{name} rmse_ci[{j}] mismatch"
            assert abs(r2_ci[j] - ref["log_r2_ci95"][j]) < 1e-9, f"{name} r2_ci[{j}] mismatch"

    print("VERIFY36 PASS (9/9 Lean axiom-whitelisted receipts + 4/4 collapse splits & CIs verified to 1e-9)")


if __name__ == "__main__":
    main()
