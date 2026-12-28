#!/usr/bin/env python3
"""Programmatic verification for paper_latex_and_notes/icml2027/00_main.tex & 00_main_icml2027.pdf.
Checks:
  1. Dynamic receipt-backed verification of reported numbers across Tracks A, B, D, Exp 31, Exp 34, Exp 35, and Exp 36.
  2. Double-blind anonymity: zero self-identifying strings in PDF text before References.
  3. Strict ICML 8-page main body (References start on page <= 9).
"""
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TEX = (HERE / "00_main.tex").read_text()
PDF = HERE / "00_main_icml2027.pdf"

fails = []
checked = 0


def must_contain(label: str, needle: str):
    global checked
    checked += 1
    if needle not in TEX:
        fails.append(f"MISSING {label}: expected {needle!r} in 00_main.tex")


# 1. Track A receipts (Studies 03, 05, 06, 09, 11)
rc32 = json.load(open(ROOT / "experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/results/recompute32.json"))
must_contain("Study 03 e_low", f"{rc32['studies']['03']['stats']['e_low']['estimate']*100:.2f}")
must_contain("Study 03 e_high", f"{rc32['studies']['03']['stats']['e_high']['estimate']*100:.2f}")
must_contain("Study 06 pure_low", f"{rc32['studies']['06']['stats']['pure_single_vs_double_low']['estimate']*100:.2f}")
must_contain("Study 06 pure_high", f"{rc32['studies']['06']['stats']['pure_double_vs_single_high']['estimate']*100:.2f}")

s05 = json.load(open(ROOT / "experiments/archive/05_pretraining_history_and_retention/expt_v1/results/prediction_summary.json"))
s05_row = next(c for c in s05["comparisons"] if c["axis"] == "joint" and c["baseline"] == "stable_base" and c["extended"] == "stable_difficulty")
must_contain("Study 05 probe RMSE cut", f"{s05_row['relative_rmse_reduction']*100:.2f}\\%")

s09 = json.load(open(ROOT / "experiments/archive/09_headroom_bounded_rlvr_utility_law/expt_v1/results/gates.json"))
must_contain("Study 09 headroom repair", f"{s09['gates']['gate1_structural_repair']['relative_rmse_reduction']['estimate']*100:.2f}\\%")

s11 = json.load(open(ROOT / "experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/results/intervention_summary.json"))
must_contain("Study 11 pure_low", f"{s11['statistics']['pure_low']['estimate']*100:.2f}")
must_contain("Study 11 pure_high", f"{s11['statistics']['pure_high']['estimate']*100:.2f}")

# 2. Exp 31 IRT receipts
rc31 = json.load(open(ROOT / "experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/independent_recompute/recompute_results.json"))
must_contain("Exp 31 D1 CE gap", f"{rc31['D1_c3000']['G4a']['mean']:.3f}")
must_contain("Exp 31 D2 CE gap", f"{rc31['D2_c3000']['G4a']['mean']:.3f}")
must_contain("Exp 31 D1 same CE", f"{rc31['D1_c3000']['G4a']['mean_CE_same']:.3f}")
must_contain("Exp 31 D1 cross CE", f"{rc31['D1_c3000']['G4a']['mean_CE_other']:.3f}")
must_contain("Exp 31 D2 same CE", f"{rc31['D2_c3000']['G4a']['mean_CE_same']:.3f}")
must_contain("Exp 31 D2 cross CE", f"{rc31['D2_c3000']['G4a']['mean_CE_other']:.3f}")

# 3. Exp 35 receipts
s35 = json.load(open(ROOT / "experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/summary35.json"))
must_contain("Exp 35 Arm B step 300 pure_low", f"{s35['arms']['B']['pooled_by_step']['300']['pure_low'][0]:.2f}")
must_contain("Exp 35 Arm B step 300 pure_high", f"{s35['arms']['B']['pooled_by_step']['300']['pure_high'][0]:.2f}")
must_contain("Exp 35 Arm B w384 peak align", f"{s35['arms']['B']['peak_info']['384']['align_pp']:.2f}")
must_contain("Exp 35 Arm A step 3000 pure_low", f"{s35['arms']['A']['pooled_by_step']['3000']['pure_low'][0]:.2f}")
must_contain("Exp 35 Arm A step 15000 pure_low", f"{s35['arms']['A']['pooled_by_step']['15000']['pure_low'][0]:.2f}")

# 4. Track B receipts (Exps 13-GPU, 22b, 26, 29, 36)
d13_g = json.load(open(ROOT / "experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/gates.json"))
must_contain("Exp 13-GPU G6 M_K(L)/M_K(S)", f"{d13_g['G6']['ratio_L_over_S']:.3f}")

d22b = json.load(open(ROOT / "experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/analysis.json"))["by_arm"]["vision"]
must_contain("Exp 22b shuffled transfer", f"{d22b['P1_shuffled_p0_transfer']['mean']:.3f}")
must_contain("Exp 22b r2_diff", f"{d22b['P2_P3_real_p0']['r2_diff']:.3f}")
must_contain("Exp 22b margin rho", f"{d22b['P2_P3_real_p0']['rho']:.3f}")

d26 = json.load(open(ROOT / "experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/analysis.json"))
must_contain("Exp 26 G1 e_B", f"{d26['gates']['G1']['value']:.3f}")
must_contain("Exp 26 G2 delta_B hmm", f"{d26['gates']['G2']['value']:.3f}")
must_contain("Exp 26 G3 RMSE cut", f"{d26['gates']['G3']['value']*100:.1f}\\%")
must_contain("Exp 26 G4 delta_B masked", f"{d26['gates']['G4']['value']:.3f}")
must_contain("Exp 26 G5 val-tuned LR shift", f"+{d26['gates']['G5']['value']:.3f}")

d24 = json.load(open(ROOT / "experiments/24_similarity_alignment_complexity/expt_v1/results/gates.json"))
must_contain("Exp 24 G3 RMSE worsening", f"{d24['detail']['G3']['reduction']*100:.1f}\\%")

d29 = json.load(open(ROOT / "experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/analysis.json"))
must_contain("Exp 29 G5 cosine RMSE cut", f"{d29['gates']['G5']['value']*100:.1f}\\%")
must_contain("Exp 29 G3 diff B=128", f"+{d29['gates']['G3']['value']:.3f}")
must_contain("Exp 29 G4 diff B=16", f"{d29['gates']['G4']['value']:.3f}")

s36 = json.load(open(ROOT / "experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/summary36.json"))["collapse"]
must_contain("Exp 36 held-out log-R2", f"{s36['out_of_sample_B16_B64_interior']['log_r2']:.3f}")
must_contain("Exp 36 held-out log-RMSE", f"{s36['out_of_sample_B16_B64_interior']['log_rmse']:.3f}")
must_contain("Exp 36 in-sample log-R2", f"{s36['in_sample_B128_interior']['log_r2']:.3f}")
must_contain("Exp 36 all4 log-RMSE", f"{s36['out_of_sample_B16_B64_all4cells']['log_rmse']:.3f}")
must_contain("Exp 36 all4 log-R2", f"{s36['out_of_sample_B16_B64_all4cells']['log_r2']:.3f}")
must_contain("Exp 36 M|8 boundary log-R2", f"{s36['out_of_sample_B16_B64_M8_boundary']['log_r2']:.3f}")

s37 = json.load(open(ROOT / "experiments/37_two_batch_anchor_identifiability_start_25Dec2026/summary37.json"))["exp26_splits"]["two_batch_B16_B128_to_B64"]
must_contain("Exp 37 2-batch anchor all-4 R2", f"{s37['all4_log_r2']:.3f}")
must_contain("Exp 37 2-batch anchor all-4 RMSE", f"{s37['all4_log_rmse']:.3f}")
must_contain("Exp 37 2-batch anchor M|8 R2", f"+{s37['m8_log_r2']:.3f}")

def must_match_regex(label: str, pattern: str):
    global checked
    checked += 1
    if not re.search(pattern, TEX, re.DOTALL):
        fails.append(f"MISSING_CONTEXT {label}: pattern {pattern!r} not found in 00_main.tex")


s38 = json.load(open(ROOT / "experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/summary38.json"))
must_contain("Exp 38 test-val offset", f"+{s38['base_nll']['test_minus_val_offset']:.3f}")
must_contain("Exp 38 expl test e_B", f"{s38['exploratory_test_nll_150']['point']['e_B_alpha1']:.3f}")
must_contain("Exp 38 expl test text B32", f"{s38['exploratory_test_nll_150']['point']['e_alpha_text_B32']:.3f}")
must_contain("Mandatory Impact Statement", "\\section*{Impact Statement}")
must_contain("Mandatory AI Disclosure Statement", "\\section*{AI Disclosure Statement}")

# Exp 39 contextual regex checks (Qwen2.5-3B + Granite-3B-Code)
s39 = json.load(open(ROOT / "experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/summary39.json"))["models"]
q3 = s39["qwen3b"]["primary"]["point"]
g3 = s39["granite3b"]["primary"]["point"]
must_match_regex("Exp 39 G1 CI both 3B families", rf"{q3['e_B_tobit']:.3f}\\,\[0\.627, 0\.644\].*?{g3['e_B_tobit']:.3f}\\,\[0\.608, 0\.631\]")
must_match_regex("Exp 39 G2 masked B=128 both 3B families", rf"G2.*?{q3['e_alpha_masked_B128_tobit']:.3f}\\,\[0\.052, 0\.107\].*?{g3['e_alpha_masked_B128_tobit']:.3f}\\,\[0\.090, 0\.182\]")
must_match_regex("Exp 39 G4 extrap B=128 both 3B families", rf"G4.*?\+{q3['extrap_B128_masked_cut_vs_blind']*100:.1f}\\%\\,\[\+77\.6\\%, \+92\.3\\%\].*?\+{g3['extrap_B128_masked_cut_vs_blind']*100:.1f}\\%\\,\[\+75\.5\\%, \+86\.0\\%\]")
must_match_regex("Exp 39 pure-token and WikiText extrap", rf"\+{q3['extrap_B128_masked_cut_vs_token']*100:.1f}\\%.*?\+{g3['extrap_B128_masked_cut_vs_token']*100:.1f}\\%.*?\+{q3['extrap_B128_text_cut_vs_blind']*100:.1f}\\%.*?\+{g3['extrap_B128_text_cut_vs_blind']*100:.1f}\\%")
must_match_regex("Exp 39 G3 NE both 3B families", rf"G3.*?\+{q3['delta_B_masked_tobit']:.3f}.*?\+{g3['delta_B_masked_tobit']:.3f}")
must_match_regex("Exp 39 G5 NE verdict both 3B families", rf"G5.*?\+{q3['diff_text_minus_masked_tobit']:.3f}.*?\+{g3['diff_text_minus_masked_tobit']:.3f}.*?\\textsc\{{not\\_established\}}")
must_match_regex("Exp 39 B=32 interp exact rounding", rf"\+{q3['interp_B32_masked_cut_vs_blind']*100:.1f}\\%.*?\+{g3['interp_B32_masked_cut_vs_blind']*100:.1f}\\%")

# 5. Track D receipts (Exp 28)
d28 = json.load(open(ROOT / "experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/expt_v1/results/recompute28.json"))
must_contain("Exp 28 A1 GSM8K E-H", f"{d28['gates_recomputed']['A1_easy_not_subsumed']['frozen_estimate_pts']:.2f}")
must_contain("Exp 28 A2 MATH H-E", f"+{d28['gates_recomputed']['A2_hard_end_needs_hard_data']['frozen_estimate_pts']:.2f}")
must_contain("Exp 28 H-web GSM8K", f"+{d28['descriptive']['H_minus_N_gsm8k']['estimate_pts']:.2f}")
must_contain("Exp 28 A3b H-Hrep", f"+{d28['gates_recomputed']['A3b_repeated_hard_slice_forgets']['frozen_estimate_pts']:.2f}")

# 6. Check PDF anonymity & strict 8-page main body
if PDF.exists():
    txt = subprocess.check_output(["pdftotext", str(PDF), "-"], text=True)
    pages = txt.split("\x0c")
    ref_page = next((i for i, pg in enumerate(pages, start=1) if "References\n" in pg), None)
    # Check anonymity across all non-References pages (main body AND Appendix A)
    non_ref_txt = txt.split("References\n")[0] if "References\n" in txt else txt
    if "\nA. " in txt:
        non_ref_txt += "\n" + txt.split("\nA. ", 1)[1]
    for bad in ["Brando", "Miranda", "Stanford", "STAIR", "brando90", "skampere", "Sherlock", "mercury", "FarmShare"]:
        checked += 1
        if re.search(rf"\b{re.escape(bad)}\b", non_ref_txt, re.IGNORECASE):
            fails.append(f"ANONYMITY_LEAK outside References: {bad!r}")
    checked += 1
    if ref_page is None:
        fails.append("Could not locate References page in PDF")
    elif ref_page > 9:
        fails.append(f"MAIN_BODY_TOO_LONG: References start on page {ref_page} (must be <= 9)")
    print(f"PDF pages={len(pages)-1}, References start on page={ref_page}, anonymity_checks=OK")
else:
    fails.append(f"PDF not found: {PDF}")

if fails:
    print("\n".join(fails))
    print(f"VERIFY_NUMBERS FAIL ({checked} checks, {len(fails)} failures)")
    sys.exit(1)

print(f"VERIFY_NUMBERS PASS ({checked}/{checked} checks OK, ZERO_ANONYMITY_HITS)")
