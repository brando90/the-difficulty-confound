#!/usr/bin/env python3
"""Experiment 36: Secondary empirical master-curve collapse of Exp 26 under the Lean-verified
step-plus-token dilution law T*(B, alpha) = S0*L*B + T1/alpha, plus publication-grade
Figures 2 and 3 for paper_latex_and_notes/icml2027/.
"""
import json
import math
import pathlib
import sys
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E26_DIR = ROOT / "experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1"
sys.path.insert(0, str(E26_DIR))
import analyze26 as A26  # noqa: E402


def boot_seed_ci(vals_by_seed: dict, stat_fn, draws: int = 20000, rng_seed: int = 20261225):
    seeds = sorted(vals_by_seed.keys())
    n_s = len(seeds)
    rng = np.random.default_rng(rng_seed)
    idx = rng.integers(0, n_s, size=(draws, n_s))
    est = []
    for row in idx:
        pts = []
        for i in row:
            pts.extend(vals_by_seed[seeds[i]])
        est.append(stat_fn(pts))
    arr = np.asarray(est, dtype=np.float64)
    return float(np.percentile(arr, 2.5)), float(np.percentile(arr, 97.5))


def log_rmse(pts):
    err = np.array([math.log(y_obs) - math.log(y_hat) for (_, y_obs, y_hat) in pts], dtype=np.float64)
    return float(np.sqrt(np.mean(err ** 2)))


def log_r2(pts):
    y = np.array([math.log(y_obs) for (_, y_obs, _) in pts], dtype=np.float64)
    yh = np.array([math.log(y_hat) for (_, _, y_hat) in pts], dtype=np.float64)
    ss_res = float(np.sum((y - yh) ** 2))
    ss_tot = float(np.sum((y - np.mean(y)) ** 2))
    return float(1.0 - ss_res / ss_tot) if ss_tot > 0 else float("nan")


def main():
    # 1. Load Exp 26 raw runs & frozen B=128 parameters
    cfg26 = A26.load_config()
    res26 = E26_DIR / "results"
    runs26 = A26.read_runs(res26)
    tab26 = A26.tstar_table(runs26, cfg26["analysis"]["eps_star"], cfg26["grid"]["T_checkpoints"][-1])
    rows_a = A26.subgrid_a_rows(tab26)
    d26 = json.loads((res26 / "analysis.json").read_text())
    law_params = d26["reported"]["law_B128_params"]

    interior_cells = sorted(k for k, v in law_params.items() if v["T1_tokens"] > 1.0 + 1e-6)
    boundary_cells = sorted(k for k, v in law_params.items() if v["T1_tokens"] <= 1.0 + 1e-6)

    # Build zero-leakage collapse coordinates using ONLY B=128-fitted (T0, T1)
    oos_interior = defaultdict(list)
    ins_interior = defaultdict(list)
    oos_all4 = defaultdict(list)
    oos_boundary = defaultdict(list)
    plot_pts = defaultdict(list)  # B -> list of (u, y_obs, cell, arm)

    for r in rows_a:
        if r["status"] != 0:
            continue
        cell = f"{r['size']}|{r['K']}"
        p = law_params[cell]
        T0_128 = p["T0_tokens"]
        T1 = p["T1_tokens"]
        B = r["batch_docs"]
        alpha = r["alpha"]
        T_step = T0_128 * (B / 128.0)
        T_obs = math.exp(r["lnT"])
        y_obs = T_obs / T_step
        y_hat = 1.0 + (T1 / alpha) / T_step
        if B in (16, 64):
            oos_all4[r["seed"]].append((0.0, y_obs, y_hat))
            if cell in boundary_cells:
                oos_boundary[r["seed"]].append((0.0, y_obs, y_hat))
        if cell in interior_cells:
            u = (alpha * T_step) / T1
            if B in (16, 64):
                oos_interior[r["seed"]].append((u, y_obs, y_hat))
            else:
                ins_interior[r["seed"]].append((u, y_obs, y_hat))
            plot_pts[B].append((u, y_obs, cell, r["arm"]))

    oos_int_all = [x for v in oos_interior.values() for x in v]
    ins_int_all = [x for v in ins_interior.values() for x in v]
    oos_all4_flat = [x for v in oos_all4.values() for x in v]
    oos_bnd_flat = [x for v in oos_boundary.values() for x in v]

    collapse = {
        "interior_cells": interior_cells,
        "boundary_cells_T1_at_floor": boundary_cells,
        "ci_note": "20,000-draw 3-seed block bootstrap conditional on fixed B=128-fitted (T0, T1) parameters; covers S (3.3M) and M (25.4M) models.",
        "out_of_sample_B16_B64_interior": {
            "n_obs": len(oos_int_all),
            "n_seeds": len(oos_interior),
            "log_rmse": log_rmse(oos_int_all),
            "log_rmse_ci95": list(boot_seed_ci(oos_interior, log_rmse, rng_seed=20261225)),
            "log_r2": log_r2(oos_int_all),
            "log_r2_ci95": list(boot_seed_ci(oos_interior, log_r2, rng_seed=20261226)),
        },
        "in_sample_B128_interior": {
            "n_obs": len(ins_int_all),
            "n_seeds": len(ins_interior),
            "log_rmse": log_rmse(ins_int_all),
            "log_rmse_ci95": list(boot_seed_ci(ins_interior, log_rmse, rng_seed=20261227)),
            "log_r2": log_r2(ins_int_all),
            "log_r2_ci95": list(boot_seed_ci(ins_interior, log_r2, rng_seed=20261228)),
        },
        "out_of_sample_B16_B64_all4cells": {
            "n_obs": len(oos_all4_flat),
            "n_seeds": len(oos_all4),
            "log_rmse": log_rmse(oos_all4_flat),
            "log_rmse_ci95": list(boot_seed_ci(oos_all4, log_rmse, rng_seed=20261229)),
            "log_r2": log_r2(oos_all4_flat),
            "log_r2_ci95": list(boot_seed_ci(oos_all4, log_r2, rng_seed=20261230)),
        },
        "out_of_sample_B16_B64_M8_boundary": {
            "n_obs": len(oos_bnd_flat),
            "n_seeds": len(oos_boundary),
            "log_rmse": log_rmse(oos_bnd_flat),
            "log_rmse_ci95": list(boot_seed_ci(oos_boundary, log_rmse, rng_seed=20261231)),
            "log_r2": log_r2(oos_bnd_flat),
            "log_r2_ci95": list(boot_seed_ci(oos_boundary, log_r2, rng_seed=20261232)),
        },
    }

    summary = {
        "experiment": "36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026",
        "study_type": "machine_checked_lean4_theory_and_secondary_post_hoc_collapse",
        "lean_theorems": [
            "T1_elasticity_strict_unit_interval",
            "T2_duality_conservation",
            "T3a_batch_monotonicity",
            "T3b_share_monotonicity",
            "T4a_step_limited_regime",
            "T4b_token_limited_regime",
            "T4c_exact_crossover",
            "T5a_universal_cost_collapse",
            "T5b_universal_elasticity_collapse",
        ],
        "collapse": collapse,
    }
    (HERE / "summary36.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(collapse, indent=2))

    # 2. Load receipts for Figures 2 and 3
    d29 = json.loads((ROOT / "experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/analysis.json").read_text())
    d22b = json.loads((ROOT / "experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/analysis.json").read_text())
    d31 = json.loads((ROOT / "experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/independent_recompute/recompute_results.json").read_text())
    d28 = json.loads((ROOT / "experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/expt_v1/results/recompute28.json").read_text())

    # ---------------- FIGURE 2: Track B Master Collapse, Batch/Schedule Shift, CIFAR-100 ViT ----------------
    fig, axes = plt.subplots(1, 3, figsize=(14.2, 4.2))

    # Panel A: Dimensionless Master-Curve Collapse (zero clipped points)
    ax = axes[0]
    all_us = [p[0] for pts in plot_pts.values() for p in pts]
    all_ys = [p[1] for pts in plot_pts.values() for p in pts]
    u_lo, u_hi = min(all_us) * 0.72, max(all_us) * 1.45
    y_lo, y_hi = min(all_ys) * 0.72, max(max(all_ys), 1.0 + 1.0 / u_lo) * 1.35
    u_grid = np.logspace(math.log10(u_lo), math.log10(u_hi), 300)
    ax.plot(u_grid, 1.0 + 1.0 / u_grid, color="black", lw=2.0, label=r"Theory: $1 + 1/u$", zorder=5)
    ax.axvline(1.0, color="gray", ls="--", lw=1.1, alpha=0.85)
    ax.text(1.3, y_hi * 0.45, "Step-limited\n($u > 1$)", fontsize=7.5, color="#444444")
    ax.text(0.20, y_hi * 0.45, "Token-limited\n($u < 1$)", fontsize=7.5, color="#444444")
    b_styles = {
        16: ("#1b9e77", "o", "B=16 (held-out)"),
        64: ("#d95f02", "s", "B=64 (held-out)"),
        128: ("#7570b3", "^", "B=128 (in-sample)"),
    }
    for B, (col, mk, lbl) in b_styles.items():
        pts = plot_pts[B]
        us = np.array([p[0] for p in pts])
        ys = np.array([p[1] for p in pts])
        ax.scatter(us, ys, s=16, alpha=0.55, color=col, marker=mk, label=lbl, edgecolors="none")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(u_lo, u_hi)
    ax.set_ylim(y_lo, y_hi)
    ax.set_xlabel(r"Dimensionless share $u = \alpha / \alpha_c(B)$")
    ax.set_ylabel(r"Rescaled cost $T^\star / (S_0 L B)$")
    ax.set_title(
        f"(A) Master-Curve Collapse (Exp 26, 0 clipped)\n"
        f"Int. $R^2$={collapse['out_of_sample_B16_B64_interior']['log_r2']:.2f} "
        f"(all-4 $R^2$={collapse['out_of_sample_B16_B64_all4cells']['log_r2']:.2f})",
        fontsize=9.2,
    )
    ax.grid(True, which="major", alpha=0.45)
    ax.grid(True, which="minor", alpha=0.18)
    ax.legend(loc="lower left", fontsize=7.5, frameon=True)

    # Panel B: Batch-Size & LR-Schedule Elasticity Shift (Exps 26 & 29)
    ax = axes[1]
    labels_b = [
        "E26\nConst\nB=16",
        "E26\nConst\nB=64",
        "E26\nConst\nB=128",
        "E29\nConst\nB=16",
        "E29\nCos\nB=16",
        "E29\nConst\nB=128",
        "E29\nCos\nB=128",
    ]
    # Use point estimates + 95% CIs (Exp 29 has exact intervals; Exp 26 point estimates from analysis.json)
    iv29 = d29["gates"]["intervals"]
    vals_b = [
        d26["point"]["e_alpha|hmm|B16"],
        d26["point"]["e_alpha|hmm|B64"],
        d26["point"]["e_alpha|hmm|B128"],
        d29["point"]["e_alpha|constant|B16"],
        d29["point"]["e_alpha|cosine|B16"],
        d29["point"]["e_alpha|constant|B128"],
        d29["point"]["e_alpha|cosine|B128"],
    ]
    yerr_lo = [
        0.0, 0.0, 0.0,
        d29["point"]["e_alpha|constant|B16"] - iv29["e_alpha|constant|B16"][0],
        d29["point"]["e_alpha|cosine|B16"] - iv29["e_alpha|cosine|B16"][0],
        d29["point"]["e_alpha|constant|B128"] - iv29["e_alpha|constant|B128"][0],
        d29["point"]["e_alpha|cosine|B128"] - iv29["e_alpha|cosine|B128"][0],
    ]
    yerr_hi = [
        0.0, 0.0, 0.0,
        iv29["e_alpha|constant|B16"][1] - d29["point"]["e_alpha|constant|B16"],
        iv29["e_alpha|cosine|B16"][1] - d29["point"]["e_alpha|cosine|B16"],
        iv29["e_alpha|constant|B128"][1] - d29["point"]["e_alpha|constant|B128"],
        iv29["e_alpha|cosine|B128"][1] - d29["point"]["e_alpha|cosine|B128"],
    ]
    cols_b = ["#1f78b4", "#6baed6", "#bdd7e7", "#2ca25f", "#e6550d", "#99d8c9", "#fdae6b"]
    xs_b = np.arange(len(labels_b))
    bars = ax.bar(xs_b, vals_b, color=cols_b, width=0.68, edgecolor="#333333", lw=0.6)
    ax.errorbar(xs_b[3:], vals_b[3:], yerr=[yerr_lo[3:], yerr_hi[3:]], fmt="none", ecolor="black", elinewidth=1.2, capsize=3)
    for x, v, hi in zip(xs_b, vals_b, yerr_hi):
        ax.text(x, v + hi + 0.018, f"{v:.2f}", ha="center", va="bottom", fontsize=7.5)
    ax.axhline(0.5, color="gray", ls=":", lw=1.0)
    ax.set_xticks(xs_b)
    ax.set_xticklabels(labels_b, fontsize=7.0)
    ax.set_ylim(0, 0.94)
    ax.set_ylabel(r"Share elasticity $e_\alpha$ (HMM distractors)")
    ax.set_title("(B) Batch & Schedule Shift (Exps 26 & 29)\nSmaller $B$ boosts $e_\\alpha$; cosine shifts G3/G4", fontsize=9.5)
    ax.grid(True, axis="y", alpha=0.45)

    # Panel C: Real-Data Shared Structure (Exp 22b CIFAR-100 ViT, canonical FarmShare)
    ax = axes[2]
    v22 = d22b["by_arm"]["vision"]
    real_tr = 0.491  # from RESULTS.md canonical real/p=0
    real_ci = [0.472, 0.509]
    shuf_tr = v22["P1_shuffled_p0_transfer"]["mean"]
    shuf_ci = v22["P1_shuffled_p0_transfer"]["ci95"]
    r2_s = v22["P2_P3_real_p0"]["r2_structure"]
    r2_c = v22["P2_P3_real_p0"]["r2_complexity"]
    r2_d = v22["P2_P3_real_p0"]["r2_diff"]
    r2_d_ci = v22["P2_P3_real_p0"]["r2_diff_ci95"]

    labels_c = ["Real Hier.\nTransfer", "Shuffled\nTransfer", "Structure\n$R^2$", "gzip\n$R^2$", "Struct $-$ gzip\n$\\Delta R^2$"]
    vals_c = [real_tr, shuf_tr, r2_s, r2_c, r2_d]
    lo_c = [real_tr - real_ci[0], shuf_tr - shuf_ci[0], 0.0, 0.0, r2_d - r2_d_ci[0]]
    hi_c = [real_ci[1] - real_tr, shuf_ci[1] - shuf_tr, 0.0, 0.0, r2_d_ci[1] - r2_d]
    cols_c = ["#1b9e77", "#d95f02", "#7570b3", "#bdbdbd", "#1f78b4"]
    xs_c = np.arange(len(labels_c))
    ax.bar(xs_c, vals_c, color=cols_c, width=0.62, edgecolor="#333333", lw=0.6)
    ax.errorbar([0, 1, 4], [vals_c[0], vals_c[1], vals_c[4]],
                yerr=[[lo_c[0], lo_c[1], lo_c[4]], [hi_c[0], hi_c[1], hi_c[4]]],
                fmt="none", ecolor="black", elinewidth=1.2, capsize=3)
    for x, v, hi in zip(xs_c, vals_c, hi_c):
        if x == 1:
            ax.text(x, v - lo_c[1] - 0.045, f"{v:+.3f}", ha="center", va="bottom", fontsize=7.5)
        else:
            ax.text(x, v + hi + 0.015, f"{v:+.3f}" if x == 4 else f"{v:.3f}", ha="center", va="bottom", fontsize=7.5)
    ax.axhline(0.0, color="black", lw=0.8)
    ax.set_xticks(xs_c)
    ax.set_xticklabels(labels_c, fontsize=7.3)
    ax.set_ylim(-0.08, 0.62)
    ax.set_ylabel("Normalized transfer / variance explained ($R^2$)")
    ax.set_title("(C) CIFAR-100 ViT Shared Structure (Exp 22b)\n10 splits ($n=200$); P1/P3 Supp., P2 NS", fontsize=9.5)
    ax.grid(True, axis="y", alpha=0.45)

    fig.tight_layout()
    fig.savefig(HERE / "exp36_track_b_master_collapse_and_transfer.png", dpi=200)
    fig.savefig(HERE / "exp36_track_b_master_collapse_and_transfer.pdf")
    plt.close(fig)

    # ---------------- FIGURE 3: Track A IRT Breakdown (Exp 31) & Track D Qwen2.5-0.5B (Exp 28) ----------------
    fig, axes = plt.subplots(1, 2, figsize=(12.2, 4.2))

    # Panel A: Rasch IRT Cross-Mixture Cross-Entropy Breakdown (Exp 31)
    ax = axes[0]
    d1 = d31["D1_c3000"]["G4a"]
    d2 = d31["D2_c3000"]["G4a"]
    x_pos = np.array([0, 1])
    w = 0.32
    same_ce = [d1["mean_CE_same"], d2["mean_CE_same"]]
    other_ce = [d1["mean_CE_other"], d2["mean_CE_other"]]
    ax.bar(x_pos - w / 2, same_ce, width=w, color="#1b9e77", edgecolor="#333333", lw=0.6, label="Same-mixture CE")
    ax.bar(x_pos + w / 2, other_ce, width=w, color="#d95f02", edgecolor="#333333", lw=0.6, label="Cross-mixture CE")
    for i, (s, o, g) in enumerate([(same_ce[0], other_ce[0], d1["mean"]), (same_ce[1], other_ce[1], d2["mean"])]):
        ax.text(i - w / 2, s + 0.015, f"{s:.3f}", ha="center", va="bottom", fontsize=8)
        ax.text(i + w / 2, o + 0.015, f"{o:.3f}", ha="center", va="bottom", fontsize=8)
        ax.text(i, max(s, o) + 0.085, f"Gap: +{g:.3f} nats", ha="center", va="bottom", fontsize=8.2, fontweight="bold", color="#b2182b")
    ax.set_xticks(x_pos)
    ax.set_xticklabels(["D1: Answer-Matched\n(Study 03, $r_x = -0.720$)", "D2: Carry-Matched\n(Study 06, $r_x = -0.343$)"], fontsize=8.5)
    ax.set_ylim(0, 0.84)
    ax.set_ylabel("Held-out Bernoulli cross-entropy (nats; lower better)")
    ax.set_title("(A) Rasch IRT Invariance Breakdown (Exp 31)\nG4a Supp.; WILD 65-LLM G7 = 2/26 Holm (NE)", fontsize=9.5)
    ax.grid(True, axis="y", alpha=0.45)
    ax.legend(loc="upper right", fontsize=8, frameon=True)

    # Panel B: Pretrained Qwen2.5-0.5B Contrasts (10M 3-seed LR + 40M seed-0 preview)
    ax = axes[1]
    g28 = d28["gates_recomputed"]
    desc28 = d28["descriptive"]
    c_labels = [
        "10M LR int.\n(3-seed item boot)",
        "40M GSM8K\nE $-$ H (A1)",
        "40M MATH L4-5\nH $-$ E (A2)",
        "40M GSM8K\nH $-$ web",
        "40M GSM8K\nH $-$ Hrep (A3b)",
    ]
    c_vals = [
        2.81,
        g28["A1_easy_not_subsumed"]["frozen_estimate_pts"],
        g28["A2_hard_end_needs_hard_data"]["frozen_estimate_pts"],
        desc28["H_minus_N_gsm8k"]["estimate_pts"],
        g28["A3b_repeated_hard_slice_forgets"]["frozen_estimate_pts"],
    ]
    c_cis = [
        [0.66, 5.03],
        g28["A1_easy_not_subsumed"]["frozen_ci95"],
        g28["A2_hard_end_needs_hard_data"]["frozen_ci95"],
        desc28["H_minus_N_gsm8k"]["ci95"],
        g28["A3b_repeated_hard_slice_forgets"]["frozen_ci95"],
    ]
    y_pos = np.arange(len(c_labels))
    c_cols = ["#7570b3", "#969696", "#969696", "#1f78b4", "#e6550d"]
    ax.barh(y_pos, c_vals, color=c_cols, height=0.58, edgecolor="#333333", lw=0.6)
    ax.errorbar(
        c_vals, y_pos,
        xerr=[[v - ci[0] for v, ci in zip(c_vals, c_cis)], [ci[1] - v for v, ci in zip(c_vals, c_cis)]],
        fmt="none", ecolor="black", elinewidth=1.2, capsize=3,
    )
    ax.axvline(0.0, color="black", lw=0.9)
    for y, v, ci in zip(y_pos, c_vals, c_cis):
        xpos = ci[1] + 0.6 if v >= 0 else ci[1] + 0.6
        ax.text(xpos, y, f"{v:+.2f} pp", va="center", ha="left", fontsize=8)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(c_labels, fontsize=8)
    ax.invert_yaxis()
    ax.set_xlim(-6.5, 29.5)
    ax.set_xlabel("Accuracy contrast (pp; 95% paired item-bootstrap CI)")
    ax.set_title("(B) Qwen2.5-0.5B Preview Contrasts (Exp 28)\n40M = seed-0 only; 43/49 main runs queued (NE)", fontsize=9.5)
    ax.grid(True, axis="x", alpha=0.45)

    fig.tight_layout()
    fig.savefig(HERE / "exp36_irt_and_llm_boundaries.png", dpi=200)
    fig.savefig(HERE / "exp36_irt_and_llm_boundaries.pdf")
    plt.close(fig)
    print("FIGURES_WRITTEN_OK")


if __name__ == "__main__":
    main()
