#!/usr/bin/env python3
"""Experiment 40 (EXPLORATORY): Unified Pre-Training, Post-Training SFT, and Verifiable-Reward RL
(RLVR) Predictive Scaling-Law Feature Ablation across Scale (N), Budget (T/G), Batch Size (B),
Complexity (K), Alignment (alpha/q), Mixture Diversity H(w), Probed Starting Difficulty (D_0),
and Headroom (1 - Acc_0).

All fits use strict held-out generalization splits (held-out scale, held-out widths/mixtures,
or held-out batch size) with 20,000-draw seed-block bootstrap 95% CIs.
"""
import csv
import json
import math
import pathlib
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import least_squares

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def bin_entropy(p: float) -> float:
    p = min(max(float(p), 1e-9), 1.0 - 1e-9)
    return float(-(p * math.log(p) + (1.0 - p) * math.log(1.0 - p)))


def ridge_fit_pred(X_tr, y_tr, X_te, lam=1e-2):
    mu = X_tr.mean(axis=0)
    sd = np.where(X_tr.std(axis=0) > 1e-12, X_tr.std(axis=0), 1.0)
    Z_tr = np.column_stack([np.ones(len(X_tr)), (X_tr - mu) / sd])
    Z_te = np.column_stack([np.ones(len(X_te)), (X_te - mu) / sd])
    pen = np.eye(Z_tr.shape[1]) * lam
    pen[0, 0] = 0.0
    w = np.linalg.solve(Z_tr.T @ Z_tr + pen, Z_tr.T @ y_tr)
    return Z_te @ w


def eval_preds(y_te, y_hat, seeds_te, base_hat, rng_seed, draws=20000):
    err = y_te - y_hat
    rmse = float(np.sqrt(np.mean(err ** 2)))
    base_rmse = float(np.sqrt(np.mean((y_te - base_hat) ** 2)))
    cut = float((base_rmse - rmse) / base_rmse)
    r2 = float(1.0 - np.sum(err ** 2) / np.sum((y_te - np.mean(y_te)) ** 2))

    by_seed = defaultdict(list)
    for yt, yh, bh, s in zip(y_te, y_hat, base_hat, seeds_te):
        by_seed[int(s)].append((float(yt), float(yh), float(bh)))
    slist = sorted(by_seed.keys())
    rng = np.random.default_rng(rng_seed)
    idx = rng.integers(0, len(slist), size=(draws, len(slist)))
    cuts = []
    cache = {}
    for row in idx:
        key = tuple(sorted(int(i) for i in row))
        if key not in cache:
            pts = [x for i in key for x in by_seed[slist[i]]]
            yt_b = np.array([z[0] for z in pts])
            yh_b = np.array([z[1] for z in pts])
            bh_b = np.array([z[2] for z in pts])
            r_m = float(np.sqrt(np.mean((yt_b - yh_b) ** 2)))
            r_b = float(np.sqrt(np.mean((yt_b - bh_b) ** 2)))
            cache[key] = (r_b - r_m) / r_b
        cuts.append(cache[key])
    ci = [float(np.percentile(cuts, 2.5)), float(np.percentile(cuts, 97.5))]
    return {"rmse": rmse, "r2": r2, "cut_vs_base": cut, "cut_ci95": ci, "n_test": int(len(y_te))}


def run_regime1_pretrain():
    """Exp 13-GPU (3M, 25M -> held-out 85M): predict final-checkpoint log(excess_bits)."""
    p = ROOT / "experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/metrics.csv"
    rows = [r for r in csv.DictReader(p.open()) if r["slice"] == "all"]
    ts_by_sz = {sz: {int(r["T"]) for r in rows if r["size"] == sz} for sz in ("S", "M", "L")}
    common_T = max(ts_by_sz["S"] & ts_by_sz["M"] & ts_by_sz["L"])
    rows = [r for r in rows if int(r["T"]) == common_T]

    tr = [r for r in rows if r["size"] in ("S", "M")]
    te = [r for r in rows if r["size"] == "L"]
    y_tr = np.array([math.log(max(float(r["excess_bits"]), 1e-4)) for r in tr])
    y_te = np.array([math.log(max(float(r["excess_bits"]), 1e-4)) for r in te])
    seeds_te = [int(r["seed"]) for r in te]

    def feats(sub, mode):
        cols = [[math.log(float(r["N"])) for r in sub]]
        if mode in ("M1_N_K", "M2_N_K_alpha", "M3_N_K_alpha_H"):
            cols.append([math.log(float(r["K"])) for r in sub])
        if mode in ("M2_N_K_alpha", "M3_N_K_alpha_H"):
            cols.append([math.log(float(r["alpha"])) for r in sub])
        if mode == "M3_N_K_alpha_H":
            cols.append([bin_entropy(float(r["alpha"])) for r in sub])
        return np.column_stack(cols)

    base_hat = ridge_fit_pred(feats(tr, "M0_N"), y_tr, feats(te, "M0_N"))
    out = {}
    for j, m in enumerate(["M0_N", "M1_N_K", "M2_N_K_alpha", "M3_N_K_alpha_H"]):
        yh = ridge_fit_pred(feats(tr, m), y_tr, feats(te, m))
        out[m] = eval_preds(y_te, yh, seeds_te, base_hat, rng_seed=40100 + j)
    return {"dataset": "Exp 13-GPU (3M/25M -> held-out 85M, final log excess_bits)", "models": out}


def run_regime2a_posttrain_sft():
    """Archive 05 (heterogeneous pretraining -> SFT): held-out widths {96, 384} & mixtures {0.2, 0.8}."""
    p = ROOT / "experiments/archive/05_pretraining_history_and_retention/expt_v1/results/calibration_metrics.csv"
    rows = list(csv.DictReader(p.open()))
    tr = [r for r in rows if int(r["width"]) in (32, 64, 128) and float(r["mixture"]) in (0.1, 0.5, 0.9)]
    te = [r for r in rows if int(r["width"]) in (96, 384) or float(r["mixture"]) in (0.2, 0.8)]
    y_tr = np.array([math.log(max(float(r["mean_bits"]), 1e-5)) for r in tr])
    y_te = np.array([math.log(max(float(r["mean_bits"]), 1e-5)) for r in te])
    seeds_te = [int(r["seed"]) for r in te]

    def feats(sub, mode):
        cols = [
            [math.log(float(r["parameter_count"])) for r in sub],
            [math.log(float(r["steps"])) for r in sub],
        ]
        if mode in ("M1_NT_H", "M4_NT_D0_H"):
            cols.append([bin_entropy(float(r["pretrain_stratum_fraction"])) for r in sub])
        if mode == "M2_NT_oracle_q":
            cols.append([math.log(max(float(r["pretrain_stratum_fraction"]), 1e-4)) for r in sub])
        if mode in ("M3_NT_D0", "M4_NT_D0_H"):
            cols.append([math.log(max(float(r["starting_bits"]), 1e-5)) for r in sub])
        return np.column_stack(cols)

    base_hat = np.exp(ridge_fit_pred(feats(tr, "M0_NT"), y_tr, feats(te, "M0_NT")))
    y_te_raw = np.array([float(r["mean_bits"]) for r in te])
    out = {}
    for j, m in enumerate(["M0_NT", "M1_NT_H", "M2_NT_oracle_q", "M3_NT_D0", "M4_NT_D0_H"]):
        yh = np.exp(ridge_fit_pred(feats(tr, m), y_tr, feats(te, m)))
        out[m] = eval_preds(y_te_raw, yh, seeds_te, base_hat, rng_seed=40200 + j)
    return {"dataset": "Archive 05 SFT (held-out widths 96/384 & mixtures 0.2/0.8, bits/answer)", "models": out}


def run_regime2b_posttrain_llm3b():
    """Exp 39 (Qwen2.5-3B & Granite-3B-Code, masked, fit B in {8,32} -> held-out B=128)."""
    raw = ROOT / "experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/raw"
    out = {}
    for idx_m, (tag, eps) in enumerate([("qwen3b", 1.41), ("granite3b", 1.22)]):
        recs = []
        for fp in sorted(raw.glob(f"run_{tag}_s*.csv")):
            rows = list(csv.DictReader(fp.open()))
            if rows[0]["arm"] not in ("none", "masked"):
                continue
            pts = sorted((int(r["tokens"]), float(r["test_nll"])) for r in rows)
            lnT, cens = math.log(524288.0), 1
            for i, (tok, nll) in enumerate(pts):
                if nll <= eps:
                    if i == 0:
                        lnT, cens = math.log(max(tok, 1)), 0
                    else:
                        t0, l0 = pts[i - 1]
                        lnT = math.log(max(t0 + (l0 - eps) / max(l0 - nll, 1e-12) * (tok - t0), 1.0))
                        cens = 0
                    break
            if cens == 0:
                recs.append({
                    "seed": int(rows[0]["seed"]), "B": int(rows[0]["B"]),
                    "alpha": float(rows[0]["alpha"]), "lnT": lnT,
                })
        tr = [r for r in recs if r["B"] in (8, 32)]
        te = [r for r in recs if r["B"] == 128]
        y_tr = np.array([r["lnT"] for r in tr])
        y_te = np.array([r["lnT"] for r in te])
        seeds_te = [r["seed"] for r in te]
        Bs_tr = np.array([r["B"] for r in tr], float)
        al_tr = np.array([r["alpha"] for r in tr], float)
        H_tr = np.array([bin_entropy(r["alpha"]) for r in tr], float)
        Bs_te = np.array([r["B"] for r in te], float)
        al_te = np.array([r["alpha"] for r in te], float)
        H_te = np.array([bin_entropy(r["alpha"]) for r in te], float)

        # M0: Batch-blind T0 + T1/alpha
        p0 = least_squares(lambda p: np.log(np.exp(p[0]) + np.exp(p[1]) / al_tr) - y_tr,
                           [math.log(20000.0), math.log(5000.0)], bounds=([-5.0, -5.0], [20.0, 20.0])).x
        yhat0 = np.log(math.exp(p0[0]) + math.exp(p0[1]) / al_te)

        # M1: Batch-blind + H(alpha)
        p1 = least_squares(lambda p: np.log(np.exp(p[0]) + np.exp(p[1]) / al_tr) + p[2] * H_tr - y_tr,
                           [p0[0], p0[1], 0.0], bounds=([-5.0, -5.0, -5.0], [20.0, 20.0, 5.0])).x
        yhat1 = np.log(math.exp(p1[0]) + math.exp(p1[1]) / al_te) + p1[2] * H_te

        # M2: Step-plus-token S0*L*B + T1/alpha
        p2 = least_squares(lambda p: np.log(np.exp(p[0]) * Bs_tr + np.exp(p[1]) / al_tr) - y_tr,
                           [math.log(500.0), math.log(5000.0)], bounds=([-5.0, -5.0], [20.0, 20.0])).x
        yhat2 = np.log(math.exp(p2[0]) * Bs_te + math.exp(p2[1]) / al_te)

        # M3: Step-plus-token + H(alpha)
        p3 = least_squares(lambda p: np.log(np.exp(p[0]) * Bs_tr + np.exp(p[1]) / al_tr) + p[2] * H_tr - y_tr,
                           [p2[0], p2[1], 0.0], bounds=([-5.0, -5.0, -5.0], [20.0, 20.0, 5.0])).x
        yhat3 = np.log(math.exp(p3[0]) * Bs_te + math.exp(p3[1]) / al_te) + p3[2] * H_te

        out[tag] = {
            "M0_batch_blind": eval_preds(y_te, yhat0, seeds_te, yhat0, 40300 + idx_m * 10),
            "M1_blind_plus_H": eval_preds(y_te, yhat1, seeds_te, yhat0, 40301 + idx_m * 10),
            "M2_step_plus_token": eval_preds(y_te, yhat2, seeds_te, yhat0, 40302 + idx_m * 10),
            "M3_step_plus_token_H": eval_preds(y_te, yhat3, seeds_te, yhat0, 40303 + idx_m * 10),
        }
    return {"dataset": "Exp 39 3B LLMs (fit B in {8,32} -> held-out B=128, log T*)", "models": out}


def run_regime3_rlvr():
    """Archive 09 (800 RLVR trajectories across G in {4,8,16,64}): held-out widths {96, 384} & mixtures {0.2, 0.8}."""
    p = ROOT / "experiments/archive/09_headroom_bounded_rlvr_utility_law/expt_v1/results/calibration_metrics.csv"
    rows = list(csv.DictReader(p.open()))
    tr = [r for r in rows if int(r["width"]) in (32, 64, 128) and float(r["mixture"]) in (0.1, 0.5, 0.9)]
    te = [r for r in rows if int(r["width"]) in (96, 384) or float(r["mixture"]) in (0.2, 0.8)]
    y_tr = np.array([float(r["rl_utility"]) for r in tr])
    y_te = np.array([float(r["rl_utility"]) for r in te])
    H0_tr = np.array([max(1.0 - float(r["start_accuracy"]), 1e-4) for r in tr])
    H0_te = np.array([max(1.0 - float(r["start_accuracy"]), 1e-4) for r in te])
    seeds_te = [int(r["seed"]) for r in te]

    def build_X(sub, cols):
        arr = []
        for c in cols:
            if c == "logN":
                arr.append([math.log(float(r["parameter_count"])) for r in sub])
            elif c == "logG":
                arr.append([math.log(float(r["group_size"])) for r in sub])
            elif c == "H_q":
                arr.append([bin_entropy(float(r["pretrain_stratum_fraction"])) for r in sub])
            elif c == "logD0":
                arr.append([math.log(max(float(r["starting_bits"]), 1e-5)) for r in sub])
            elif c == "logRho":
                arr.append([math.log(max(float(r["probe_rho"]), 1e-4)) for r in sub])
        return np.column_stack(arr)

    def fit_bounded(X_tr, X_te):
        mu = X_tr.mean(axis=0)
        sd = np.where(X_tr.std(axis=0) > 1e-12, X_tr.std(axis=0), 1.0)
        Z_tr = np.column_stack([np.ones(len(X_tr)), (X_tr - mu) / sd])
        Z_te = np.column_stack([np.ones(len(X_te)), (X_te - mu) / sd])
        def resid(w):
            rate = np.exp(np.clip(Z_tr @ w, -10.0, 5.0))
            return H0_tr * (1.0 - np.exp(-rate)) - y_tr
        sol = least_squares(resid, np.zeros(Z_tr.shape[1]), max_nfev=2000)
        rate_te = np.exp(np.clip(Z_te @ sol.x, -10.0, 5.0))
        return H0_te * (1.0 - np.exp(-rate_te))

    base_hat = ridge_fit_pred(build_X(tr, ["logN", "logG"]), y_tr, build_X(te, ["logN", "logG"]))
    specs = [
        ("M0_add_NG", False, ["logN", "logG"]),
        ("M1_add_NG_H", False, ["logN", "logG", "H_q"]),
        ("M2_add_NG_D0", False, ["logN", "logG", "logD0"]),
        ("M3_bounded_NG", True, ["logN", "logG"]),
        ("M4_bounded_NG_H", True, ["logN", "logG", "H_q"]),
        ("M5_bounded_NG_D0_rho", True, ["logN", "logG", "logD0", "logRho"]),
    ]
    out = {}
    for j, (name, is_b, cols) in enumerate(specs):
        Xtr, Xte = build_X(tr, cols), build_X(te, cols)
        yh = fit_bounded(Xtr, Xte) if is_b else ridge_fit_pred(Xtr, y_tr, Xte)
        out[name] = eval_preds(y_te, yh, seeds_te, base_hat, rng_seed=40400 + j)
    return {"dataset": "Archive 09 RLVR (800 runs, held-out widths 96/384 & mixtures 0.2/0.8, utility)", "models": out}


def main():
    r1 = run_regime1_pretrain()
    r2a = run_regime2a_posttrain_sft()
    r2b = run_regime2b_posttrain_llm3b()
    r3 = run_regime3_rlvr()

    summary = {
        "experiment": "40_unified_pretrain_posttrain_rl_scaling_law_exploration_start_27Dec2026",
        "study_type": "EXPLORATORY_cross_regime_predictive_scaling_law_ablation",
        "regime1_pretrain": r1,
        "regime2a_posttrain_sft": r2a,
        "regime2b_posttrain_llm3b": r2b,
        "regime3_rlvr": r3,
    }
    (HERE / "summary40.json").write_text(json.dumps(summary, indent=2) + "\n")

    for name, sec in [("PRETRAIN (Exp 13-GPU)", r1["models"]), ("POSTTRAIN SFT (Arch 05)", r2a["models"]),
                      ("POSTTRAIN 3B Qwen", r2b["models"]["qwen3b"]), ("POSTTRAIN 3B Granite", r2b["models"]["granite3b"]),
                      ("RLVR (Arch 09)", r3["models"])]:
        print(f"=== {name} ===")
        for k, v in sec.items():
            print(f"  {k:24s}: RMSE={v['rmse']:.4f} R2={v['r2']:+.3f} cut={v['cut_vs_base']*100:+6.1f}% [{v['cut_ci95'][0]*100:+5.1f}%, {v['cut_ci95'][1]*100:+5.1f}%]")

    # 3-panel cross-regime comparison figure with ax.grid(True)
    fig, axes = plt.subplots(1, 3, figsize=(14.0, 4.3))
    panels = [
        (axes[0], "(A) Pre-Training (Exp 13-GPU -> 85M)", r1["models"],
         [("M0_N", "N"), ("M1_N_K", "+K"), ("M2_N_K_alpha", "+K,+α"), ("M3_N_K_alpha_H", "+K,+α,+H")], "#1f77b4"),
        (axes[1], "(B) Post-Training SFT (Arch 05 -> 96/384)", r2a["models"],
         [("M0_NT", "N,T"), ("M1_NT_H", "+H(q)"), ("M2_NT_oracle_q", "+q_pre"), ("M3_NT_D0", "+D0"), ("M4_NT_D0_H", "+D0,+H")], "#2ca02c"),
        (axes[2], "(C) Verifiable-Reward RL (Arch 09 -> 96/384)", r3["models"],
         [("M0_add_NG", "Add\nN,G"), ("M1_add_NG_H", "Add\n+H"), ("M2_add_NG_D0", "Add\n+D0"),
          ("M3_bounded_NG", "Bound\nN,G"), ("M4_bounded_NG_H", "Bound\n+H"), ("M5_bounded_NG_D0_rho", "Bound\n+D0,ρ")], "#d62728"),
    ]
    for ax, title, mods, items, col in panels:
        xs = np.arange(len(items))
        ys = [mods[k]["cut_vs_base"] * 100.0 for k, _ in items]
        lo = [max(0.0, ys[i] - mods[items[i][0]]["cut_ci95"][0] * 100.0) for i in range(len(items))]
        hi = [max(0.0, mods[items[i][0]]["cut_ci95"][1] * 100.0 - ys[i]) for i in range(len(items))]
        ax.bar(xs, ys, yerr=[lo, hi], capsize=3.5, color=col, alpha=0.86)
        ax.axhline(0.0, color="black", lw=0.9)
        ax.set_xticks(xs)
        ax.set_xticklabels([lbl for _, lbl in items], fontsize=8.5)
        ax.set_ylabel("Held-out RMSE reduction vs. Base (%)")
        ax.set_title(title, fontsize=9.5)
        ax.grid(True, axis="y", alpha=0.35)
    fig.tight_layout()
    fig.savefig(HERE / "exp40_unified_scaling_law_ablation.png", dpi=200)
    fig.savefig(HERE / "exp40_unified_scaling_law_ablation.pdf")
    plt.close(fig)
    print("EXP40_DONE")


if __name__ == "__main__":
    main()
