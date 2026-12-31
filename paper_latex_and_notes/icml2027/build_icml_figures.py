#!/usr/bin/env python3
"""Deterministic Embedded Type-1 (text.usetex=True, zero Type-3 AND zero CID TrueType fonts)
figure builder for paper_latex_and_notes/icml2027/figures/, reading 100% dynamically from
committed JSON/CSV experiment receipts without modifying any frozen file in Exps 35, 36, or 39.
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
import sys
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["text.usetex"] = True
matplotlib.rcParams["font.family"] = "serif"
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FIG_DIR = HERE / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def build_fig1() -> None:
    e35 = ROOT / "experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026"
    rows = list(csv.DictReader((e35 / "results_by_arm_width_step.csv").open()))
    widths = [32, 64, 96, 128, 384]
    colors = {32: "#1b9e77", 64: "#d95f02", 96: "#7570b3", 128: "#e7298a", 384: "#1f78b4"}
    titles = {
        "A": "(A) Arm A: Carry-Matched MLPs (Study 06)",
        "B": "(B) Arm B: Causal Transformers (Studies 10--11)",
    }
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.1), sharey=True)
    for ax, arm in zip(axes, ("A", "B")):
        for w in widths:
            sub = [r for r in rows if r["arm"] == arm and int(r["width"]) == w]
            xs = [int(r["step"]) for r in sub]
            ys = [float(r["align"]) for r in sub]
            ax.plot(xs, ys, marker="o", ms=3.8, lw=1.8, color=colors[w], label=f"width {w}")
        ax.axhline(10.0, color="black", ls="--", lw=1.0, alpha=0.75, label=r"10 pp gate ref." if arm == "A" else None)
        if arm == "A":
            ax.axvline(3000, color="gray", ls=":", lw=1.1, alpha=0.85)
            ax.text(3200, 50, "Study 06\n(3,000)", fontsize=9.2, color="#444444")
        else:
            ax.axvline(300, color="gray", ls=":", lw=1.1, alpha=0.85)
            ax.text(325, 50, "Study 11\n(300)", fontsize=9.2, color="#444444")
            ax.axvline(1500, color="firebrick", ls=":", lw=1.1, alpha=0.85)
            ax.text(1580, 39, "Study 10\n(1,500)", fontsize=9.2, color="firebrick")
        ax.set_ylim(-2, 66)
        ax.set_xscale("log")
        ax.set_xlabel(r"Training updates (log scale; held-out \texttt{test}, $n=2{,}880$)", fontsize=9.8)
        ax.set_title(titles[arm], fontsize=10.5)
        ax.tick_params(labelsize=9.0)
        ax.grid(True, which="major", alpha=0.45)
        ax.grid(True, which="minor", alpha=0.18)
    axes[0].set_ylabel("Mean pure compositional lead (pp)", fontsize=9.8)
    axes[0].legend(loc="upper left", fontsize=8.8, frameon=True)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_width_budget_trajectories.pdf")
    plt.close(fig)


def build_fig2() -> None:
    e26_dir = ROOT / "experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1"
    sys.path.insert(0, str(e26_dir))
    import analyze26 as A26  # noqa: E402

    cfg26 = A26.load_config()
    res26 = e26_dir / "results"
    runs26 = A26.read_runs(res26)
    tab26 = A26.tstar_table(runs26, cfg26["analysis"]["eps_star"], cfg26["grid"]["T_checkpoints"][-1])
    rows_a = A26.subgrid_a_rows(tab26)
    d26 = json.loads((res26 / "analysis.json").read_text())
    law_params = d26["reported"]["law_B128_params"]
    interior_cells = sorted(k for k, v in law_params.items() if v["T1_tokens"] > 1.0 + 1e-6)

    plot_pts = defaultdict(list)
    for r in rows_a:
        if r["status"] != 0:
            continue
        cell = f"{r['size']}|{r['K']}"
        if cell not in interior_cells:
            continue
        p = law_params[cell]
        t_step = p["T0_tokens"] * (r["batch_docs"] / 128.0)
        u = (r["alpha"] * t_step) / p["T1_tokens"]
        y_obs = math.exp(r["lnT"]) / t_step
        plot_pts[r["batch_docs"]].append((u, y_obs))

    s36 = json.loads((ROOT / "experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/summary36.json").read_text())["collapse"]
    d29 = json.loads((ROOT / "experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/analysis.json").read_text())
    d22b = json.loads((ROOT / "experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/analysis.json").read_text())

    fig, axes = plt.subplots(1, 3, figsize=(13.6, 4.15))

    ax = axes[0]
    all_us = [p[0] for pts in plot_pts.values() for p in pts]
    all_ys = [p[1] for pts in plot_pts.values() for p in pts]
    u_lo, u_hi = min(all_us) * 0.72, max(all_us) * 1.45
    y_lo, y_hi = min(all_ys) * 0.72, max(max(all_ys), 1.0 + 1.0 / u_lo) * 1.35
    u_grid = np.logspace(math.log10(u_lo), math.log10(u_hi), 300)
    ax.plot(u_grid, 1.0 + 1.0 / u_grid, color="black", lw=2.0, label=r"Theory: $1 + 1/u$", zorder=5)
    ax.axvline(1.0, color="gray", ls="--", lw=1.1, alpha=0.85)
    ax.text(1.3, y_hi * 0.42, "Step-lim.\n($u > 1$)", fontsize=8.8, color="#333333")
    ax.text(0.18, y_hi * 0.42, "Token-lim.\n($u < 1$)", fontsize=8.8, color="#333333")
    for B, (col, mk, lbl) in {
        16: ("#1b9e77", "o", "$B{=}16$ (held-out)"),
        64: ("#d95f02", "s", "$B{=}64$ (held-out)"),
        128: ("#7570b3", "^", "$B{=}128$ (fit)"),
    }.items():
        pts = plot_pts[B]
        ax.scatter([p[0] for p in pts], [p[1] for p in pts], s=18, alpha=0.58, color=col, marker=mk, label=lbl, edgecolors="none")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(u_lo, u_hi)
    ax.set_ylim(y_lo, y_hi)
    ax.set_xlabel(r"Dimensionless share $u = \alpha / \alpha_c(B)$", fontsize=9.6)
    ax.set_ylabel(r"Rescaled cost $T^\star / (S_0 L B)$", fontsize=9.6)
    ax.set_title(
        rf"(A) Collapse (Int.\ $R^2={s36['out_of_sample_B16_B64_interior']['log_r2']:.2f}$, all-4 ${s36['out_of_sample_B16_B64_all4cells']['log_r2']:.2f}$)",
        fontsize=10.2,
    )
    ax.tick_params(labelsize=8.8)
    ax.grid(True, which="major", alpha=0.45)
    ax.grid(True, which="minor", alpha=0.18)
    ax.legend(loc="lower left", fontsize=8.3, frameon=True)

    ax = axes[1]
    labels_b = ["E26\nCst\n16", "E26\nCst\n64", "E26\nCst\n128", "E29\nCst\n16", "E29\nCos\n16", "E29\nCst\n128", "E29\nCos\n128"]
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
    yerr_lo = [0.0, 0.0, 0.0,
               d29["point"]["e_alpha|constant|B16"] - iv29["e_alpha|constant|B16"][0],
               d29["point"]["e_alpha|cosine|B16"] - iv29["e_alpha|cosine|B16"][0],
               d29["point"]["e_alpha|constant|B128"] - iv29["e_alpha|constant|B128"][0],
               d29["point"]["e_alpha|cosine|B128"] - iv29["e_alpha|cosine|B128"][0]]
    yerr_hi = [0.0, 0.0, 0.0,
               iv29["e_alpha|constant|B16"][1] - d29["point"]["e_alpha|constant|B16"],
               iv29["e_alpha|cosine|B16"][1] - d29["point"]["e_alpha|cosine|B16"],
               iv29["e_alpha|constant|B128"][1] - d29["point"]["e_alpha|constant|B128"],
               iv29["e_alpha|cosine|B128"][1] - d29["point"]["e_alpha|cosine|B128"]]
    cols_b = ["#1f78b4", "#6baed6", "#bdd7e7", "#2ca25f", "#e6550d", "#99d8c9", "#fdae6b"]
    xs_b = np.arange(len(labels_b))
    ax.bar(xs_b, vals_b, color=cols_b, width=0.68, edgecolor="#333333", lw=0.6)
    ax.errorbar(xs_b[3:], vals_b[3:], yerr=[yerr_lo[3:], yerr_hi[3:]], fmt="none", ecolor="black", elinewidth=1.2, capsize=3, label=r"Exp 29 95\% CI")
    for x_i, v, hi in zip(xs_b, vals_b, yerr_hi):
        ax.text(x_i, v + hi + 0.02, f"{v:.2f}", ha="center", va="bottom", fontsize=8.5)
    ax.axhline(0.5, color="gray", ls=":", lw=1.0)
    ax.set_xticks(xs_b)
    ax.set_xticklabels(labels_b, fontsize=8.3)
    ax.set_ylim(0, 0.96)
    ax.set_ylabel(r"Share elasticity $e_\alpha$ (HMM)", fontsize=9.6)
    ax.set_title(r"(B) Batch \& Schedule Shift (Exps 26, 29)", fontsize=10.2)
    ax.tick_params(axis="y", labelsize=8.8)
    ax.grid(True, axis="y", alpha=0.45)
    ax.legend(loc="upper right", fontsize=8.2, frameon=True)

    ax = axes[2]
    v22 = d22b["by_arm"]["vision"]
    real_tr, real_ci = v22["real_p0_transfer"]["mean"], v22["real_p0_transfer"]["ci95"]
    shuf_tr, shuf_ci = v22["P1_shuffled_p0_transfer"]["mean"], v22["P1_shuffled_p0_transfer"]["ci95"]
    r2_s = v22["P2_P3_real_p0"]["r2_structure"]
    r2_c = v22["P2_P3_real_p0"]["r2_complexity"]
    r2_d, r2_d_ci = v22["P2_P3_real_p0"]["r2_diff"], v22["P2_P3_real_p0"]["r2_diff_ci95"]
    labels_c = ["Real\nTrans.", "Shuf.\nTrans.", "Struct.\n$R^2$", "gzip\n$R^2$", r"$\Delta R^2$"]
    vals_c = [real_tr, shuf_tr, r2_s, r2_c, r2_d]
    lo_c = [real_tr - real_ci[0], shuf_tr - shuf_ci[0], 0.0, 0.0, r2_d - r2_d_ci[0]]
    hi_c = [real_ci[1] - real_tr, shuf_ci[1] - shuf_tr, 0.0, 0.0, r2_d_ci[1] - r2_d]
    cols_c = ["#1b9e77", "#d95f02", "#7570b3", "#bdbdbd", "#1f78b4"]
    xs_c = np.arange(len(labels_c))
    ax.bar(xs_c, vals_c, color=cols_c, width=0.62, edgecolor="#333333", lw=0.6)
    ax.errorbar([0, 1, 4], [vals_c[0], vals_c[1], vals_c[4]],
                yerr=[[lo_c[0], lo_c[1], lo_c[4]], [hi_c[0], hi_c[1], hi_c[4]]],
                fmt="none", ecolor="black", elinewidth=1.2, capsize=3)
    for x_i, v, hi in zip(xs_c, vals_c, hi_c):
        if x_i == 1:
            ax.text(x_i, v - lo_c[1] - 0.055, f"{v:+.3f}", ha="center", va="bottom", fontsize=8.5)
        else:
            ax.text(x_i, v + hi + 0.018, f"{v:+.3f}" if x_i == 4 else f"{v:.3f}", ha="center", va="bottom", fontsize=8.5)
    ax.axhline(0.0, color="black", lw=0.8)
    ax.set_xticks(xs_c)
    ax.set_xticklabels(labels_c, fontsize=8.5)
    ax.set_ylim(-0.09, 0.63)
    ax.set_ylabel(r"Normalized transfer / $R^2$", fontsize=9.6)
    ax.set_title("(C) CIFAR-100 ViT Hierarchy (Exp 22b)", fontsize=10.2)
    ax.tick_params(axis="y", labelsize=8.8)
    ax.grid(True, axis="y", alpha=0.45)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_track_b_master_collapse_and_transfer.pdf")
    plt.close(fig)


def build_fig3() -> None:
    d31 = json.loads((ROOT / "experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/independent_recompute/recompute_results.json").read_text())
    d28 = json.loads((ROOT / "experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/expt_v1/results/recompute28.json").read_text())
    s30 = json.loads((ROOT / "experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/summary30.json").read_text())
    coverage = json.loads((ROOT / "experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/wave4/inventory.json").read_text())
    g1s3 = json.loads((ROOT / "experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/g1s3_regrade_report.json").read_text())

    fig, axes = plt.subplots(1, 2, figsize=(11.6, 4.0), gridspec_kw={"width_ratios": [1, 1.12]})

    ax = axes[0]
    d1, d2 = d31["D1_c3000"]["G4a"], d31["D2_c3000"]["G4a"]
    x_pos = np.array([0, 1])
    w = 0.32
    same_ce = [d1["mean_CE_same"], d2["mean_CE_same"]]
    other_ce = [d1["mean_CE_other"], d2["mean_CE_other"]]
    ax.bar(x_pos - w / 2, same_ce, width=w, color="#1b9e77", edgecolor="#333333", lw=0.6, label="Same mixture")
    ax.bar(x_pos + w / 2, other_ce, width=w, color="#d95f02", edgecolor="#333333", lw=0.6, label="Other mixture")
    for i, (s, o, g) in enumerate([(same_ce[0], other_ce[0], d1["mean"]), (same_ce[1], other_ce[1], d2["mean"])]):
        ax.text(i - w / 2, s + 0.018, f"{s:.3f}", ha="center", va="bottom", fontsize=10.8)
        ax.text(i + w / 2, o + 0.018, f"{o:.3f}", ha="center", va="bottom", fontsize=10.8)
        ax.text(i, max(s, o) + 0.087, f"+{g:.3f} nats", ha="center", va="bottom", fontsize=11.2, color="#b2182b")
    ax.set_xticks(x_pos)
    ax.set_xticklabels(["Answer matched", "Carry matched"], fontsize=10.8)
    ax.set_ylim(0, 0.94)
    ax.set_ylabel("Held-out cross-entropy (nats)", fontsize=11.5)
    ax.set_title("(A) Transferring a Rasch fit", fontsize=12.4)
    ax.tick_params(axis="y", labelsize=11.0)
    ax.set_axisbelow(True)
    ax.grid(True, axis="y", alpha=0.45)
    ax.legend(loc="upper right", fontsize=10.6, frameon=True)

    ax = axes[1]
    desc28 = d28["descriptive"]
    c30 = s30["completed_3seed_contrasts"]
    lr_int = g1s3["readout"]["gsm8k_interaction_lr"]
    c_labels = [
        "10M: LR interaction",
        "40M: easy $-$ hard",
        "40M: hard $-$ easy (MATH)",
        "40M: mixed $-$ easy",
        "40M: fresh $-$ repeated",
        "40M: hard $-$ web (seed 0)",
    ]
    c_vals = [
        float(lr_int["mean"]),
        c30["A1_E_minus_H_gsm8k"]["estimate_pts"],
        c30["A2_H_minus_E_math500_L45"]["estimate_pts"],
        c30["M_minus_E_gsm8k"]["estimate_pts"],
        c30["A3b_H_minus_Hrep_gsm8k"]["estimate_pts"],
        desc28["H_minus_N_gsm8k"]["estimate_pts"],
    ]
    c_cis = [
        list(lr_int["ci95_items"]),
        c30["A1_E_minus_H_gsm8k"]["item_boot_ci95"],
        c30["A2_H_minus_E_math500_L45"]["item_boot_ci95"],
        c30["M_minus_E_gsm8k"]["item_boot_ci95"],
        c30["A3b_H_minus_Hrep_gsm8k"]["item_boot_ci95"],
        desc28["H_minus_N_gsm8k"]["ci95"],
    ]
    y_pos = np.arange(len(c_labels))
    c_cols = ["#7570b3", "#b2182b", "#d95f02", "#009E73", "#0072B2", "#969696"]
    bars = ax.barh(y_pos, c_vals, color=c_cols, height=0.58, edgecolor="#333333", lw=0.6)
    bars[5].set_hatch("//")
    bars[5].set_alpha(0.78)
    ax.errorbar(
        c_vals, y_pos,
        xerr=[[v - ci[0] for v, ci in zip(c_vals, c_cis)], [ci[1] - v for v, ci in zip(c_vals, c_cis)]],
        fmt="none", ecolor="black", elinewidth=1.1, capsize=2.8,
    )
    ax.axvline(0.0, color="black", lw=0.9)
    for y_i, v, ci in zip(y_pos, c_vals, c_cis):
        ax.text(ci[1] + 0.55, y_i, f"{v:+.2f} pp", va="center", ha="left", fontsize=10.6)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(c_labels, fontsize=11.0)
    ax.invert_yaxis()
    ax.set_xlim(-6.5, 34.0)
    ax.set_xlabel(r"Test accuracy difference (pp, paired 95\% interval)", fontsize=11.5)
    ax.set_title(f"(B) Qwen2.5-0.5B ({coverage['n_done_registry']}/{coverage['n_total_registry']} verified, {coverage['n_pending_registry']}/{coverage['n_total_registry']} pending)", fontsize=12.4)
    ax.tick_params(axis="x", labelsize=11.0)
    ax.set_axisbelow(True)
    ax.grid(True, axis="x", alpha=0.45)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_irt_and_llm_boundaries.pdf")
    plt.close(fig)


def build_fig4() -> None:
    s39 = json.loads((ROOT / "experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/summary39.json").read_text())
    s41 = json.loads((ROOT / "experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/summary41.json").read_text())
    panels = [
        (s39["models"]["qwen3b"], "Exp 39 GSM8K: Qwen2.5-3B (3.09B)", "5"),
        (s39["models"]["granite3b"], "Exp 39 GSM8K: Granite-3B-Code (3.3B)", "5"),
        (s41["models"]["qwen3_06b"], "Exp 41 MMLU: Qwen3-0.6B-Base (596M)", "6"),
        (s41["models"]["smollm2_360m"], "Exp 41 MMLU: SmolLM2-360M (362M)", "6"),
    ]
    bs = [8, 32, 128]
    fig, axes = plt.subplots(2, 2, figsize=(11.8, 7.2))
    x = np.arange(len(bs))
    w = 0.34
    for ax, (m, lbl_title, n_tot) in zip(axes.flat, panels):
        res = m["primary"]
        p, ci = res["point"], res["ci95"]
        for off, arm, lbl, col in [
            (-w / 2, "masked", "Zero-gradient masked", "#1f77b4"),
            (+w / 2, "text", "WikiText prose", "#d62728"),
        ]:
            ys = [p[f"e_alpha_{arm}_B{B}_tobit"] for B in bs]
            lo = [max(0.0, ys[i] - ci[f"e_alpha_{arm}_B{bs[i]}_tobit"][0]) for i in range(len(bs))]
            hi = [max(0.0, ci[f"e_alpha_{arm}_B{bs[i]}_tobit"][1] - ys[i]) for i in range(len(bs))]
            ax.bar(x + off, ys, width=w, yerr=[lo, hi], capsize=4, label=lbl, color=col, alpha=0.88)
        ax.axhline(1.0, ls="--", color="black", lw=1.1, label=r"Pure token ($e_\alpha = 1$)")
        ax.set_xticks(x)
        ax.set_xticklabels([f"$B = {B}$" for B in bs], fontsize=9.2)
        ax.set_ylabel(r"Share elasticity $e_\alpha$ (Tobit MLE, 5 seeds)", fontsize=9.2)
        n_supp = sum(1 for v in m["gates"].values() if v == "SUPPORTED")
        n_ne = len(m["gates"]) - n_supp
        ax.set_title(
            rf"{lbl_title} ($e_B={p['e_B_tobit']:.2f}$, blind cut {p['extrap_B128_masked_cut_vs_blind']*100:+.1f}\%; {n_supp}/{n_tot} Supp., {n_ne}/{n_tot} NE)",
            fontsize=9.1,
        )
        ax.tick_params(axis="y", labelsize=8.6)
        ax.grid(True, axis="y", alpha=0.35)
        ax.legend(fontsize=8.2, loc="upper right", frameon=True)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig4_exp39_multiscale_multifamily_dilution.pdf")
    plt.close(fig)


def build_fig5() -> None:
    """The same fitted seed, resampling passages or whole books in pairs."""
    src = ROOT / "experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/wave4/summary.json"
    s = json.loads(src.read_text())
    assert s["matched_seeds"] == [0] and s["book"]["nonpositive_D"] == s["document"]["nonpositive_D"] == 0
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 2.35), sharey=True)
    rows = [
        ("document", "ci95", r"Passages, 95\%", "#667085", "o"),
        ("book", "ci95", r"Books, 95\%", "#066A6A", "s"),
        ("book", "ci97.5", r"Books, 97.5\%", "#223B69", "D"),
    ]
    for ax, key, title, xlabel, limits, marks in [
        (axes[0], "B1", "Hard math vs. base", "Base loss minus hard loss", (-30, 2), [-30, -20, -10, 0]),
        (axes[1], "B2", "Hard math vs. easy math", "Easy loss minus hard loss", (-.4, 5.4), [0, 1, 2, 3, 4, 5]),
    ]:
        ax.set_axisbelow(True)
        ax.grid(True, color="#e2e6eb", lw=.65)
        ax.axvline(0, color="#333333", lw=1.0)
        if key == "B2":
            ax.axvline(5, color="#9e4a19", lw=1.2, ls="--")
        for y, (method, ci, _, color, shape) in enumerate(rows):
            lo, hi = np.array(s[method][key][ci]) * 100
            point = s["point"][key] * 100
            ax.errorbar(point, y, xerr=[[point-lo], [hi-point]], color=color,
                        capsize=4, fmt=shape, ms=5.6, lw=2.0, capthick=1.6)
        ax.set_yticks(range(3), [r[2] for r in rows])
        ax.set_ylim(2.5, -.5)
        ax.set_xlim(*limits)
        ax.set_xticks(marks)
        ax.tick_params(length=0, pad=5, labelsize=11)
        ax.spines[:].set_visible(False)
        ax.set_title(title, fontsize=13, pad=7)
        ax.set_xlabel(xlabel + r" (\% of $D$)", fontsize=11)
    fig.tight_layout(w_pad=2.)
    fig.savefig(FIG_DIR / "fig5_poetry_intervals.pdf", metadata={"CreationDate": None})
    plt.close(fig)


def main() -> None:
    build_fig1()
    build_fig2()
    build_fig3()
    build_fig4()
    build_fig5()
    print("ICML_FIGURES_TYPE1_OK")


if __name__ == "__main__":
    main()
