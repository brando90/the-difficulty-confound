#!/usr/bin/env python3
"""Receipt-backed programmatic verifier (with adversarial negative-mutation self-tests)
for paper_latex_and_notes/icml2027/00_main.tex & 00_main_icml2027.pdf.

Checks:
  1. Section- and row-anchored dynamic verification of reported numbers, sample sizes,
     subtraction orders, CIs, and gate verdicts across Tracks A, B, D (10M g1s3 re-grade,
     Exp 28, Exp 30 22/49 interim, Exp 31, Exp 35, Exp 36, Exp 37, Exp 38, Exp 39 + post-hoc
     batch-aware 2D power-law comparator) and Appendix Table 3 (tab:app_ledger).
  2. Built-in negative-mutation self-test proving that corrupting any tested claim,
     censoring count, subtraction order, or Table 3 status fails verification.
  3. Double-blind anonymity (zero self-identifying or cluster strings outside References),
     strict ICML 8-page main-body cutoff (Sections 1-7, Impact Statement, and the ENTIRE
     AI Disclosure Statement finish on Page <= 8; Page 9 begins directly with References),
     100% embedded Type-1 fonts (zero Type-3 AND zero CID TrueType), and zero stale run counts.
"""
from __future__ import annotations

import csv
import importlib.util
import json
import math
import pathlib
import re
import subprocess
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TEX_PATH = HERE / "00_main.tex"
PDF_PATH = HERE / "00_main_icml2027.pdf"


def fmt_s3(x: float) -> str:
    return f"+{x:.3f}" if x >= 0 else f"{x:.3f}"


def _compute_exp39_batch_aware_powerlaw() -> dict[str, tuple[float, list[float]]]:
    p39 = ROOT / "experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026"
    spec = importlib.util.spec_from_file_location("a39", p39 / "analyze39.py")
    a39 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(a39)
    out = {}
    for tag, cfg in a39.MODELS.items():
        recs = []
        for f in sorted((p39 / "raw").glob("*.csv")):
            rows = list(csv.DictReader(f.open()))
            r0 = rows[0]
            if int(r0["seed"]) not in cfg["seeds"]:
                continue
            lnT, cens = a39.first_crossing(rows, cfg["eps_star"])
            recs.append({
                "seed": int(r0["seed"]),
                "B": int(r0["B"]),
                "arm": r0["arm"],
                "alpha": float(r0["alpha"]),
                "lnT": lnT,
                "cens": cens,
            })

        def eval_cut(rs):
            tr = [r for r in rs if r["B"] in (8, 32) and r["arm"] in ("none", "masked")]
            tr_u = [r for r in tr if r["cens"] == 0]
            te = [r for r in rs if r["B"] == 128 and r["arm"] in ("none", "masked") and r["cens"] == 0]
            s0L, T1 = a39.fit_step_law(tr)
            y_te = np.array([r["lnT"] for r in te])
            rmse_step = float(np.sqrt(np.mean((y_te - np.array([math.log(s0L * r["B"] + T1 / r["alpha"]) for r in te])) ** 2)))
            X = np.column_stack([np.ones(len(tr_u)), [math.log(r["B"]) for r in tr_u], [-math.log(r["alpha"]) for r in tr_u]])
            beta, *_ = np.linalg.lstsq(X, np.array([r["lnT"] for r in tr_u]), rcond=None)
            Xte = np.column_stack([np.ones(len(te)), [math.log(r["B"]) for r in te], [-math.log(r["alpha"]) for r in te]])
            rmse_pw = float(np.sqrt(np.mean((y_te - Xte @ beta) ** 2)))
            return (rmse_pw - rmse_step) / rmse_pw

        pt = eval_cut(recs)
        seeds = cfg["seeds"]
        rng = np.random.default_rng(cfg["rng_seed"])
        idx = rng.integers(0, len(seeds), size=(20000, len(seeds)))
        cache = {}
        cuts = []
        for ix in idx:
            k = tuple(sorted(ix))
            if k not in cache:
                cache[k] = eval_cut([r for i in k for r in recs if r["seed"] == seeds[i]])
            cuts.append(cache[k])
        ci = [float(np.percentile(cuts, 2.5)), float(np.percentile(cuts, 97.5))]
        out[tag] = (pt, ci)
    return out


# Load receipts once at module load
RC32 = json.load(open(ROOT / "experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/results/recompute32.json"))
S05 = json.load(open(ROOT / "experiments/archive/05_pretraining_history_and_retention/expt_v1/results/prediction_summary.json"))
S09 = json.load(open(ROOT / "experiments/archive/09_headroom_bounded_rlvr_utility_law/expt_v1/results/gates.json"))
S11 = json.load(open(ROOT / "experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/results/intervention_summary.json"))
RC31 = json.load(open(ROOT / "experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/independent_recompute/recompute_results.json"))
S35 = json.load(open(ROOT / "experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/summary35.json"))
D13_G = json.load(open(ROOT / "experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/gates.json"))
D22B = json.load(open(ROOT / "experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/analysis.json"))["by_arm"]["vision"]
D24 = json.load(open(ROOT / "experiments/24_similarity_alignment_complexity/expt_v1/results/gates.json"))
D26 = json.load(open(ROOT / "experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/analysis.json"))
D28 = json.load(open(ROOT / "experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/expt_v1/results/recompute28.json"))
D29 = json.load(open(ROOT / "experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/analysis.json"))
EXP30 = ROOT / "experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026"
S30 = json.loads((EXP30 / "summary30.json").read_text())  # immutable three-seed contrasts
COVERAGE = json.loads((EXP30 / "wave4/inventory.json").read_text())
WAVE4 = json.loads((EXP30 / "wave4/summary.json").read_text())
DONE, TOTAL, PENDING = (COVERAGE[k] for k in ("n_done_registry", "n_total_registry", "n_pending_registry"))
S36 = json.load(open(ROOT / "experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/summary36.json"))["collapse"]
S37 = json.load(open(ROOT / "experiments/37_two_batch_anchor_identifiability_start_25Dec2026/summary37.json"))["exp26_splits"]["two_batch_B16_B128_to_B64"]
S38 = json.load(open(ROOT / "experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/summary38.json"))
S39 = json.load(open(ROOT / "experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/summary39.json"))
S41 = json.load(open(ROOT / "experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/summary41.json"))
G1S3 = json.load(open(ROOT / "experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/g1s3_regrade_report.json"))
PW39 = _compute_exp39_batch_aware_powerlaw()


def verify_tex_content(tex: str) -> tuple[int, list[str]]:
    fails: list[str] = []
    checked = 0

    assert "\\section{Controlled Reversals" in tex and "\\section{Complexity, Shared Structure" in tex
    assert "\\section{Real Language Model Tests" in tex and "\\appendix" in tex
    sec_a = tex.split("\\section{Controlled Reversals", 1)[1].split("\\section{Complexity, Shared Structure", 1)[0]
    sec_b = tex.split("\\section{Complexity, Shared Structure", 1)[1].split("\\section{Real Language Model Tests", 1)[0]
    sec_d = tex.split("\\section{Real Language Model Tests", 1)[1].split("\\section{Discussion and Limitations}", 1)[0]
    sec_d1, cost_main = sec_d.split("\\paragraph{Can we forecast the cost of diluting the training data?", 1)
    sec_d2 = tex.split(r"\label{app:cost}", 1)[1]
    sec_app = tex.split("\\appendix", 1)[1]

    def must_in(block: str, label: str, needle: str):
        nonlocal checked
        checked += 1
        if needle not in block:
            fails.append(f"MISSING {label}: expected {needle!r}")

    def must_seq(block: str, label: str, ordered_substrings: list[str]):
        """Verify ordered exact substrings appear sequentially within a scoped block."""
        nonlocal checked
        checked += 1
        pos = 0
        for sub in ordered_substrings:
            idx = block.find(sub, pos)
            if idx == -1:
                fails.append(f"MISSING_SEQ {label}: {sub!r} not found after pos {pos}")
                return
            pos = idx + len(sub)

    # 1. Track A section-scoped checks
    must_in(sec_a, "Study 03 e_low", f"{RC32['studies']['03']['stats']['e_low']['estimate']*100:.2f}")
    must_in(sec_a, "Study 03 e_high", f"{RC32['studies']['03']['stats']['e_high']['estimate']*100:.2f}")
    must_in(sec_a, "Study 06 pure_low", f"{RC32['studies']['06']['stats']['pure_single_vs_double_low']['estimate']*100:.2f}")
    must_in(sec_a, "Study 06 pure_high", f"{RC32['studies']['06']['stats']['pure_double_vs_single_high']['estimate']*100:.2f}")
    s05_row = next(c for c in S05["comparisons"] if c["axis"] == "joint" and c["baseline"] == "stable_base" and c["extended"] == "stable_difficulty")
    must_in(sec_a, "Study 05 probe RMSE cut", f"{s05_row['relative_rmse_reduction']*100:.2f}\\%")
    must_in(sec_a, "Study 09 headroom repair", f"{S09['gates']['gate1_structural_repair']['relative_rmse_reduction']['estimate']*100:.2f}\\%")
    must_in(sec_a, "Study 11 pure_low", f"{S11['statistics']['pure_low']['estimate']*100:.2f}")
    must_in(sec_a, "Study 11 pure_high", f"{S11['statistics']['pure_high']['estimate']*100:.2f}")
    must_in(sec_a, "Exp 31 D1 CE gap", f"{RC31['D1_c3000']['G4a']['mean']:.3f}")
    must_in(sec_a, "Exp 31 D2 CE gap", f"{RC31['D2_c3000']['G4a']['mean']:.3f}")
    must_in(sec_a, "Exp 31 D1 same CE", f"{RC31['D1_c3000']['G4a']['mean_CE_same']:.3f}")
    must_in(sec_a, "Exp 31 D1 cross CE", f"{RC31['D1_c3000']['G4a']['mean_CE_other']:.3f}")
    must_in(sec_a, "Exp 31 D2 same CE", f"{RC31['D2_c3000']['G4a']['mean_CE_same']:.3f}")
    must_in(sec_a, "Exp 31 D2 cross CE", f"{RC31['D2_c3000']['G4a']['mean_CE_other']:.3f}")
    must_in(sec_a, "Exp 35 Arm B step 300 pure_low", f"{S35['arms']['B']['pooled_by_step']['300']['pure_low'][0]:.2f}")
    must_in(sec_a, "Exp 35 Arm B step 300 pure_high", f"{S35['arms']['B']['pooled_by_step']['300']['pure_high'][0]:.2f}")
    must_in(sec_a, "Exp 35 Arm B w384 peak align", f"{S35['arms']['B']['peak_info']['384']['align_pp']:.2f}")
    must_in(sec_a, "Exp 35 Arm A step 3000 pure_low", f"{S35['arms']['A']['pooled_by_step']['3000']['pure_low'][0]:.2f}")
    must_in(sec_a, "Exp 35 Arm A step 15000 pure_low", f"{S35['arms']['A']['pooled_by_step']['15000']['pure_low'][0]:.2f}")

    # 2. Track B section-scoped checks (zero cross-collision between Exp 26 0.619, Exp 36 0.819, Exp 37 0.819)
    must_in(sec_b, "Exp 13-GPU G6 M_K(L)/M_K(S)", f"{D13_G['G6']['ratio_L_over_S']:.3f}")
    must_in(sec_b, "Exp 22b real transfer", f"{D22B['real_p0_transfer']['mean']:.3f}")
    must_in(sec_b, "Exp 22b shuffled transfer", f"{D22B['P1_shuffled_p0_transfer']['mean']:.3f}")
    must_in(sec_b, "Exp 22b r2_diff", f"{D22B['P2_P3_real_p0']['r2_diff']:.3f}")
    must_in(sec_b, "Exp 22b margin rho", f"{D22B['P2_P3_real_p0']['rho']:.3f}")
    must_in(sec_b, "Exp 24 G3 RMSE worsening", f"{D24['detail']['G3']['reduction']*100:.1f}\\%")
    must_in(sec_b, "Exp 26 G1 e_B anchored", f"e_B(\\alpha=1) = {D26['gates']['G1']['value']:.3f}")
    must_in(sec_b, "Exp 26 G2 delta_B hmm", f"{D26['gates']['G2']['value']:.3f}")
    must_in(sec_b, "Exp 26 G3 RMSE cut", f"{D26['gates']['G3']['value']*100:.1f}\\%")
    must_in(sec_b, "Exp 26 G4 delta_B masked", f"{D26['gates']['G4']['value']:.3f}")
    must_in(sec_b, "Exp 26 G5 val-tuned LR shift", f"+{D26['gates']['G5']['value']:.3f}")
    must_in(sec_b, "Exp 29 G5 cosine RMSE cut", f"{D29['gates']['G5']['value']*100:.1f}\\%")
    must_in(sec_b, "Exp 29 G3 diff B=128", f"+{D29['gates']['G3']['value']:.3f}")
    must_in(sec_b, "Exp 29 G4 diff B=16", f"{D29['gates']['G4']['value']:.3f}")
    must_seq(sec_b, "Exp 36 interior R2 & RMSE anchored", [
        f"out-of-sample log-$R^2 = {S36['out_of_sample_B16_B64_interior']['log_r2']:.3f}",
        f"log-RMSE $= {S36['out_of_sample_B16_B64_interior']['log_rmse']:.3f}",
    ])
    must_in(sec_b, "Exp 36 in-sample log-R2", f"{S36['in_sample_B128_interior']['log_r2']:.3f}")
    must_in(sec_b, "Exp 36 all4 log-RMSE", f"{S36['out_of_sample_B16_B64_all4cells']['log_rmse']:.3f}")
    must_in(sec_b, "Exp 36 all4 log-R2", f"{S36['out_of_sample_B16_B64_all4cells']['log_r2']:.3f}")
    must_in(sec_b, "Exp 36 M|8 boundary log-R2", f"{S36['out_of_sample_B16_B64_M8_boundary']['log_r2']:.3f}")
    must_seq(sec_b, "Exp 37 2-batch anchor all-4 R2 & RMSE & M|8 anchored", [
        "Exp~37",
        f"0.310 \\to {S37['all4_log_rmse']:.3f}",
        f"+{S37['m8_log_r2']:.3f}$, all-4 log-$R^2 = {S37['all4_log_r2']:.3f}$",
    ])

    # 3. Track D part 1: 10M 3-seed re-grade + Exp 30 (22/49 interim) + Exp 28 seed-0
    r_5e6 = G1S3["readout"]["gsm8k_E_minus_H@5e-06"]
    r_2e5 = G1S3["readout"]["gsm8k_E_minus_H@2e-05"]
    r_int = G1S3["readout"]["gsm8k_interaction_lr"]
    must_seq(sec_d1, "10M 3-seed re-grade E-H and LR interaction", [
        "10M-token 3-seed re-grade, GSM8K $\\text{E}-\\text{H}$ is",
        f"${r_5e6['mean']:.2f}\\,[{r_5e6['ci95_items'][0]:.2f}, +{r_5e6['ci95_items'][1]:.2f}]$ pp",
        f"$+{r_2e5['mean']:.2f}\\,[+{r_2e5['ci95_items'][0]:.2f}, +{r_2e5['ci95_items'][1]:.2f}]$ pp",
        f"$[{r_2e5['ci95_seeds_t'][0]:.2f}, +{r_2e5['ci95_seeds_t'][1]:.2f}]$ pp",
        f"LR interaction $+{r_int['mean']:.2f}\\,[+{r_int['ci95_items'][0]:.2f}, +{r_int['ci95_items'][1]:.2f}]$ pp",
    ])

    c30 = S30["completed_3seed_contrasts"]
    p30_e = S30["completed_3seed_arms"]["E"]["poetry_minus_base_bpb"]
    p30_d10 = S30["diluted_l1_web_poetry_3seed"]["L1_a0.10_web0.90"]
    p30_d03 = S30["diluted_l1_web_poetry_3seed"]["L1_a0.03_web0.97"]
    g3_30 = S30["g3_L1_3seed_dilution_slice"]
    c1_30 = S30["g3_C1_3seed_complexity_multiplier"]

    must_seq(sec_d1, "Exp 30 denominators n=1,319, n=262, n=1,000", ["$n{=}1{,}319$", "$n{=}262$", "$n{=}1{,}000$"])
    must_in(
        sec_d1,
        "Exp 30 coverage and sub-plan counts",
        f"Exp~30, {COVERAGE['n_done_registry']}/{COVERAGE['n_total_registry']} runs complete, {COVERAGE['n_failed_registry']} failed: "
        f"\\texttt{{g1}} {COVERAGE['plan_progress']['g1']['n_done']}/{COVERAGE['plan_progress']['g1']['n_total']}, "
        f"\\texttt{{g2}} {COVERAGE['plan_progress']['g2']['n_done']}/{COVERAGE['plan_progress']['g2']['n_total']}, "
        f"\\texttt{{g3}} {COVERAGE['plan_progress']['g3']['n_done']}/{COVERAGE['plan_progress']['g3']['n_total']}",
    )
    must_seq(sec_d1, "Exp 30 complete 3-seed H, E, M, A1, A2, A3a, A3b, Hrep, and poetry", [
        f"${S30['completed_3seed_arms']['H']['gsm8k_pct']['mean']:.2f}\\%$ GSM8K",
        f"$+{c30['H_minus_base_gsm8k']['estimate_pts']:.2f}\\,[+{c30['H_minus_base_gsm8k']['item_boot_ci95'][0]:.2f}, +{c30['H_minus_base_gsm8k']['item_boot_ci95'][1]:.2f}]$ pp over base ${S30['base_model']['gsm8k_pct']:.2f}\\%$",
        f"${S30['completed_3seed_arms']['E']['gsm8k_pct']['mean']:.2f}\\%$",
        f"${S30['completed_3seed_arms']['M']['gsm8k_pct']['mean']:.2f}\\%$ ($\\text{{M}}-\\text{{E}} = +{c30['M_minus_E_gsm8k']['estimate_pts']:.2f}\\,[{c30['M_minus_E_gsm8k']['item_boot_ci95'][0]:.2f}, +{c30['M_minus_E_gsm8k']['item_boot_ci95'][1]:.2f}]$ pp)",
        f"\\textbf{{A1}} ($\\text{{E}}-\\text{{H}}$) is ${c30['A1_E_minus_H_gsm8k']['estimate_pts']:.2f}\\,[{c30['A1_E_minus_H_gsm8k']['item_boot_ci95'][0]:.2f}, +{c30['A1_E_minus_H_gsm8k']['item_boot_ci95'][1]:.2f}]$ pp",
        f"\\textbf{{A2}} (MATH-500 L4--5 $\\text{{H}}-\\text{{E}}$) $= +{c30['A2_H_minus_E_math500_L45']['estimate_pts']:.2f}\\,[{c30['A2_H_minus_E_math500_L45']['item_boot_ci95'][0]:.2f}, +{c30['A2_H_minus_E_math500_L45']['item_boot_ci95'][1]:.2f}]$ pp",
        f"\\textbf{{A3a}} (\\texttt{{H}} step 160 minus step 610) $= {c30['A3a_H_step160_minus_step610_gsm8k']['estimate_pts']:.2f}\\,[{c30['A3a_H_step160_minus_step610_gsm8k']['item_boot_ci95'][0]:.2f}, +{c30['A3a_H_step160_minus_step610_gsm8k']['item_boot_ci95'][1]:.2f}]$ pp",
        f"step 160 minus step 610 $= +{c30['Hrep_step160_minus_step610_gsm8k']['estimate_pts']:.2f}\\,[+{c30['Hrep_step160_minus_step610_gsm8k']['item_boot_ci95'][0]:.2f}, +{c30['Hrep_step160_minus_step610_gsm8k']['item_boot_ci95'][1]:.2f}]$ pp",
        f"\\textbf{{A3b}} ($\\text{{H}}-\\text{{Hrep}}$) is $+{c30['A3b_H_minus_Hrep_gsm8k']['estimate_pts']:.2f}\\,[+{c30['A3b_H_minus_Hrep_gsm8k']['item_boot_ci95'][0]:.2f}, +{c30['A3b_H_minus_Hrep_gsm8k']['item_boot_ci95'][1]:.2f}]$ pp",
        f"$+{p30_e['mean']:.4f}\\,[+{p30_e['item_boot_ci95'][0]:.4f}, +{p30_e['item_boot_ci95'][1]:.4f}]$",
        f"${p30_d10['mean']:.4f}$ and ${p30_d03['mean']:.4f}$ bpb",
    ])
    must_seq(sec_d1, "Exp 30 g3 C1 M_K, L1 0/9 censoring, e_alpha, own-thr sensitivity, and T* ratio", [
        f"\\textbf{{C1}} $M_K = {c1_30['M_K_geom_mean']:.3f}$ ($t(2)$ $[{c1_30['M_K_seed_t95'][0]:.3f}, {c1_30['M_K_seed_t95'][1]:.3f}]$",
        "$0/9$ censored",
        f"$e_\\alpha(L_1) = {g3_30['e_alpha_L1_ols_pooled']:.3f}$",
        f"$[{g3_30['e_alpha_L1_seed_t95'][0]:.3f}, {g3_30['e_alpha_L1_seed_t95'][1]:.3f}]$",
        f"own-threshold ${g3_30['e_alpha_L1_own_thr_sensitivity']['mean']:.3f}\\,[{g3_30['e_alpha_L1_own_thr_sensitivity']['seed_t95'][0]:.3f}, {g3_30['e_alpha_L1_own_thr_sensitivity']['seed_t95'][1]:.3f}]$",
        f"${g3_30['T_star_ratio_a0.03_over_a1.0']:.2f}\\times$",
        f"${g3_30['cells']['0.03']['fraction_of_alpha1_gain']*100:.1f}\\%$",
        f"$\\text{{H}}-\\text{{web}} = +{D28['descriptive']['H_minus_N_gsm8k']['estimate_pts']:.2f}",
    ])
    must_in(
        sec_d1,
        "Exp 30 main-tier plan-level gates strictly NOT_ESTABLISHED",
        f"Because {COVERAGE['n_pending_registry']}/{COVERAGE['n_total_registry']} main-tier runs remain queued, all official plan-level gates (A1--A3b, B1--B2, C1--C2) remain \\textsc{{not\\_established}}.",
    )

    must_in(tex.split(r"\section{Controlled Reversals", 1)[0], "Exp 30 framework method",
            r"20,000 paired draws, Bonferroni-adjusted 97.5\% intervals conditional on seed 0")
    must_in(sec_d1, "Exp 30 plan-specific method",
            r"For the poetry ratios we report 97.5\% intervals from 20,000 paired whole-book draws.")
    # Check both signs, endpoint levels, fit counts and the missing-seed boundary.
    w = WAVE4
    assert w["inventory"] == COVERAGE
    assert w["matched_seeds"] == w["web_seeds"] == [0]
    assert w["document"]["nonpositive_D"] == w["book"]["nonpositive_D"] == 0
    poetry = sec_app.split(r"\label{app:poetry}", 1)[1].split(r"\label{app:cost}", 1)[0]

    def pair(values, pct=False):
        if pct:
            return f"[{100*values[0]:.2f},{100*values[1]:.2f}]\\%"
        return f"[{values[0]:.5f},{values[1]:.5f}]"

    must_seq(sec_d1, "Exp 30 matched seed, D and both signed advantages", [
        "Only seed 0 has a matching poetry run.",
        f"reduces loss by $D={w['point']['D']:.5f}$ bpb",
        f"hard math raises it by ${-w['arms']['H']['gain']:.5f}$ bpb",
        f"${100*w['point']['B1']:+.2f}\\%$ relative to the base",
        f"${100*w['point']['B2']:+.2f}\\%$ relative to easy math",
        pair(w["book"]["B1"]["ci97.5"], True), pair(w["book"]["B2"]["ci97.5"], True),
        f"{w['book']['draws']:,} paired whole-book draws", r"Bonferroni-adjusted 97.5\%",
        "one fitted seed",
    ])
    must_seq(poetry, "Exp 30 held-out text and fit counts", [
        f"{w['n_passages']:,} held-out passages from {w['n_books']} Gutenberg books",
        f"{w['bytes']:,} bytes", "only matched training seed is 0",
    ])
    for tag, name in zip(("base", "H", "E", "P", "N"), ("Base model", "Hard math", "Easy math", "Poetry", "Web text")):
        row = w["arms"][tag]
        gain = f"{row['gain']:+.5f}" if tag != "base" else "0"
        must_in(poetry, f"Exp 30 {name} loss and gain", f"{name} & ${row['loss']:.5f}$ & ${gain}$")
    sensitivity = w["sensitivity"]
    must_seq(poetry, "Exp 30 cluster intervals, omissions and threshold", [
        "fig5_poetry_intervals.pdf",
        f"{w['document']['draws']:,} passage draws or {w['book']['draws']:,} whole-book draws",
        pair(w["document"]["D"]["ci95"]), pair(w["book"]["D"]["ci95"]),
        "All draws give positive $D$.",
        pair(w["leave_one_book_out"]["B1"], True), pair(w["leave_one_book_out"]["B2"], True),
        f"{sensitivity['E_minus_H_bpb_all_seeds']:.8f}", f"{sensitivity['target_D_at_B2_0.05']:.8f}",
        f"{sensitivity['required_mean_remaining_gain']:.8f}", "Neither comparison has a final verdict.",
    ])

    # 4. Track D part 2: Exp 38, Exp 39, AND Exp 41 (MMLU)
    e38_t = S38["exploratory_test_nll_150"]
    e38_v = S38["exploratory_val_nll_072"]
    must_seq(sec_d2, "Exp 38 63/63 censoring, offset, masked share elasticity, and adverse val/text cuts", [
        "\\textsc{not\\_established} ($63/63$ right-censored",
        f"$+{S38['base_nll']['test_minus_val_offset']:.3f}$-nat",
        f"$e_B{{=}}{e38_t['point']['e_B_alpha1']:.3f}$",
        f"masked $e_\\alpha(B{{=}}64){{=}}{e38_t['point']['e_alpha_masked_B64']:.3f}\\,[{e38_t['ci95']['e_alpha_masked_B64'][0]:.3f}, {e38_t['ci95']['e_alpha_masked_B64'][1]:.3f}]$",
        f"${e38_t['point']['e_alpha_text_B32']:.3f}$ vs.\\ $0.985 < 1$",
        f"val ${e38_v['point']['rmse_cut_B32_masked']*100:.1f}\\%\\,[{e38_v['ci95']['rmse_cut_B32_masked'][0]*100:.1f}\\%, {e38_v['ci95']['rmse_cut_B32_masked'][1]*100:.1f}\\%]$",
        f"WikiText ${e38_t['point']['rmse_cut_B32_text']*100:.1f}\\%$ test, ${e38_v['point']['rmse_cut_B32_text']*100:.1f}\\%$ val",
    ])

    s39m = S39["models"]
    q3, q3_ci = s39m["qwen3b"]["primary"]["point"], s39m["qwen3b"]["primary"]["ci95"]
    g3, g3_ci = s39m["granite3b"]["primary"]["point"], s39m["granite3b"]["primary"]["ci95"]
    pw_q, pw_g = PW39["qwen3b"], PW39["granite3b"]

    must_seq(sec_d2, "Exp 39 Fig 4 ref, 659/660/16,320 split, censoring, G1/G2/G4/2D-PL, and G3/G5 NE", [
        "\\texttt{cal\\_test} 659 items",
        "\\texttt{heldout\\_test} 64 chunks, $16{,}320$ preds from 660 items",
        "Exp~39 (Appendix Figure~\\ref{fig:exp39}",
        "$1/105$ cens.",
        "$0/105$ cens.",
        "\\textbf{G1}",
        f"{q3['e_B_tobit']:.3f}\\,[{q3_ci['e_B_tobit'][0]:.3f}, {q3_ci['e_B_tobit'][1]:.3f}]$ and ${g3['e_B_tobit']:.3f}\\,[{g3_ci['e_B_tobit'][0]:.3f}, {g3_ci['e_B_tobit'][1]:.3f}]$",
        "\\textbf{G2}",
        f"{q3['e_alpha_masked_B128_tobit']:.3f}\\,[{q3_ci['e_alpha_masked_B128_tobit'][0]:.3f}, {q3_ci['e_alpha_masked_B128_tobit'][1]:.3f}]$ and ${g3['e_alpha_masked_B128_tobit']:.3f}\\,[{g3_ci['e_alpha_masked_B128_tobit'][0]:.3f}, {g3_ci['e_alpha_masked_B128_tobit'][1]:.3f}]$",
        "\\textbf{G4}",
        f"$+{q3['extrap_B128_masked_cut_vs_blind']*100:.1f}\\%\\,[+{q3_ci['extrap_B128_masked_cut_vs_blind'][0]*100:.1f}\\%, +{q3_ci['extrap_B128_masked_cut_vs_blind'][1]*100:.1f}\\%]$ and $+{g3['extrap_B128_masked_cut_vs_blind']*100:.1f}\\%\\,[+{g3_ci['extrap_B128_masked_cut_vs_blind'][0]*100:.1f}\\%, +{g3_ci['extrap_B128_masked_cut_vs_blind'][1]*100:.1f}\\%]$",
        f"$+{pw_q[0]*100:.1f}\\%\\,[+{pw_q[1][0]*100:.1f}\\%, +{pw_q[1][1]*100:.1f}\\%]$ / $+{pw_g[0]*100:.1f}\\%\\,[+{pw_g[1][0]*100:.1f}\\%, +{pw_g[1][1]*100:.1f}\\%]$ post-hoc vs.\\ an unrestricted batch-aware 2D power law",
        "\\textbf{G3}",
        f"${fmt_s3(q3['delta_B_masked_tobit'])} / {fmt_s3(g3['delta_B_masked_tobit'])}$",
        "\\textbf{G5}",
        f"${fmt_s3(q3['diff_text_minus_masked_tobit'])} / {fmt_s3(g3['diff_text_minus_masked_tobit'])} < 0.05$) stay \\textsc{{NE}}.",
    ])

    s41m = S41["models"]
    q41, q41_ci = s41m["qwen3_06b"]["primary"]["point"], s41m["qwen3_06b"]["primary"]["ci95"]
    sm41, sm41_ci = s41m["smollm2_360m"]["primary"]["point"], s41m["smollm2_360m"]["primary"]["ci95"]
    must_seq(sec_d2, "Exp 41 MMLU PREREG, 0/105 cens., G1/G2/G4a/G5/G3, and G4b vs 2D power law NE", [
        "Exp~41 (210 pre-registered runs, \\texttt{PREREG.md}, exact log-linear crossing",
        "$0/105$ and $0/105$ cens.",
        "128 packed MMLU \\texttt{test} chunks ($32{,}640$ preds from $14{,}015$ deduped items",
        "\\textbf{G1}",
        f"(${q41['e_B_tobit']:.3f}\\,[{q41_ci['e_B_tobit'][0]:.3f}, {q41_ci['e_B_tobit'][1]:.3f}]$ and ${sm41['e_B_tobit']:.3f}\\,[{sm41_ci['e_B_tobit'][0]:.3f}, {sm41_ci['e_B_tobit'][1]:.3f}]$)",
        "\\textbf{G2}",
        f"(${q41['e_alpha_masked_B128_tobit']:.3f}\\,[{q41_ci['e_alpha_masked_B128_tobit'][0]:.3f}, {q41_ci['e_alpha_masked_B128_tobit'][1]:.3f}]$ and ${sm41['e_alpha_masked_B128_tobit']:.3f}\\,[{sm41_ci['e_alpha_masked_B128_tobit'][0]:.3f}, {sm41_ci['e_alpha_masked_B128_tobit'][1]:.3f}]$)",
        "\\textbf{G4a}",
        f"($+{q41['extrap_B128_masked_cut_vs_blind']*100:.1f}\\%\\,[+{q41_ci['extrap_B128_masked_cut_vs_blind'][0]*100:.1f}\\%, +{q41_ci['extrap_B128_masked_cut_vs_blind'][1]*100:.1f}\\%]$ and $+{sm41['extrap_B128_masked_cut_vs_blind']*100:.1f}\\%\\,[+{sm41_ci['extrap_B128_masked_cut_vs_blind'][0]*100:.1f}\\%, +{sm41_ci['extrap_B128_masked_cut_vs_blind'][1]*100:.1f}\\%]$)",
        "\\textbf{G5}",
        f"($+{q41['diff_text_minus_masked_tobit']:.3f}\\,[+{q41_ci['diff_text_minus_masked_tobit'][0]:.3f}, +{q41_ci['diff_text_minus_masked_tobit'][1]:.3f}]$ and $+{sm41['diff_text_minus_masked_tobit']:.3f}\\,[+{sm41_ci['diff_text_minus_masked_tobit'][0]:.3f}, +{sm41_ci['diff_text_minus_masked_tobit'][1]:.3f}]$",
        "\\textbf{G3}",
        f"($+{q41['delta_B_masked_tobit']:.3f}\\,[+{q41_ci['delta_B_masked_tobit'][0]:.3f}, +{q41_ci['delta_B_masked_tobit'][1]:.3f}]$",
        f"${fmt_s3(sm41['delta_B_masked_tobit'])}\\,[{fmt_s3(sm41_ci['delta_B_masked_tobit'][0])}, {fmt_s3(sm41_ci['delta_B_masked_tobit'][1])}]$ \\textsc{{NE}}",
        "\\textbf{G4b} vs.\\ the 3-parameter batch-aware 2D power law is \\textsc{not\\_established}",
        f"$+{q41['extrap_B128_masked_cut_vs_2d_powerlaw']*100:.1f}\\%\\,[{q41_ci['extrap_B128_masked_cut_vs_2d_powerlaw'][0]*100:.1f}\\%, +{q41_ci['extrap_B128_masked_cut_vs_2d_powerlaw'][1]*100:.1f}\\%]$",
        f"${sm41['extrap_B128_masked_cut_vs_2d_powerlaw']*100:.1f}\\%\\,[{sm41_ci['extrap_B128_masked_cut_vs_2d_powerlaw'][0]*100:.1f}\\%, {sm41_ci['extrap_B128_masked_cut_vs_2d_powerlaw'][1]*100:.1f}\\%]$",
    ])

    S42 = json.loads((ROOT / "experiments/42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/summary42.json").read_text())
    p42, ci42 = S42["primary"]["point"], S42["primary"]["ci95"]
    must_seq(sec_d2, "Exp 42 batch-scaled LR G4b NE, e_B sign flip, G2 supported", [
        "Exp~42 then pre-registered a McCandlish-style batch-scaled follow-up",
        "$0/60$ cens.",
        f"$-103.6\\%\\,[{ci42['extrap_B128_masked_cut_vs_2d_powerlaw'][0]*100:.1f}\\%, {ci42['extrap_B128_masked_cut_vs_2d_powerlaw'][1]*100:.1f}\\%]$",
        f"$e_B=-0.076\\,[{ci42['e_B_tobit'][0]:.3f}, {ci42['e_B_tobit'][1]:.3f}]$",
        f"$-140.0\\%\\,[{ci42['extrap_B128_masked_cut_vs_blind'][0]*100:.1f}\\%, {ci42['extrap_B128_masked_cut_vs_blind'][1]*100:.1f}\\%]$",
        f"$0.184\\,[{ci42['e_alpha_masked_B128_tobit'][0]:.3f}, {ci42['e_alpha_masked_B128_tobit'][1]:.3f}]$",
    ])
    if abs(p42["extrap_B128_masked_cut_vs_2d_powerlaw"] + 1.036018) > 5e-4:
        fails.append("Exp 42 G4b point estimate drifted from summary42.json")
    if S42["gates"]["G4b_extrap_B128_vs_2d_powerlaw"] != "NOT_ESTABLISHED":
        fails.append("Exp 42 G4b gate is not NOT_ESTABLISHED")

    # The narrative in section 6 summarizes the detailed checks in Appendix C.
    blind = "extrap_B128_masked_cut_vs_blind"
    power = "extrap_B128_masked_cut_vs_2d_powerlaw"
    must_seq(cost_main, "Section 6 forecast results and negative controls", [
        "63 runs", f"{S38['base_nll']['test_minus_val_offset']:.3f}",
        *[f"${100*m[blind]:.1f}\\%$" for m in (q3, g3)],
        *[f"${100*v[0]:.1f}\\%$" for v in (pw_q, pw_g)],
        *[f"${100*m[blind]:.1f}\\%$" for m in (q41, sm41)],
        *[f"${100*m[power]:+.1f}\\%\\,[{100*ci[power][0]:.1f},{100*ci[power][1]:.1f}]\\%$"
          for m, ci in ((q41, q41_ci), (sm41, sm41_ci))],
        f"${-100*p42[power]:.1f}\\%$ higher", f"[{-100*ci42[power][1]:.1f},{-100*ci42[power][0]:.1f}]\\%",
        f"${100*p42[blind]:.1f}\\%$",
        f"$e_\\alpha={p42['e_alpha_masked_B128_tobit']:.3f}$",
    ])

    # 5. Mandatory statements & Appendix Table 3 row-by-row checks
    must_in(tex, "Mandatory Impact Statement", "\\section*{Impact Statement}")
    must_in(tex, "Mandatory AI Disclosure Statement", "\\section*{AI Disclosure Statement}")
    app_lines = {ln.split("&", 1)[0].strip(): ln.strip() for ln in sec_app.splitlines() if "&" in ln}
    checked += 7
    if "Rev./repair Supp.; 03 law \\& 04 probe NE" not in app_lines.get("Studies 03--04", ""):
        fails.append("BAD Table 3 Studies 03--04 row")
    if "Jackknife $t(7)$ / 20k perm." not in app_lines.get("Exp 31", ""):
        fails.append("BAD Table 3 Exp 31 row")
    if "$63/63$ cens." not in app_lines.get("Exp 38", "") or "G1--G4 NE (+Expl.)" not in app_lines.get("Exp 38", ""):
        fails.append("BAD Table 3 Exp 38 row")
    r39 = app_lines.get("Exp 39", "")
    if f"G1 ${q3['e_B_tobit']:.3f}/{g3['e_B_tobit']:.3f}$" not in r39 and f"G1 {q3['e_B_tobit']:.3f}/{g3['e_B_tobit']:.3f}" not in r39:
        fails.append("BAD Table 3 Exp 39 G1 values")
    if not r39.endswith("& G1/2/4 Supp.; G3/5 NE \\\\"):
        fails.append(f"BAD Table 3 Exp 39 status: {r39!r}")
    r41 = app_lines.get("Exp 41", "")
    if f"G1 ${q41['e_B_tobit']:.3f}/{sm41['e_B_tobit']:.3f}$" not in r41 or "G4b vs.\\ 2D-PL $+19.8\\%/-149.6\\%$" not in r41 or not r41.endswith("& Q3 5/6, Sm 4/6 Supp.; G4b NE \\\\"):
        fails.append(f"BAD Table 3 Exp 41 row: {r41!r}")
    r42 = app_lines.get("Exp 42", "")
    if "G4b vs.\\ 2D-PL $-103.6\\%$" not in r42 or not r42.endswith("& G2 Supp.; G1/G4a/G4b NE \\\\"):
        fails.append(f"BAD Table 3 Exp 42 row: {r42!r}")
    r30 = app_lines.get("Exps 28, 30", "")
    want_r30_frag = f"{COVERAGE['n_done_registry']}/{COVERAGE['n_total_registry']} DONE"
    want_r30_ea = f"e_\\alpha{{=}}{g3_30['e_alpha_L1_ols_pooled']:.3f}$; {COVERAGE['n_pending_registry']}/{COVERAGE['n_total_registry']} queued"
    if want_r30_frag not in r30 or want_r30_ea not in r30 or not r30.endswith("& Main tier NE \\\\"):
        fails.append(f"BAD Table 3 Exps 28, 30 row: {r30!r}")

    return checked, fails


def verify_pdf_pages_and_fonts(pdf_text: str, fonts_out: str) -> tuple[int, list[str], dict]:
    fails: list[str] = []
    checked = 0
    pages = pdf_text.split("\x0c")
    ref_page = next((i for i, pg in enumerate(pages, start=1) if "References\n" in pg), None)
    ai_page = next((i for i, pg in enumerate(pages, start=1) if "AI Disclosure Statement" in pg), None)

    non_ref_txt = pdf_text.split("References\n")[0] if "References\n" in pdf_text else pdf_text
    if "\nA. " in pdf_text:
        non_ref_txt += "\n" + pdf_text.split("\nA. ", 1)[1]
    for bad in ["Brando", "Miranda", "Stanford", "STAIR", "brando90", "skampere", "Sherlock", "mercury", "FarmShare", "SNAP", "Vals"]:
        checked += 1
        if re.search(rf"\b{re.escape(bad)}\b", non_ref_txt, re.IGNORECASE):
            fails.append(f"ANONYMITY_LEAK outside References: {bad!r}")
    for stale in ["43/49", "36/49", "13/49", "18/49", "31/49", "21/49", "28/49", "10/16", "12/16", "8/37", "11/37"]:
        if stale in (f"{DONE}/{TOTAL}", f"{PENDING}/{TOTAL}"):
            continue
        checked += 1
        if stale in pdf_text:
            fails.append(f"STALE_EXP30_COUNT in compiled PDF: {stale!r}")

    # Strict ICML Type-1 font check (zero Type 3 AND zero TrueType/CID TrueType)
    checked += 1
    font_lines = [ln for ln in fonts_out.splitlines()[2:] if ln.strip()]
    bad_fonts = [ln for ln in font_lines if ("Type 1" not in ln) or ("Type 3" in ln) or ("TrueType" in ln)]
    if bad_fonts:
        fails.append("NON_TYPE1_FONT_DETECTED:\n" + "\n".join(bad_fonts))

    # Strict page limit check: References on page 9 AND zero pre-References body prose lines on References page
    checked += 1
    if ref_page is None:
        fails.append("Could not locate References page in PDF")
    elif ref_page != 9:
        fails.append(f"MAIN_BODY_LENGTH: References start on page {ref_page} (must be 9)")
    else:
        pre_ref_chunk = pages[ref_page - 1].split("References\n", 1)[0]
        body_spill_lines = [
            ln.strip() for ln in pre_ref_chunk.splitlines()
            if ln.strip()
            and not ln.strip().isdigit()
            and "The Difficulty Confound:" not in ln
        ]
        if body_spill_lines:
            fails.append(f"PRE_REF_BODY_SPILLOVER onto page {ref_page}: {body_spill_lines}")

    checked += 1
    if ai_page is None or ai_page != 8:
        fails.append(f"AI_DISCLOSURE_PAGE: {ai_page} (must be 8)")

    meta = {"total_pages": len(pages) - 1, "ai_page": ai_page, "ref_page": ref_page, "n_fonts": len(font_lines)}
    return checked, fails, meta


def run_negative_self_tests(tex: str, pdf_text: str, fonts_out: str) -> int:
    """Verify that deliberate corruptions + Page-9 spillover are caught."""
    tex_mutations = [
        ("Mislabeled resampling unit", "20,000 paired whole-book draws.", "20,000 paired item draws."),
        ("Poetry B1 reversed", r"$-19.03\%$ relative to the base", r"$+19.03\%$ relative to the base"),
        ("Book CI moved across the ceiling", r"[0.13,4.59]\%", r"[0.13,5.59]\%"),
        ("Seed 0 wrongly generalized", "Only seed 0 has a matching", "Each seed has a matching"),
        ("B2 equality drift", "0.03777074", "0.00000001"),
        ("Exp 42 direction reversed", r"$103.6\%$ higher", r"$103.6\%$ lower"),
        ("LR interaction +2.81 -> +99.81", "LR interaction $+2.81", "LR interaction $+99.81"),
        ("L1 censoring 0/9 -> 8/9", "$0/9$ censored", "$8/9$ censored"),
        ("M-E reversed to E-M", "\\text{M}-\\text{E} = +0.76", "\\text{E}-\\text{M} = +0.76"),
        ("Cal sample size 659 -> 777", "\\texttt{cal\\_test} 659 items", "\\texttt{cal\\_test} 777 items"),
        ("Exp 38 censoring 63/63 -> 0/63", "($63/63$ right-censored", "($0/63$ right-censored"),
        ("Table 3 Exp 39 G3/5 NE -> Supp.", "& G1/2/4 Supp.; G3/5 NE \\\\", "& G1--G5 Supp. \\\\"),
        ("Table 3 Exp 41 G4b NE -> Supp.", "& Q3 5/6, Sm 4/6 Supp.; G4b NE \\\\", "& Q3 6/6, Sm 6/6 Supp. \\\\"),
        ("Exp 41 SmolLM2 G4b -149.6% -> +49.6%", "$-149.6\\%\\,[-502.2\\%, -18.6\\%]$", "$+49.6\\%\\,[-502.2\\%, -18.6\\%]$"),
        ("Table 3 Exp 30 premature completion", f"{DONE}/{TOTAL} DONE", "49/49 DONE"),
        ("Table 3 Exp 30 e_alpha 0.271 -> 0.971", "e_\\alpha{=}0.271$; " + f"{PENDING}/{TOTAL} queued", "e_\\alpha{=}0.971$; " + f"{PENDING}/{TOTAL} queued"),
        ("Table 3 Exp 30 Main tier NE -> Supp.", "& Main tier NE \\\\", "& Main tier Supp. \\\\"),
    ]
    for label, orig, bad in tex_mutations:
        assert orig in tex, f"Self-test anchor missing for {label}: {orig!r}"
        _, fls = verify_tex_content(tex.replace(orig, bad, 1))
        assert fls, f"SELF_TEST_FAIL: verifier did NOT catch {label}"

    spilled_pdf = pdf_text.replace("References\n", "Spilled disclosure line.\nReferences\n", 1)
    _, pdf_fls, _ = verify_pdf_pages_and_fonts(spilled_pdf, fonts_out)
    assert pdf_fls, "SELF_TEST_FAIL: verifier did NOT catch pre-References Page-9 spillover"
    return len(tex_mutations) + 1


def main() -> None:
    tex = TEX_PATH.read_text()
    c1, f1 = verify_tex_content(tex)
    assert PDF_PATH.exists(), f"PDF not found: {PDF_PATH}"
    pdf_text = subprocess.check_output(["pdftotext", str(PDF_PATH), "-"], text=True)
    fonts_out = subprocess.check_output(["pdffonts", str(PDF_PATH)], text=True)
    c2, f2, meta = verify_pdf_pages_and_fonts(pdf_text, fonts_out)

    fails = f1 + f2
    total_checks = c1 + c2
    if fails:
        print("\n".join(fails))
        print(f"VERIFY_NUMBERS FAIL ({total_checks} checks, {len(fails)} failures)")
        sys.exit(1)

    n_neg = run_negative_self_tests(tex, pdf_text, fonts_out)
    print(
        f"PDF pages={meta['total_pages']}, AI_Disclosure_page={meta['ai_page']} (0 spillover onto p.{meta['ref_page']}), "
        f"References_start_page={meta['ref_page']}, Type1_fonts={meta['n_fonts']}/{meta['n_fonts']}, anonymity_checks=OK"
    )
    print(f"VERIFY_NUMBERS PASS ({total_checks}/{total_checks} positive checks + {n_neg}/{n_neg} negative-mutation controls OK)")


if __name__ == "__main__":
    main()
