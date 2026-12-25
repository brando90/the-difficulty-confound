#!/usr/bin/env python3
"""Independent verifier for Experiment 35 (no shared code with analyze35.py).
Recomputes all per-width means, pooled means, peak steps, monotonicity,
and 8-seed block bootstrap intervals (20,000 draws, rng 20261225) + G1-G4 verdicts."""
import csv
import json
import math
import pathlib
import sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
RAW = HERE / "raw"
WIDTHS = [32, 64, 96, 128, 384]
SEEDS = {
    "A": [6101, 6202, 6303, 6404, 6505, 6606, 6707, 6808],
    "B": [11101, 11202, 11303, 11404, 11505, 11606, 11707, 11808],
}
STEPS = {
    "A": [50, 100, 200, 300, 500, 750, 1000, 1500, 2000, 3000, 5000, 10000, 15000],
    "B": [50, 100, 150, 200, 300, 450, 600, 900, 1200, 1500, 2000, 3000],
}

summary = json.load(open(HERE / "summary35.json"))
csv_rows = {(r["arm"], int(r["width"]), int(r["step"])): r for r in csv.DictReader(open(HERE / "results_by_arm_width_step.csv"))}

rng = np.random.default_rng(20261225)
boot_idx = rng.integers(0, 8, size=(20000, 8))


def boot(vals):
    a = np.asarray(vals, float)
    bs = a[boot_idx].mean(axis=1)
    return float(a.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))


fails = []
checked_cells = 0
recomputed_gates = {}

for arm in ("A", "B"):
    raw = {}
    for s in SEEDS[arm]:
        with open(RAW / f"arm{arm}_seed{s}.csv") as f:
            for r in csv.DictReader(f):
                k = (int(r["seed"]), int(r["width"]), round(float(r["mixture"]), 1), int(r["step"]), int(r["cell_id"]))
                raw[k] = (int(r["correct"]), int(r["n"]), float(r["mean_bits"]))

    pl_mat = np.zeros((8, 5, len(STEPS[arm])))
    ph_mat = np.zeros((8, 5, len(STEPS[arm])))
    bl_mat = np.zeros((8, 5, len(STEPS[arm])))
    bh_mat = np.zeros((8, 5, len(STEPS[arm])))

    peak_steps = []
    ever_passes = {}
    for wi, w in enumerate(WIDTHS):
        best_step, best_al = None, -1e9
        w_passes = False
        for ti, t in enumerate(STEPS[arm]):
            for si, s in enumerate(SEEDS[arm]):
                c1_l, c2_l, c3_l = raw[(s, w, 0.1, t, 1)], raw[(s, w, 0.1, t, 2)], raw[(s, w, 0.1, t, 3)]
                c1_h, c2_h, c3_h = raw[(s, w, 0.9, t, 1)], raw[(s, w, 0.9, t, 2)], raw[(s, w, 0.9, t, 3)]
                li = 100.0 * (c1_l[0] + c2_l[0]) / (c1_l[1] + c2_l[1])
                lt = 100.0 * c3_l[0] / c3_l[1]
                hi = 100.0 * (c1_h[0] + c2_h[0]) / (c1_h[1] + c2_h[1])
                ht = 100.0 * c3_h[0] / c3_h[1]
                pl_mat[si, wi, ti] = li - lt
                ph_mat[si, wi, ti] = ht - hi
                bl_mat[si, wi, ti] = c3_l[2] - 0.5 * (c1_l[2] + c2_l[2])
                bh_mat[si, wi, ti] = 0.5 * (c1_h[2] + c2_h[2]) - c3_h[2]
            pl_m, pl_lo, pl_hi = boot(pl_mat[:, wi, ti])
            ph_m, ph_lo, ph_hi = boot(ph_mat[:, wi, ti])
            bl_m, _, _ = boot(bl_mat[:, wi, ti])
            bh_m, _, _ = boot(bh_mat[:, wi, ti])
            al = 0.5 * (pl_m + ph_m)
            if pl_m >= 10.0 and ph_m >= 10.0 and pl_lo > 0.0 and ph_lo > 0.0:
                w_passes = True
            if al > best_al:
                best_al, best_step = al, t
            row = csv_rows[(arm, w, t)]
            for col, val in [
                ("pure_low", pl_m), ("pure_low_lo", pl_lo), ("pure_low_hi", pl_hi),
                ("pure_high", ph_m), ("pure_high_lo", ph_lo), ("pure_high_hi", ph_hi),
                ("bits_low", bl_m), ("bits_high", bh_m), ("align", al),
            ]:
                if abs(float(row[col]) - val) > 1e-9:
                    fails.append(f"{arm} w={w} t={t} {col}: csv={row[col]} vs recomputed={val}")
            checked_cells += 1
        peak_steps.append(best_step)
        ever_passes[w] = w_passes
        if summary["arms"][arm]["peak_steps_by_width"][str(w)] != best_step:
            fails.append(f"{arm} w={w} peak_step mismatch")

    pooled_pass = {}
    pooled_final_lo = {}
    for ti, t in enumerate(STEPS[arm]):
        pl_m, pl_lo, pl_hi = boot(pl_mat[:, :, ti].mean(axis=1))
        ph_m, ph_lo, ph_hi = boot(ph_mat[:, :, ti].mean(axis=1))
        bl_m, bl_lo, bl_hi = boot(bl_mat[:, :, ti].mean(axis=1))
        bh_m, bh_lo, bh_hi = boot(bh_mat[:, :, ti].mean(axis=1))
        pos_all = all(pl_mat[:, wi, ti].mean() > 0 and ph_mat[:, wi, ti].mean() > 0 for wi in range(5))
        pp = bool(pl_m >= 10.0 and ph_m >= 10.0 and pl_lo > 0.0 and ph_lo > 0.0 and pos_all)
        pooled_pass[t] = pp
        ref = summary["arms"][arm]["pooled_by_step"][str(t)]
        for k, vals in [("pure_low", (pl_m, pl_lo, pl_hi)), ("pure_high", (ph_m, ph_lo, ph_hi)),
                        ("bits_low", (bl_m, bl_lo, bl_hi)), ("bits_high", (bh_m, bh_lo, bh_hi))]:
            for j in range(3):
                if abs(ref[k][j] - vals[j]) > 1e-9:
                    fails.append(f"{arm} pooled t={t} {k}[{j}]: {ref[k][j]} vs {vals[j]}")
        if ref["pooled_gate_pass"] != pp:
            fails.append(f"{arm} pooled_gate_pass t={t} mismatch")
        if t == STEPS[arm][-1]:
            pooled_final_lo = {"acc": (pl_lo > 0 and ph_lo > 0), "bits": (bl_lo > 0 and bh_lo > 0)}

    # Independent Spearman rank correlation (average ranks for ties)
    def _rankdata(vals):
        order = sorted(range(len(vals)), key=lambda i: vals[i])
        ranks = [0.0] * len(vals)
        i = 0
        while i < len(vals):
            j = i
            while j + 1 < len(vals) and vals[order[j + 1]] == vals[order[i]]:
                j += 1
            r = 0.5 * (i + j) + 1.0
            for k in range(i, j + 1):
                ranks[order[k]] = r
            i = j + 1
        return np.array(ranks, dtype=np.float64)

    rx = _rankdata(WIDTHS)
    ry = _rankdata(peak_steps)
    rho = float(np.corrcoef(rx, ry)[0, 1])
    if abs(summary["arms"][arm]["spearman_width_vs_peak_step"] - rho) > 1e-9:
        fails.append(f"{arm} spearman_width_vs_peak_step mismatch: {summary['arms'][arm]['spearman_width_vs_peak_step']} vs {rho}")
    monotone = all(peak_steps[i] >= peak_steps[i + 1] for i in range(4)) and (rho <= -0.80)
    if arm == "A":
        ti3k, ti15k = STEPS["A"].index(3000), STEPS["A"].index(15000)
        al3k = 0.5 * (pl_mat[:, :, ti3k].mean(axis=1) + ph_mat[:, :, ti3k].mean(axis=1))
        al15k = 0.5 * (pl_mat[:, :, ti15k].mean(axis=1) + ph_mat[:, :, ti15k].mean(axis=1))
        _, diff_lo, _ = boot(al3k - al15k)
        recomputed_gates["G3_mlp_carry_matched_finite_window"] = (
            "SUPPORTED" if (all(ever_passes[w] for w in [32, 64, 96, 128]) and monotone and diff_lo > 0) else "NOT_ESTABLISHED"
        )
        recomputed_gates["G4_ArmA_final_15000_acc_positive"] = "SUPPORTED" if pooled_final_lo["acc"] else "NOT_ESTABLISHED"
        recomputed_gates["G4_ArmA_final_15000_bits_positive"] = "SUPPORTED" if pooled_final_lo["bits"] else "NOT_ESTABLISHED"
    else:
        recomputed_gates["G1_transformer_finite_window_unifies_10_11"] = (
            "SUPPORTED" if (pooled_pass[300] and (not pooled_pass[1500]) and monotone) else "NOT_ESTABLISHED"
        )
        recomputed_gates["G2_transformer_w384_passes_10pp"] = "SUPPORTED" if ever_passes[384] else "NOT_ESTABLISHED"
        recomputed_gates["G4_ArmB_final_3000_acc_positive"] = "SUPPORTED" if pooled_final_lo["acc"] else "NOT_ESTABLISHED"
        recomputed_gates["G4_ArmB_final_3000_bits_positive"] = "SUPPORTED" if pooled_final_lo["bits"] else "NOT_ESTABLISHED"

for gk, gv in recomputed_gates.items():
    if summary["gates"].get(gk) != gv:
        fails.append(f"Gate {gk}: summary={summary['gates'].get(gk)} vs recomputed={gv}")

if fails:
    print("\n".join(fails[:20]))
    print("VERIFY35 FAIL")
    sys.exit(1)

print(f"Verified {checked_cells} per-width cells, all pooled CIs, monotonicity, and all 7 gate verdicts to 1e-9.")
print("VERIFY35 PASS")
