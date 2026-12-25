#!/usr/bin/env python3
"""Analyze Experiment 35 raw cell CSVs, evaluate pre-registered gates G1-G4,
write summary35.json + results_by_arm_width_step.csv + publication figure."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
RAW_DIR = HERE / "raw"
WIDTHS = [32, 64, 96, 128, 384]
ARM_CFG = {
    "A": {
        "seeds": [6101, 6202, 6303, 6404, 6505, 6606, 6707, 6808],
        "steps": [50, 100, 200, 300, 500, 750, 1000, 1500, 2000, 3000, 5000, 10000, 15000],
        "ref_step": 3000,
        "ref_frozen_pp": [22.35, 17.74],
    },
    "B": {
        "seeds": [11101, 11202, 11303, 11404, 11505, 11606, 11707, 11808],
        "steps": [50, 100, 150, 200, 300, 450, 600, 900, 1200, 1500, 2000, 3000],
        "ref_step": 300,
        "ref_frozen_pp": [15.67, 15.70],
    },
}
B_DRAWS = 20000
RNG_SEED = 20261225


def spearman_rank(x, y):
    def ranks(a):
        order = np.argsort(a)
        r = np.empty(len(a), dtype=float)
        i = 0
        while i < len(a):
            j = i
            while j + 1 < len(a) and a[order[j + 1]] == a[order[i]]:
                j += 1
            avg = 0.5 * (i + j) + 1.0
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    rx, ry = ranks(np.asarray(x, float)), ranks(np.asarray(y, float))
    rx -= rx.mean()
    ry -= ry.mean()
    denom = math.sqrt(float((rx * rx).sum() * (ry * ry).sum()))
    return float((rx * ry).sum() / denom) if denom > 0 else 0.0


def load_raw(arm: str):
    data = {}
    for seed in ARM_CFG[arm]["seeds"]:
        fp = RAW_DIR / f"arm{arm}_seed{seed}.csv"
        with fp.open() as f:
            for r in csv.DictReader(f):
                key = (int(r["seed"]), int(r["width"]), round(float(r["mixture"]), 1), int(r["step"]), int(r["cell_id"]))
                data[key] = (int(r["correct"]), int(r["n"]), float(r["mean_bits"]))
    return data


def cell_metrics(data, seed, width, q, step):
    c1 = data[(seed, width, q, step, 1)]
    c2 = data[(seed, width, q, step, 2)]
    c3 = data[(seed, width, q, step, 3)]
    iso_acc = 100.0 * (c1[0] + c2[0]) / (c1[1] + c2[1])
    two_acc = 100.0 * c3[0] / c3[1]
    iso_bits = 0.5 * (c1[2] + c2[2])
    two_bits = c3[2]
    return iso_acc, two_acc, iso_bits, two_bits


def boot_ci(vals, idx):
    arr = np.asarray(vals, float)
    bs = arr[idx].mean(axis=1)
    return float(arr.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))


def main():
    rng = np.random.default_rng(RNG_SEED)
    idx = rng.integers(0, 8, size=(B_DRAWS, 8))

    out_rows = []
    summary = {"bootstrap_draws": B_DRAWS, "rng_seed": RNG_SEED, "arms": {}, "gates": {}}

    for arm in ("A", "B"):
        cfg = ARM_CFG[arm]
        data = load_raw(arm)
        seeds = cfg["seeds"]
        steps = cfg["steps"]

        per_width = {}
        pooled_by_step = {}

        # Precompute seed x width x step arrays
        pl = np.zeros((len(seeds), len(WIDTHS), len(steps)))
        ph = np.zeros((len(seeds), len(WIDTHS), len(steps)))
        bl = np.zeros((len(seeds), len(WIDTHS), len(steps)))
        bh = np.zeros((len(seeds), len(WIDTHS), len(steps)))
        acc_lo_iso = np.zeros_like(pl)
        acc_lo_two = np.zeros_like(pl)
        acc_hi_iso = np.zeros_like(pl)
        acc_hi_two = np.zeros_like(pl)

        for si, s in enumerate(seeds):
            for wi, w in enumerate(WIDTHS):
                for ti, t in enumerate(steps):
                    li, lt, bli, blt = cell_metrics(data, s, w, 0.1, t)
                    hi, ht, bhi, bht = cell_metrics(data, s, w, 0.9, t)
                    pl[si, wi, ti] = li - lt
                    ph[si, wi, ti] = ht - hi
                    bl[si, wi, ti] = blt - bli
                    bh[si, wi, ti] = bhi - bht
                    acc_lo_iso[si, wi, ti] = li
                    acc_lo_two[si, wi, ti] = lt
                    acc_hi_iso[si, wi, ti] = hi
                    acc_hi_two[si, wi, ti] = ht

        peak_steps = []
        passing_windows = {}
        peak_info = {}
        for wi, w in enumerate(WIDTHS):
            w_pass_steps = []
            aligns = []
            for ti, t in enumerate(steps):
                pl_m, pl_lo, pl_hi = boot_ci(pl[:, wi, ti], idx)
                ph_m, ph_lo, ph_hi = boot_ci(ph[:, wi, ti], idx)
                bl_m, bl_lo, bl_hi = boot_ci(bl[:, wi, ti], idx)
                bh_m, bh_lo, bh_hi = boot_ci(bh[:, wi, ti], idx)
                gpass = bool(pl_m >= 10.0 and ph_m >= 10.0 and pl_lo > 0.0 and ph_lo > 0.0)
                if gpass:
                    w_pass_steps.append(t)
                al = 0.5 * (pl_m + ph_m)
                aligns.append(al)
                out_rows.append(
                    dict(
                        arm=arm, width=w, step=t,
                        pure_low=pl_m, pure_low_lo=pl_lo, pure_low_hi=pl_hi,
                        pure_high=ph_m, pure_high_lo=ph_lo, pure_high_hi=ph_hi,
                        gate_pass=gpass,
                        bits_low=bl_m, bits_low_lo=bl_lo, bits_low_hi=bl_hi,
                        bits_high=bh_m, bits_high_lo=bh_lo, bits_high_hi=bh_hi,
                        acc_lo_iso=float(acc_lo_iso[:, wi, ti].mean()),
                        acc_lo_two=float(acc_lo_two[:, wi, ti].mean()),
                        acc_hi_two=float(acc_hi_two[:, wi, ti].mean()),
                        acc_hi_iso=float(acc_hi_iso[:, wi, ti].mean()),
                        align=al,
                    )
                )
            best_ti = int(np.argmax(aligns))
            peak_steps.append(steps[best_ti])
            passing_windows[str(w)] = w_pass_steps
            pl_m, pl_lo, pl_hi = boot_ci(pl[:, wi, best_ti], idx)
            ph_m, ph_lo, ph_hi = boot_ci(ph[:, wi, best_ti], idx)
            peak_info[str(w)] = {
                "peak_step": steps[best_ti],
                "align_pp": float(aligns[best_ti]),
                "pure_low": [pl_m, pl_lo, pl_hi],
                "pure_high": [ph_m, ph_lo, ph_hi],
                "ever_passes_10pp": len(w_pass_steps) > 0,
                "passing_steps": w_pass_steps,
            }

        for ti, t in enumerate(steps):
            pl_s = pl[:, :, ti].mean(axis=1)
            ph_s = ph[:, :, ti].mean(axis=1)
            bl_s = bl[:, :, ti].mean(axis=1)
            bh_s = bh[:, :, ti].mean(axis=1)
            pl_m, pl_lo, pl_hi = boot_ci(pl_s, idx)
            ph_m, ph_lo, ph_hi = boot_ci(ph_s, idx)
            bl_m, bl_lo, bl_hi = boot_ci(bl_s, idx)
            bh_m, bh_lo, bh_hi = boot_ci(bh_s, idx)
            pos_all = bool(all(pl[:, wi, ti].mean() > 0 and ph[:, wi, ti].mean() > 0 for wi in range(len(WIDTHS))))
            pooled_pass = bool(pl_m >= 10.0 and ph_m >= 10.0 and pl_lo > 0.0 and ph_lo > 0.0 and pos_all)
            pooled_by_step[str(t)] = {
                "pure_low": [pl_m, pl_lo, pl_hi],
                "pure_high": [ph_m, ph_lo, ph_hi],
                "bits_low": [bl_m, bl_lo, bl_hi],
                "bits_high": [bh_m, bh_lo, bh_hi],
                "positive_all_widths": pos_all,
                "pooled_gate_pass": pooled_pass,
                "align_pp": 0.5 * (pl_m + ph_m),
            }

        rho_peak = spearman_rank(WIDTHS, peak_steps)
        summary["arms"][arm] = {
            "peak_steps_by_width": dict(zip([str(w) for w in WIDTHS], peak_steps)),
            "spearman_width_vs_peak_step": rho_peak,
            "peak_info": peak_info,
            "pooled_by_step": pooled_by_step,
            "ref_check": {
                "ref_step": cfg["ref_step"],
                "frozen_pp": cfg["ref_frozen_pp"],
                "exp35_pp": [
                    pooled_by_step[str(cfg["ref_step"])]["pure_low"][0],
                    pooled_by_step[str(cfg["ref_step"])]["pure_high"][0],
                ],
            },
        }
        if arm == "A":
            ti3k = steps.index(3000)
            ti15k = steps.index(15000)
            al3k = 0.5 * (pl[:, :, ti3k].mean(axis=1) + ph[:, :, ti3k].mean(axis=1))
            al15k = 0.5 * (pl[:, :, ti15k].mean(axis=1) + ph[:, :, ti15k].mean(axis=1))
            diff_m, diff_lo, diff_hi = boot_ci(al3k - al15k, idx)
            summary["arms"]["A"]["align_3000_minus_15000"] = [diff_m, diff_lo, diff_hi]

    # Evaluate G1-G4 per frozen PROTOCOL.md (explicit non-increasing + Spearman <= -0.80)
    def is_nonincreasing(seq):
        return all(seq[i] >= seq[i + 1] for i in range(len(seq) - 1))

    armB = summary["arms"]["B"]
    b_peaks = [armB["peak_steps_by_width"][str(w)] for w in WIDTHS]
    g1_pass = (
        armB["pooled_by_step"]["300"]["pooled_gate_pass"]
        and (not armB["pooled_by_step"]["1500"]["pooled_gate_pass"])
        and is_nonincreasing(b_peaks)
        and armB["spearman_width_vs_peak_step"] <= -0.80
    )
    g2_pass = bool(armB["peak_info"]["384"]["ever_passes_10pp"])

    armA = summary["arms"]["A"]
    a_peaks = [armA["peak_steps_by_width"][str(w)] for w in WIDTHS]
    g3_pass = (
        all(armA["peak_info"][str(w)]["ever_passes_10pp"] for w in [32, 64, 96, 128])
        and is_nonincreasing(a_peaks)
        and armA["spearman_width_vs_peak_step"] <= -0.80
        and armA["align_3000_minus_15000"][1] > 0.0
    )

    g4_A_acc = armA["pooled_by_step"]["15000"]["pure_low"][1] > 0 and armA["pooled_by_step"]["15000"]["pure_high"][1] > 0
    g4_A_bits = armA["pooled_by_step"]["15000"]["bits_low"][1] > 0 and armA["pooled_by_step"]["15000"]["bits_high"][1] > 0
    g4_B_acc = armB["pooled_by_step"]["3000"]["pure_low"][1] > 0 and armB["pooled_by_step"]["3000"]["pure_high"][1] > 0
    g4_B_bits = armB["pooled_by_step"]["3000"]["bits_low"][1] > 0 and armB["pooled_by_step"]["3000"]["bits_high"][1] > 0

    summary["gates"] = {
        "G1_transformer_finite_window_unifies_10_11": "SUPPORTED" if g1_pass else "NOT_ESTABLISHED",
        "G2_transformer_w384_passes_10pp": "SUPPORTED" if g2_pass else "NOT_ESTABLISHED",
        "G3_mlp_carry_matched_finite_window": "SUPPORTED" if g3_pass else "NOT_ESTABLISHED",
        "G4_ArmA_final_15000_acc_positive": "SUPPORTED" if g4_A_acc else "NOT_ESTABLISHED",
        "G4_ArmA_final_15000_bits_positive": "SUPPORTED" if g4_A_bits else "NOT_ESTABLISHED",
        "G4_ArmB_final_3000_acc_positive": "SUPPORTED" if g4_B_acc else "NOT_ESTABLISHED",
        "G4_ArmB_final_3000_bits_positive": "SUPPORTED" if g4_B_bits else "NOT_ESTABLISHED",
    }

    with (HERE / "results_by_arm_width_step.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)
    (HERE / "summary35.json").write_text(json.dumps(summary, indent=2) + "\n")
    repro = {
        "note": "Reference parity compares Exp 35 (CUDA torch 2.5.1+cu124, distinct per-width minibatch seed offset seed+30000+round(q*1000)+width) against frozen Studies 06 and 11.",
        "arm_A_study06_step3000": summary["arms"]["A"]["ref_check"],
        "arm_B_study11_step300": summary["arms"]["B"]["ref_check"],
        "arm_B_study10_step1500_pooled": summary["arms"]["B"]["pooled_by_step"]["1500"],
    }
    (HERE / "repro_check35.json").write_text(json.dumps(repro, indent=2) + "\n")

    # Publication-grade 2-panel figure with ax.grid(True)
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.4), sharey=True)
    colors = {32: "#1b9e77", 64: "#d95f02", 96: "#7570b3", 128: "#e7298a", 384: "#1f78b4"}
    titles = {
        "A": "Arm A: Carry-Matched MLPs (Study 06)\nMean Pure Lead (pure_low + pure_high)/2",
        "B": "Arm B: Causal Transformers (Studies 10–11)\nMean Pure Lead (pure_low + pure_high)/2",
    }
    for ax, arm in zip(axes, ("A", "B")):
        for w in WIDTHS:
            sub = [r for r in out_rows if r["arm"] == arm and r["width"] == w]
            xs = [r["step"] for r in sub]
            ys = [r["align"] for r in sub]
            ax.plot(xs, ys, marker="o", ms=3.5, lw=1.8, color=colors[w], label=f"width {w}")
        ax.axhline(10.0, color="black", ls="--", lw=1.0, alpha=0.75, label="10 pp ref (gate: both leads >= 10)" if arm == "A" else None)
        if arm == "A":
            ax.axvline(3000, color="gray", ls=":", lw=1.0, alpha=0.8)
            ax.text(3200, 52, "Study 06\n(3,000)", fontsize=8, color="gray")
        else:
            ax.axvline(300, color="gray", ls=":", lw=1.0, alpha=0.8)
            ax.text(320, 52, "Study 11\n(300)", fontsize=8, color="gray")
            ax.axvline(1500, color="firebrick", ls=":", lw=1.0, alpha=0.8)
            ax.text(1580, 42, "Study 10\n(1,500)", fontsize=8, color="firebrick")
        ax.set_ylim(-2, 66)
        ax.set_xscale("log")
        ax.set_xlabel("Training updates (log scale; held-out test split, n=2,880)")
        ax.set_title(titles[arm], fontsize=10)
        ax.grid(True, which="major", alpha=0.45)
        ax.grid(True, which="minor", alpha=0.18)
    axes[0].set_ylabel("Mean pure compositional lead (pp; favored − unfavored)")
    axes[0].legend(loc="upper left", fontsize=8, frameon=True)
    fig.tight_layout()
    fig.savefig(HERE / "exp35_width_budget_trajectories.png", dpi=200)
    fig.savefig(HERE / "exp35_width_budget_trajectories.pdf")
    plt.close(fig)

    print(json.dumps(summary["gates"], indent=2))
    for arm in ("A", "B"):
        print(f"Arm {arm} peak steps:", summary["arms"][arm]["peak_steps_by_width"],
              "rho:", round(summary["arms"][arm]["spearman_width_vs_peak_step"], 3))
        print(f"Arm {arm} ref_check:", summary["arms"][arm]["ref_check"])


if __name__ == "__main__":
    main()
