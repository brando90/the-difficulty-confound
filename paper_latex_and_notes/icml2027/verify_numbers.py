#!/usr/bin/env python3
"""Programmatic verification for paper_latex_and_notes/icml2027/00_main.tex & 00_main_icml2027.pdf.
Checks:
  1. Key reported numbers in 00_main.tex match committed JSON/CSV receipts (zero hardcoded values).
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
s05_gain = s05_row["relative_rmse_reduction"]
must_contain("Study 05 probe RMSE cut", f"{s05_gain*100:.2f}\\%")

s09 = json.load(open(ROOT / "experiments/archive/09_headroom_bounded_rlvr_utility_law/expt_v1/results/gates.json"))
must_contain("Study 09 headroom repair", f"{s09['gates']['gate1_structural_repair']['relative_rmse_reduction']['estimate']*100:.2f}\\%")

s11 = json.load(open(ROOT / "experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/results/intervention_summary.json"))
must_contain("Study 11 pure_low", f"{s11['statistics']['pure_low']['estimate']*100:.2f}")
must_contain("Study 11 pure_high", f"{s11['statistics']['pure_high']['estimate']*100:.2f}")

# 2. Exp 35 receipts
s35 = json.load(open(ROOT / "experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/summary35.json"))
must_contain("Exp 35 Arm B step 300 pure_low", f"{s35['arms']['B']['pooled_by_step']['300']['pure_low'][0]:.2f}")
must_contain("Exp 35 Arm B step 300 pure_high", f"{s35['arms']['B']['pooled_by_step']['300']['pure_high'][0]:.2f}")
must_contain("Exp 35 Arm B w384 peak align", f"{s35['arms']['B']['peak_info']['384']['align_pp']:.2f}")
must_contain("Exp 35 Arm A step 3000 pure_low", f"{s35['arms']['A']['pooled_by_step']['3000']['pure_low'][0]:.2f}")
must_contain("Exp 35 Arm A step 15000 pure_low", f"{s35['arms']['A']['pooled_by_step']['15000']['pure_low'][0]:.2f}")

# 3. Check PDF anonymity & strict 8-page main body
if PDF.exists():
    txt = subprocess.check_output(["pdftotext", str(PDF), "-"], text=True)
    pre_refs = txt.split("References\n")[0] if "References\n" in txt else txt
    for bad in ["Brando", "Miranda", "Stanford", "STAIR", "brando90", "skampere", "Sherlock", "mercury2"]:
        checked += 1
        if re.search(rf"\b{re.escape(bad)}\b", pre_refs, re.IGNORECASE):
            fails.append(f"ANONYMITY_LEAK before References: {bad!r}")
    pages = txt.split("\x0c")
    ref_page = next((i for i, pg in enumerate(pages, start=1) if "References\n" in pg), None)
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
