#!/usr/bin/env python3
"""Independent verifier for Experiment 37: strict Lean 4 axiom whitelist + 1e-9 split recomputation."""
import json
import math
import pathlib
import re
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

ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def fit_step_law(sub):
    Bs = np.array([r["batch_docs"] for r in sub], dtype=np.float64)
    al = np.array([r["alpha"] for r in sub], dtype=np.float64)
    y = np.array([r["lnT"] for r in sub], dtype=np.float64)
    sol = least_squares(lambda p: np.log(np.exp(p[0]) * Bs + np.exp(p[1]) / al) - y,
                        [math.log(1e5), math.log(1e6)], bounds=([0.0, 0.0], [25.0, 25.0]))
    return float(math.exp(sol.x[0])), float(math.exp(sol.x[1]))


def boot_seed_ci(vals_by_seed, stat_fn, rng_seed, draws=20000):
    seeds = sorted(vals_by_seed.keys())
    rng = np.random.default_rng(rng_seed)
    idx = rng.integers(0, len(seeds), size=(draws, len(seeds)))
    out = [stat_fn([x for i in row for x in vals_by_seed[seeds[i]]]) for row in idx]
    arr = np.asarray(out, dtype=np.float64)
    return [float(np.percentile(arr, 2.5)), float(np.percentile(arr, 97.5))]


def main():
    s37 = json.loads((HERE / "summary37.json").read_text())
    ax_txt = (HERE / "lean/axioms_output_25Dec2026.txt").read_text()
    assert "sorryAx" not in ax_txt
    found = {}
    for line in ax_txt.splitlines():
        m = re.match(r"^'IdentifiabilityLaw\.([^']+)' depends on axioms: \[([^\]]*)\]$", line.strip())
        if m:
            ax = {x.strip() for x in m.group(2).split(",") if x.strip()}
            assert ax <= ALLOWED_AXIOMS, f"Disallowed axioms on {m.group(1)}: {ax - ALLOWED_AXIOMS}"
            found[m.group(1)] = ax
    for thm in s37["lean_theorems"]:
        assert thm in found, f"Missing Lean theorem receipt: {thm}"

    cfg26 = A26.load_config()
    res26 = E26_DIR / "results"
    tab26 = A26.tstar_table(A26.read_runs(res26), cfg26["analysis"]["eps_star"], cfg26["grid"]["T_checkpoints"][-1])
    rows26 = [r for r in A26.subgrid_a_rows(tab26) if r["status"] == 0]
    frozen_b128 = json.loads((res26 / "analysis.json").read_text())["reported"]["law_B128_params"]

    seed_map = {
        "frozen_B128_tobit_to_B16_B64": 37001,
        "frozen_B128_nls_to_B64": 37041,
        "refit_B128_matched_to_B64": 37051,
        "two_batch_B16_B128_to_B64": 37011,
        "two_batch_B16_B64_to_B128": 37021,
        "single_B16_to_B64_B128": 37031,
    }
    rmse_fn = lambda ps: float(np.sqrt(np.mean((np.array([a for a, _ in ps]) - np.array([b for _, b in ps])) ** 2)))
    r2_fn = lambda ps: float(1.0 - np.sum((np.array([a for a, _ in ps]) - np.array([b for _, b in ps])) ** 2) /
                             np.sum((np.array([a for a, _ in ps]) - np.mean([a for a, _ in ps])) ** 2))

    for name, ref in s37["exp26_splits"].items():
        fit_Bs = set(ref["fit_batches"])
        test_Bs = set(ref["test_batches"])
        use_frozen = name.startswith("frozen_")
        all_by_seed, m8_by_seed = defaultdict(list), defaultdict(list)
        for cell in ["M|8", "M|32", "S|8", "S|32"]:
            sz, K = cell.split("|")
            K = int(K)
            tr = [r for r in rows26 if r["size"] == sz and r["K"] == K and r["batch_docs"] in fit_Bs]
            te = [r for r in rows26 if r["size"] == sz and r["K"] == K and r["batch_docs"] in test_Bs]
            s0L, T1 = (frozen_b128[cell]["T0_tokens"] / 128.0, frozen_b128[cell]["T1_tokens"]) if use_frozen else fit_step_law(tr)
            for r in te:
                t_step = s0L * r["batch_docs"]
                pair = (math.log(math.exp(r["lnT"]) / t_step), math.log(1.0 + (T1 / r["alpha"]) / t_step))
                all_by_seed[r["seed"]].append(pair)
                if cell == "M|8":
                    m8_by_seed[r["seed"]].append(pair)
        s0 = seed_map[name]
        for tag, by_s, rk_rmse, rk_r2, ci_rmse, ci_r2, off in [
            ("all4", all_by_seed, "all4_log_rmse", "all4_log_r2", "all4_log_rmse_ci95", "all4_log_r2_ci95", 0),
            ("m8", m8_by_seed, "m8_log_rmse", "m8_log_r2", "m8_log_rmse_ci95", "m8_log_r2_ci95", 2),
        ]:
            pairs = [x for v in by_s.values() for x in v]
            assert abs(rmse_fn(pairs) - ref[rk_rmse]) < 1e-9, f"{name} {tag} rmse mismatch"
            assert abs(r2_fn(pairs) - ref[rk_r2]) < 1e-9, f"{name} {tag} r2 mismatch"
            c_rmse = boot_seed_ci(by_s, rmse_fn, s0 + off)
            c_r2 = boot_seed_ci(by_s, r2_fn, s0 + off + 1)
            for j in range(2):
                assert abs(c_rmse[j] - ref[ci_rmse][j]) < 1e-9, f"{name} {tag} rmse ci mismatch"
                assert abs(c_r2[j] - ref[ci_r2][j]) < 1e-9, f"{name} {tag} r2 ci mismatch"

    cfg29 = A29.load_config()
    cells29 = A29.build_cell_trajectories(cfg29, A29.read_shards(E29_DIR / "results"))
    tab29 = A29.tstar_table(cells29, cfg29["analysis"]["eps_star"], cfg29["grid"]["H4_horizons"][-1])
    rows29 = [r for r in tab29 if r["status"] == 0 and r["batch_docs"] in {16, 128}]
    for cell, ref in s37["exp29_schedule_decomposition"].items():
        sz, K = cell.split("|")
        K = int(K)
        sub_c = [r for r in rows29 if r["size"] == sz and r["K"] == K and r["schedule"] == "constant"]
        sub_k = [r for r in rows29 if r["size"] == sz and r["K"] == K and r["schedule"] == "cosine"]
        s0_c, t1_c = fit_step_law(sub_c)
        s0_k, t1_k = fit_step_law(sub_k)
        assert abs(s0_k / s0_c - ref["s0_cos_over_const"]) < 1e-9, f"exp29 {cell} s0 ratio mismatch"
        assert abs(t1_k / t1_c - ref["T1_cos_over_const"]) < 1e-9, f"exp29 {cell} T1 ratio mismatch"

    print("VERIFY37 PASS (3/3 Lean axiom-whitelisted receipts + 4/4 Exp 26 splits + Exp 29 schedule ratios verified to 1e-9)")


if __name__ == "__main__":
    main()
