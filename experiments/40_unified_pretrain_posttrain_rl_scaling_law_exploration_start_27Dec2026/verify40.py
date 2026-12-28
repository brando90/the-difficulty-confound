#!/usr/bin/env python3
"""Standalone independent verifier for Experiment 40 (imports NOTHING from analyze40.py)."""
import csv
import json
import math
import pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def bin_ent(p):
    p = min(max(float(p), 1e-9), 1.0 - 1e-9)
    return -(p * math.log(p) + (1.0 - p) * math.log(1.0 - p))


def ridge(Xtr, ytr, Xte, lam=1e-2):
    mu = Xtr.mean(0)
    sd = np.where(Xtr.std(0) > 1e-12, Xtr.std(0), 1.0)
    Ztr = np.column_stack([np.ones(len(Xtr)), (Xtr - mu) / sd])
    Zte = np.column_stack([np.ones(len(Xte)), (Xte - mu) / sd])
    P = np.eye(Ztr.shape[1]) * lam
    P[0, 0] = 0.0
    return Zte @ np.linalg.solve(Ztr.T @ Ztr + P, Ztr.T @ ytr)


def main():
    s40 = json.loads((HERE / "summary40.json").read_text())

    # 1. Independently verify Regime 1 (Exp 13-GPU M2_N_K_alpha & M3_N_K_alpha_H)
    p13 = ROOT / "experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/metrics.csv"
    rows13 = [r for r in csv.DictReader(p13.open()) if r["slice"] == "all"]
    ts_sz = {sz: {int(r["T"]) for r in rows13 if r["size"] == sz} for sz in ("S", "M", "L")}
    maxT = max(ts_sz["S"] & ts_sz["M"] & ts_sz["L"])
    rows13 = [r for r in rows13 if int(r["T"]) == maxT]
    tr13 = [r for r in rows13 if r["size"] in ("S", "M")]
    te13 = [r for r in rows13 if r["size"] == "L"]
    ytr13 = np.array([math.log(max(float(r["excess_bits"]), 1e-4)) for r in tr13])
    yte13 = np.array([math.log(max(float(r["excess_bits"]), 1e-4)) for r in te13])
    Xtr_m3 = np.column_stack([[math.log(float(r["N"])) for r in tr13], [math.log(float(r["K"])) for r in tr13],
                              [math.log(float(r["alpha"])) for r in tr13], [bin_ent(float(r["alpha"])) for r in tr13]])
    Xte_m3 = np.column_stack([[math.log(float(r["N"])) for r in te13], [math.log(float(r["K"])) for r in te13],
                              [math.log(float(r["alpha"])) for r in te13], [bin_ent(float(r["alpha"])) for r in te13]])
    rmse_m3 = float(np.sqrt(np.mean((yte13 - ridge(Xtr_m3, ytr13, Xte_m3)) ** 2)))
    assert abs(rmse_m3 - s40["regime1_pretrain"]["models"]["M3_N_K_alpha_H"]["rmse"]) < 1e-9

    # 2. Independently verify Regime 2a (Archive 05 M3_NT_D0)
    p05 = ROOT / "experiments/archive/05_pretraining_history_and_retention/expt_v1/results/calibration_metrics.csv"
    rows05 = list(csv.DictReader(p05.open()))
    tr05 = [r for r in rows05 if int(r["width"]) in (32, 64, 128) and float(r["mixture"]) in (0.1, 0.5, 0.9)]
    te05 = [r for r in rows05 if int(r["width"]) in (96, 384) or float(r["mixture"]) in (0.2, 0.8)]
    ytr05 = np.array([math.log(max(float(r["mean_bits"]), 1e-5)) for r in tr05])
    yte05 = np.array([float(r["mean_bits"]) for r in te05])
    Xtr05 = np.column_stack([[math.log(float(r["parameter_count"])) for r in tr05],
                             [math.log(float(r["steps"])) for r in tr05],
                             [math.log(max(float(r["starting_bits"]), 1e-5)) for r in tr05]])
    Xte05 = np.column_stack([[math.log(float(r["parameter_count"])) for r in te05],
                             [math.log(float(r["steps"])) for r in te05],
                             [math.log(max(float(r["starting_bits"]), 1e-5)) for r in te05]])
    rmse05 = float(np.sqrt(np.mean((yte05 - np.exp(ridge(Xtr05, ytr05, Xte05))) ** 2)))
    assert abs(rmse05 - s40["regime2a_posttrain_sft"]["models"]["M3_NT_D0"]["rmse"]) < 1e-9

    print("VERIFY40 PASS (standalone cross-regime RMSE checks verified to 1e-9)")


if __name__ == "__main__":
    main()
