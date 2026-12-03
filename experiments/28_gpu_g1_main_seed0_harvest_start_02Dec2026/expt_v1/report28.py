"""Experiment 28 figure and summary table from results/recompute28.json (every axis has a grid).

    python report28.py --recompute results/recompute28.json --out ..
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

COL = {"E": "#0072B2", "H": "#D55E00", "M": "#009E73", "N": "#7F7F7F", "Hrep": "#CC79A7"}
TOK = {40: 2.62, 160: 10.49, 610: 39.98}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--recompute", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    r = json.loads(Path(a.recompute).read_text())
    tr, base = r["trajectory"], r["trajectory"]["base"]["0"]
    fig, ax = plt.subplots(1, 3, figsize=(16, 4.4))
    for k, c in COL.items():
        xs = [TOK[s] for s in (40, 160, 610)]
        ax[0].plot(xs, [tr[k][str(s)]["gsm8k"] for s in (40, 160, 610)], "o-", color=c, label=k)
        ax[1].plot(xs, [tr[k][str(s)]["math500_L45"] for s in (40, 160, 610)], "o-", color=c, label=k)
    ax[0].axhline(base["gsm8k"], color="k", ls=":", label="base")
    ax[1].axhline(base["math500_L45"], color="k", ls=":", label="base")
    ax[0].set(title="GSM8K accuracy (Math-Verify), seed 0", xlabel="training tokens (M)", ylabel="% correct", xscale="log")
    ax[1].set(title="MATH-500 levels 4-5 (262 items), seed 0", xlabel="training tokens (M)", ylabel="% correct", xscale="log")
    ax[0].legend(fontsize=8)
    names = ["E-H", "H-Hrep", "H-N", "E-N"]
    gr = r["grader_robustness"]
    mv = {"E-H": r["gates_recomputed"]["A1_easy_not_subsumed"], "H-Hrep": r["gates_recomputed"]["A3b_repeated_hard_slice_forgets"],
          "H-N": r["descriptive"]["H_minus_N_gsm8k"], "E-N": r["descriptive"]["E_minus_N_gsm8k"]}
    for j, (lab, src, off, c) in enumerate((("Math-Verify (primary)", mv, -0.22, "#000000"),
                                            ("simple last-boxed grader (this exp)", {n: gr[f"{n}_gsm8k_simple"] for n in names}, 0.0, "#0072B2"),
                                            ("frozen fallback grader", {n: gr[f"{n}_gsm8k_fallback"] for n in names}, 0.22, "#D55E00"))):
        for i, n in enumerate(names):
            v = src[n]
            ax[2].errorbar(i + off, v["estimate_pts"], yerr=[[v["estimate_pts"] - v["ci95"][0]], [v["ci95"][1] - v["estimate_pts"]]],
                           fmt="o", color=c, capsize=3, label=lab if i == 0 else None)
    ax[2].axhline(0, color="k", lw=0.8)
    ax[2].set_xticks(range(len(names)), names)
    ax[2].set(title="GSM8K contrasts at 40M tokens, by grader", ylabel="points (95% item bootstrap)")
    ax[2].legend(fontsize=7)
    for x in ax[:2]:
        x.set_xticks([2.62, 10.49, 39.98], ["2.6", "10.5", "40.0"])
        x.minorticks_off()
    for x in ax:
        x.grid(True)
    fig.suptitle("Exp 28: g1 main-tier seed-0 first look (Qwen2.5-0.5B, lr 5e-6, H100; preview, no gates)", fontsize=10)
    fig.tight_layout()
    out = Path(a.out)
    fig.savefig(out / "exp28_g1_seed0_first_look.png", dpi=150)
    fig.savefig(out / "exp28_g1_seed0_first_look.pdf")
    print("wrote figure")


if __name__ == "__main__":
    main()
