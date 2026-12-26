#!/usr/bin/env python3
"""Experiment 37: Zero-leakage batch-split identifiability & two-batch anchor evaluation on Exp 26
(all 4 cells including M|8) + Exp 29 constant vs. cosine schedule decomposition.
"""
import json
import math
import pathlib
import sys
from collections import defaultdict

import numpy as np
from scipy.optimize import least_squares

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E26_DIR = ROOT / "experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1"
E29_DIR = ROOT / "experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1"
sys.path.insert(0, str(E26_DIR))
sys.path.insert(0, str(E29_DIR))
import analyze26 as A26  # noqa: E402
import analyze29 as A29  # noqa: E402


def fit_step_law(sub):
    Bs = np.array([r["batch_docs"] for r in sub], dtype=np.float64)
    al = np.array([r["alpha"] for r in sub], dtype=np.float64)
    y = np.array([r["lnT"] for r in sub], dtype=np.float64)

    def resid(p):
        return np.log(np.exp(p[0]) * Bs + np.exp(p[1]) / al) - y

    sol = least_squares(resid, [math.log(1e5), math.log(1e6)], bounds=([0.0, 0.0], [25.0, 25.0]))
    return float(math.exp(sol.x[0])), float(math.exp(sol.x[1]))


def boot_seed_ci(vals_by_seed, stat_fn, rng_seed, draws=20000):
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
    return [float(np.percentile(arr, 2.5)), float(np.percentile(arr, 97.5))]


def log_rmse(pairs):
    err = np.array([a - b for a, b in pairs], dtype=np.float64)
    return float(np.sqrt(np.mean(err ** 2)))


def log_r2(pairs):
    y = np.array([a for a, _ in pairs], dtype=np.float64)
    yh = np.array([b for _, b in pairs], dtype=np.float64)
    return float(1.0 - np.sum((y - yh) ** 2) / np.sum((y - np.mean(y)) ** 2))


def main():
    cfg26 = A26.load_config()
    res26 = E26_DIR / "results"
    runs26 = A26.read_runs(res26)
    tab26 = A26.tstar_table(runs26, cfg26["analysis"]["eps_star"], cfg26["grid"]["T_checkpoints"][-1])
    rows26 = [r for r in A26.subgrid_a_rows(tab26) if r["status"] == 0]
    d26 = json.loads((res26 / "analysis.json").read_text())
    frozen_b128 = d26["reported"]["law_B128_params"]

    cells = ["M|8", "M|32", "S|8", "S|32"]
    split_specs = [
        ("frozen_B128_tobit_to_B16_B64", {128}, {16, 64}, True, 37001),
        ("frozen_B128_nls_to_B64", {128}, {64}, True, 37041),
        ("refit_B128_matched_to_B64", {128}, {64}, False, 37051),
        ("two_batch_B16_B128_to_B64", {16, 128}, {64}, False, 37011),
        ("two_batch_B16_B64_to_B128", {16, 64}, {128}, False, 37021),
        ("single_B16_to_B64_B128", {16}, {64, 128}, False, 37031),
    ]

    exp26_splits = {}
    for name, fit_Bs, test_Bs, use_frozen, seed0 in split_specs:
        all_by_seed = defaultdict(list)
        m8_by_seed = defaultdict(list)
        per_cell = {}
        for cell in cells:
            sz, K = cell.split("|")
            K = int(K)
            tr = [r for r in rows26 if r["size"] == sz and r["K"] == K and r["batch_docs"] in fit_Bs]
            te = [r for r in rows26 if r["size"] == sz and r["K"] == K and r["batch_docs"] in test_Bs]
            if use_frozen:
                s0L = frozen_b128[cell]["T0_tokens"] / 128.0
                T1 = frozen_b128[cell]["T1_tokens"]
            else:
                s0L, T1 = fit_step_law(tr)
            c_pairs = []
            for r in te:
                t_step = s0L * r["batch_docs"]
                y_obs = math.log(math.exp(r["lnT"]) / t_step)
                y_hat = math.log(1.0 + (T1 / r["alpha"]) / t_step)
                pair = (y_obs, y_hat)
                c_pairs.append(pair)
                all_by_seed[r["seed"]].append(pair)
                if cell == "M|8":
                    m8_by_seed[r["seed"]].append(pair)
            per_cell[cell] = {
                "s0L": s0L,
                "T1": T1,
                "n_obs": len(c_pairs),
                "log_rmse": log_rmse(c_pairs),
                "log_r2": log_r2(c_pairs),
            }
        all_flat = [x for v in all_by_seed.values() for x in v]
        m8_flat = [x for v in m8_by_seed.values() for x in v]
        exp26_splits[name] = {
            "fit_batches": sorted(fit_Bs),
            "test_batches": sorted(test_Bs),
            "n_obs_all4": len(all_flat),
            "all4_log_rmse": log_rmse(all_flat),
            "all4_log_rmse_ci95": boot_seed_ci(all_by_seed, log_rmse, seed0),
            "all4_log_r2": log_r2(all_flat),
            "all4_log_r2_ci95": boot_seed_ci(all_by_seed, log_r2, seed0 + 1),
            "m8_n_obs": len(m8_flat),
            "m8_log_rmse": log_rmse(m8_flat),
            "m8_log_rmse_ci95": boot_seed_ci(m8_by_seed, log_rmse, seed0 + 2),
            "m8_log_r2": log_r2(m8_flat),
            "m8_log_r2_ci95": boot_seed_ci(m8_by_seed, log_r2, seed0 + 3),
            "per_cell": per_cell,
        }

    cfg29 = A29.load_config()
    cells29 = A29.build_cell_trajectories(cfg29, A29.read_shards(E29_DIR / "results"))
    tab29 = A29.tstar_table(cells29, cfg29["analysis"]["eps_star"], cfg29["grid"]["H4_horizons"][-1])
    rows29 = [r for r in tab29 if r["status"] == 0 and r["batch_docs"] in {16, 128}]
    exp29_sched = {}
    for cell in sorted({f"{r['size']}|{r['K']}" for r in rows29}):
        sz, K = cell.split("|")
        K = int(K)
        sub_c = [r for r in rows29 if r["size"] == sz and r["K"] == K and r["schedule"] == "constant"]
        sub_k = [r for r in rows29 if r["size"] == sz and r["K"] == K and r["schedule"] == "cosine"]
        s0_c, t1_c = fit_step_law(sub_c)
        s0_k, t1_k = fit_step_law(sub_k)
        exp29_sched[cell] = {
            "n_const": len(sub_c),
            "n_cos": len(sub_k),
            "s0L_const": s0_c,
            "T1_const": t1_c,
            "s0L_cos": s0_k,
            "T1_cos": t1_k,
            "s0_cos_over_const": s0_k / s0_c,
            "T1_cos_over_const": t1_k / t1_c,
        }

    summary = {
        "experiment": "37_two_batch_anchor_identifiability_start_25Dec2026",
        "study_type": "machine_checked_lean4_identifiability_and_secondary_two_batch_anchor",
        "ci_note": "20,000-draw 3-seed block bootstrap conditional on fixed train-split fits; covers S (3.3M) and M (25.4M) models.",
        "lean_theorems": [
            "T6a_sensitivity_ratio",
            "T6b_inverse_elasticity_amplification",
            "T7_two_point_unique_identification",
        ],
        "exp26_splits": exp26_splits,
        "exp29_schedule_decomposition": exp29_sched,
    }
    (HERE / "summary37.json").write_text(json.dumps(summary, indent=2) + "\n")
    for k, v in exp26_splits.items():
        print(f"{k}: all4 n={v['n_obs_all4']} rmse={v['all4_log_rmse']:.3f} r2={v['all4_log_r2']:.3f} | "
              f"M|8 rmse={v['m8_log_rmse']:.3f} r2={v['m8_log_r2']:.3f}")
    for cell, v in exp29_sched.items():
        print(f"exp29 {cell}: s0_ratio={v['s0_cos_over_const']:.3f} T1_ratio={v['T1_cos_over_const']:.3f} "
              f"(n_const={v['n_const']}, n_cos={v['n_cos']})")


if __name__ == "__main__":
    main()
