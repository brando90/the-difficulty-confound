#!/usr/bin/env python3
"""Experiment 41 analysis: exact log-linear crossing (with linear sensitivity),
right-censored Gaussian Tobit MLE + OLS sensitivity, pre-registered batch-blind AND
unrestricted batch-aware 2D power-law comparators, 20,000-draw 5-seed block bootstrap,
Holm-Bonferroni step-down adjusted one-sided Phipson-Smyth bootstrap p-values (m=6),
G1/G2/G3/G4a/G4b/G5 gate verdicts per model, and publication-grade Type-1 figure.
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["text.usetex"] = True
matplotlib.rcParams["font.family"] = "serif"
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import least_squares, minimize
from scipy.stats import norm

HERE = pathlib.Path(__file__).resolve().parent
RAW = HERE / "raw"
T_CAP = 524288.0
BS = [8, 32, 128]
MODELS = {
    "qwen3_06b": {
        "model_id": "Qwen/Qwen3-0.6B-Base",
        "label": "Qwen3-0.6B-Base (596M)",
        "lr": 1e-5,
        "seeds": [41101, 41102, 41103, 41104, 41105],
        "delta_star": 0.050,
        "sens_band": [0.045, 0.050, 0.055],
        "rng_seed": 41150,
    },
    "smollm2_360m": {
        "model_id": "HuggingFaceTB/SmolLM2-360M",
        "label": "SmolLM2-360M (362M)",
        "lr": 1e-4,
        "seeds": [41401, 41402, 41403, 41404, 41405],
        "delta_star": 0.055,
        "sens_band": [0.050, 0.055, 0.060],
        "rng_seed": 41455,
    },
}


def first_crossing_loglinear(rows: list[dict], delta: float) -> tuple[float, int, int]:
    """Exact log-linear crossing of D(T) = test_nll(0) - test_nll(T) >= delta.
    Returns (lnT, censored, used_zero_interval)."""
    pts = sorted([(int(r["tokens"]), float(r["test_nll"])) for r in rows], key=lambda z: z[0])
    assert pts[0][0] == 0, f"Missing step-0 checkpoint: {pts[0]}"
    l0_base = pts[0][1]
    ds = [(tok, l0_base - nll) for tok, nll in pts]
    for i in range(1, len(ds)):
        tok, d_cur = ds[i]
        if d_cur >= delta:
            t_prev, d_prev = ds[i - 1]
            if d_cur - d_prev <= 1e-12:
                return math.log(max(tok, 1)), 0, 0
            frac = (delta - d_prev) / (d_cur - d_prev)
            if t_prev > 0:
                ln_t = math.log(t_prev) + frac * (math.log(tok) - math.log(t_prev))
                return float(ln_t), 0, 0
            t_star = max(t_prev + frac * (tok - t_prev), 1.0)
            return float(math.log(t_star)), 0, 1
    return float(math.log(T_CAP)), 1, 0


def first_crossing_linear(rows: list[dict], delta: float) -> tuple[float, int]:
    """Linear-in-tokens crossing sensitivity check (matching Exp 39 convention)."""
    pts = sorted([(int(r["tokens"]), float(r["test_nll"])) for r in rows], key=lambda z: z[0])
    l0_base = pts[0][1]
    ds = [(tok, l0_base - nll) for tok, nll in pts]
    for i in range(1, len(ds)):
        tok, d_cur = ds[i]
        if d_cur >= delta:
            t_prev, d_prev = ds[i - 1]
            if d_cur - d_prev <= 1e-12:
                return math.log(max(tok, 1)), 0
            frac = (delta - d_prev) / (d_cur - d_prev)
            t_star = max(t_prev + frac * (tok - t_prev), 1.0)
            return float(math.log(t_star)), 0
    return float(math.log(T_CAP)), 1


def tobit_slope(x, y, cens) -> tuple[float, float, float]:
    x = np.asarray(x, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    c = np.asarray(cens, dtype=np.int32)
    b1_ols, b0_ols = np.polyfit(x, y, 1)
    resid = y - (b0_ols + b1_ols * x)
    sig0 = max(float(np.std(resid)), 1e-3)
    if int(np.sum(c)) == 0:
        return float(b0_ols), float(b1_ols), sig0

    def nll(params):
        b0, b1, log_s = params
        s = math.exp(log_s)
        mu = b0 + b1 * x
        u = c == 0
        ll = 0.0
        if np.any(u):
            ll += float(np.sum(norm.logpdf(y[u], loc=mu[u], scale=s)))
        if np.any(~u):
            ll += float(np.sum(norm.logsf(y[~u], loc=mu[~u], scale=s)))
        return -ll

    res = minimize(nll, [b0_ols, b1_ols, math.log(sig0)], method="BFGS")
    b0, b1, ls = res.x
    return float(b0), float(b1), float(math.exp(ls))


def fit_step_law(recs: list[dict]) -> tuple[float, float]:
    sub = [r for r in recs if r["cens"] == 0]
    Bs = np.array([r["B"] for r in sub], dtype=np.float64)
    al = np.array([r["alpha"] for r in sub], dtype=np.float64)
    y = np.array([r["lnT"] for r in sub], dtype=np.float64)
    sol = least_squares(
        lambda p: np.log(np.exp(p[0]) * Bs + np.exp(p[1]) / al) - y,
        [math.log(500.0), math.log(5000.0)],
        bounds=([-5.0, -5.0], [20.0, 20.0]),
    )
    return float(math.exp(sol.x[0])), float(math.exp(sol.x[1]))


def fit_batch_blind_null(recs: list[dict]) -> tuple[float, float]:
    sub = [r for r in recs if r["cens"] == 0]
    al = np.array([r["alpha"] for r in sub], dtype=np.float64)
    y = np.array([r["lnT"] for r in sub], dtype=np.float64)
    sol = least_squares(
        lambda p: np.log(np.exp(p[0]) + np.exp(p[1]) / al) - y,
        [math.log(20000.0), math.log(5000.0)],
        bounds=([-5.0, -5.0], [20.0, 20.0]),
    )
    return float(math.exp(sol.x[0])), float(math.exp(sol.x[1]))


def fit_2d_powerlaw(recs: list[dict]) -> np.ndarray:
    """Unrestricted batch-aware 2D power law: log T* = c + beta_B * log B - e_alpha * log alpha."""
    sub = [r for r in recs if r["cens"] == 0]
    X = np.column_stack([
        np.ones(len(sub), dtype=np.float64),
        [math.log(r["B"]) for r in sub],
        [-math.log(r["alpha"]) for r in sub],
    ])
    y = np.array([r["lnT"] for r in sub], dtype=np.float64)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    return beta


def fit_pure_token_null(recs: list[dict]) -> float:
    sub = [r for r in recs if r["cens"] == 0]
    al = np.array([r["alpha"] for r in sub], dtype=np.float64)
    y = np.array([r["lnT"] for r in sub], dtype=np.float64)
    return float(math.exp(np.mean(y + np.log(al))))


def compute_stats(recs: list[dict]) -> dict[str, float]:
    st: dict[str, float] = {}
    none_r = [r for r in recs if r["arm"] == "none"]
    _, eb_tobit, _ = tobit_slope([math.log(r["B"]) for r in none_r], [r["lnT"] for r in none_r], [r["cens"] for r in none_r])
    eb_ols = float(np.polyfit([math.log(r["B"]) for r in none_r], [r["lnT"] for r in none_r], 1)[0])
    st["e_B_tobit"] = eb_tobit
    st["e_B_ols"] = eb_ols

    for arm in ["masked", "text"]:
        ea_list = []
        for B in BS:
            sub = [r for r in recs if r["B"] == B and r["arm"] in ("none", arm)]
            _, b1_t, _ = tobit_slope([math.log(r["alpha"]) for r in sub], [r["lnT"] for r in sub], [r["cens"] for r in sub])
            b1_o = float(np.polyfit([math.log(r["alpha"]) for r in sub], [r["lnT"] for r in sub], 1)[0])
            st[f"e_alpha_{arm}_B{B}_tobit"] = -b1_t
            st[f"e_alpha_{arm}_B{B}_ols"] = -b1_o
            ea_list.append(-b1_t)
        st[f"delta_B_{arm}_tobit"] = st[f"e_alpha_{arm}_B8_tobit"] - st[f"e_alpha_{arm}_B128_tobit"]
        st[f"mean_e_alpha_{arm}_tobit"] = float(np.mean(ea_list))

    st["diff_text_minus_masked_tobit"] = st["mean_e_alpha_text_tobit"] - st["mean_e_alpha_masked_tobit"]

    # Out-of-sample batch extrapolation B in {8, 32} -> B = 128 AND interpolation B in {8, 128} -> B = 32
    for arm in ["masked", "text"]:
        for split_name, tr_bs, te_b in [("extrap_B128", (8, 32), 128), ("interp_B32", (8, 128), 32)]:
            tr = [r for r in recs if r["B"] in tr_bs and r["arm"] in ("none", arm)]
            te = [r for r in recs if r["B"] == te_b and r["arm"] in ("none", arm) and r["cens"] == 0]
            if len(te) >= 2 and len([r for r in tr if r["cens"] == 0]) >= 3:
                s0L, T1 = fit_step_law(tr)
                t0_b, t1_b = fit_batch_blind_null(tr)
                beta_pw = fit_2d_powerlaw(tr)
                t1_p = fit_pure_token_null(tr)
                y_te = np.array([r["lnT"] for r in te], dtype=np.float64)
                yh_step = np.array([math.log(s0L * r["B"] + T1 / r["alpha"]) for r in te], dtype=np.float64)
                yh_blind = np.array([math.log(t0_b + t1_b / r["alpha"]) for r in te], dtype=np.float64)
                X_te = np.column_stack([np.ones(len(te)), [math.log(r["B"]) for r in te], [-math.log(r["alpha"]) for r in te]])
                yh_pw = X_te @ beta_pw
                yh_tok = np.array([math.log(t1_p / r["alpha"]) for r in te], dtype=np.float64)
                rm_step = float(np.sqrt(np.mean((y_te - yh_step) ** 2)))
                rm_blind = float(np.sqrt(np.mean((y_te - yh_blind) ** 2)))
                rm_pw = float(np.sqrt(np.mean((y_te - yh_pw) ** 2)))
                rm_tok = float(np.sqrt(np.mean((y_te - yh_tok) ** 2)))
                st[f"{split_name}_{arm}_rmse_step"] = rm_step
                st[f"{split_name}_{arm}_rmse_blind"] = rm_blind
                st[f"{split_name}_{arm}_rmse_2d_powerlaw"] = rm_pw
                st[f"{split_name}_{arm}_cut_vs_blind"] = (rm_blind - rm_step) / rm_blind
                st[f"{split_name}_{arm}_cut_vs_2d_powerlaw"] = (rm_pw - rm_step) / rm_pw
                st[f"{split_name}_{arm}_cut_vs_token"] = (rm_tok - rm_step) / rm_tok
            else:
                for suf in ("rmse_step", "rmse_blind", "rmse_2d_powerlaw", "cut_vs_blind", "cut_vs_2d_powerlaw", "cut_vs_token"):
                    st[f"{split_name}_{arm}_{suf}"] = float("nan")
    return st


def holm_bonferroni(raw_pvals: dict[str, float]) -> dict[str, float]:
    """Step-down Holm-Bonferroni adjusted p-values."""
    items = sorted(raw_pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    adj: dict[str, float] = {}
    running_max = 0.0
    for rank, (k, p) in enumerate(items):
        val = min(1.0, (m - rank) * p)
        running_max = max(running_max, val)
        adj[k] = running_max
    return adj


def analyze_model_threshold(raw_rows: list[tuple[str, list[dict]]], seeds: list[int], delta: float,
                            rng_seed: int, mode: str = "loglinear", draws: int = 20000) -> dict:
    recs = []
    n_zero_int = 0
    base_nlls = []
    for fname, rows in raw_rows:
        r0 = rows[0]
        base_nlls.append(float(r0["test_nll"]))
        if mode == "loglinear":
            lnT, cens, uz = first_crossing_loglinear(rows, delta)
            n_zero_int += uz
        else:
            lnT, cens = first_crossing_linear(rows, delta)
        recs.append({
            "seed": int(r0["seed"]),
            "B": int(r0["B"]),
            "arm": r0["arm"],
            "alpha": float(r0["alpha"]),
            "lnT": lnT,
            "cens": cens,
        })
    point = compute_stats(recs)
    by_seed = {s: [r for r in recs if r["seed"] == s] for s in seeds}
    per_seed = {str(s): compute_stats(by_seed[s]) for s in seeds}

    rng = np.random.default_rng(rng_seed)
    idx = rng.integers(0, len(seeds), size=(draws, len(seeds)))
    boot = defaultdict(list)
    cache = {}
    for row in idx:
        key = tuple(sorted(int(i) for i in row))
        if key not in cache:
            sample = []
            for i in key:
                sample.extend(by_seed[seeds[i]])
            cache[key] = compute_stats(sample)
        st = cache[key]
        for k, v in st.items():
            boot[k].append(v)

    ci95 = {k: [float(np.nanpercentile(v, 2.5)), float(np.nanpercentile(v, 97.5))] for k, v in boot.items()}

    # One-sided Phipson-Smyth bootstrap p-values for the 6 pre-registered primary gates
    def ps_p(vals: list[float], violation_fn) -> float:
        n_v = sum(1 for x in vals if math.isnan(x) or violation_fn(x))
        return float((1 + n_v) / (1 + len(vals)))

    raw_p = {
        "G1_step_floor_eB": ps_p(boot["e_B_tobit"], lambda x: x <= 0.0),
        "G2_masked_B128_sublinear": ps_p(boot["e_alpha_masked_B128_tobit"], lambda x: x <= 0.0 or x >= 0.85),
        "G3_small_batch_amplification": ps_p(boot["delta_B_masked_tobit"], lambda x: x <= 0.0),
        "G4a_extrap_B128_vs_blind": ps_p(boot["extrap_B128_masked_cut_vs_blind"], lambda x: x <= 0.0),
        "G4b_extrap_B128_vs_2d_powerlaw": ps_p(boot["extrap_B128_masked_cut_vs_2d_powerlaw"], lambda x: x <= 0.0),
        "G5_active_text_interference": ps_p(boot["diff_text_minus_masked_tobit"], lambda x: x <= 0.0),
    }
    holm_p = holm_bonferroni(raw_p)

    return {
        "delta_nats": delta,
        "crossing_mode": mode,
        "base_test_nll_step0": float(np.mean(base_nlls)),
        "target_eps_nats": float(np.mean(base_nlls) - delta),
        "n_runs": len(recs),
        "n_censored": int(sum(r["cens"] for r in recs)),
        "n_zero_interval_crossings": n_zero_int,
        "point": point,
        "ci95": ci95,
        "raw_p_boot": raw_p,
        "holm_p_boot": holm_p,
        "per_seed": per_seed,
    }


def evaluate_gates(res: dict, seeds: list[int]) -> dict[str, str]:
    p, ci, ps, hp = res["point"], res["ci95"], res["per_seed"], res["holm_p_boot"]
    g1 = (
        p["e_B_tobit"] > 0.20
        and ci["e_B_tobit"][0] > 0.0
        and all(ps[str(s)]["e_B_tobit"] > 0.0 for s in seeds)
        and hp["G1_step_floor_eB"] < 0.05
    )
    g2 = (
        0.0 < p["e_alpha_masked_B128_tobit"] < 0.80
        and ci["e_alpha_masked_B128_tobit"][0] > 0.0
        and ci["e_alpha_masked_B128_tobit"][1] < 0.85
        and hp["G2_masked_B128_sublinear"] < 0.05
    )
    g3 = (
        p["delta_B_masked_tobit"] >= 0.10
        and ci["delta_B_masked_tobit"][0] > 0.0
        and hp["G3_small_batch_amplification"] < 0.05
    )
    g4a = (
        p["extrap_B128_masked_cut_vs_blind"] >= 0.25
        and ci["extrap_B128_masked_cut_vs_blind"][0] > 0.0
        and all(ps[str(s)]["extrap_B128_masked_cut_vs_blind"] > 0.0 for s in seeds)
        and hp["G4a_extrap_B128_vs_blind"] < 0.05
    )
    g4b = (
        p["extrap_B128_masked_cut_vs_2d_powerlaw"] >= 0.15
        and ci["extrap_B128_masked_cut_vs_2d_powerlaw"][0] > 0.0
        and all(ps[str(s)]["extrap_B128_masked_cut_vs_2d_powerlaw"] > 0.0 for s in seeds)
        and hp["G4b_extrap_B128_vs_2d_powerlaw"] < 0.05
    )
    g5 = (
        p["diff_text_minus_masked_tobit"] > 0.05
        and ci["diff_text_minus_masked_tobit"][0] > 0.0
        and hp["G5_active_text_interference"] < 0.05
    )
    return {
        "G1_step_floor_eB": "SUPPORTED" if g1 else "NOT_ESTABLISHED",
        "G2_masked_B128_sublinear": "SUPPORTED" if g2 else "NOT_ESTABLISHED",
        "G3_small_batch_amplification": "SUPPORTED" if g3 else "NOT_ESTABLISHED",
        "G4a_extrap_B128_vs_blind": "SUPPORTED" if g4a else "NOT_ESTABLISHED",
        "G4b_extrap_B128_vs_2d_powerlaw": "SUPPORTED" if g4b else "NOT_ESTABLISHED",
        "G5_active_text_interference": "SUPPORTED" if g5 else "NOT_ESTABLISHED",
    }


def make_figure(summary: dict) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(12.0, 4.3))
    x = np.arange(len(BS))
    w = 0.34
    for ax, tag in zip(axes, ["qwen3_06b", "smollm2_360m"]):
        m = summary["models"][tag]
        res = m["primary"]
        p, ci = res["point"], res["ci95"]
        for off, arm, lbl, col in [
            (-w / 2, "masked", "Zero-gradient masked", "#1f77b4"),
            (+w / 2, "text", "WikiText prose", "#d62728"),
        ]:
            ys = [p[f"e_alpha_{arm}_B{B}_tobit"] for B in BS]
            lo = [max(0.0, ys[i] - ci[f"e_alpha_{arm}_B{BS[i]}_tobit"][0]) for i in range(len(BS))]
            hi = [max(0.0, ci[f"e_alpha_{arm}_B{BS[i]}_tobit"][1] - ys[i]) for i in range(len(BS))]
            ax.bar(x + off, ys, width=w, yerr=[lo, hi], capsize=4, label=lbl, color=col, alpha=0.88)
        ax.axhline(1.0, ls="--", color="black", lw=1.1, label=r"Pure token ($e_\alpha = 1$)")
        ax.set_xticks(x)
        ax.set_xticklabels([f"$B = {B}$" for B in BS], fontsize=9.2)
        ax.set_ylabel(r"Share elasticity $e_\alpha$ (Tobit MLE, 5 seeds)", fontsize=9.6)
        n_supp = sum(1 for v in m["gates"].values() if v == "SUPPORTED")
        n_ne = len(m["gates"]) - n_supp
        ax.set_title(
            rf"{MODELS[tag]['label']} ($e_B={p['e_B_tobit']:.2f}$, 2D-PL cut {p['extrap_B128_masked_cut_vs_2d_powerlaw']*100:+.1f}\%; {n_supp}/6 Supp., {n_ne}/6 NE)",
            fontsize=9.5,
        )
        ax.grid(True, axis="y", alpha=0.45)
        ax.legend(loc="upper right", fontsize=8.4, frameon=True)
    fig.tight_layout()
    fig.savefig(HERE / "exp41_mmlu_multifamily_dilution.png", dpi=200)
    fig.savefig(HERE / "exp41_mmlu_multifamily_dilution.pdf")
    plt.close(fig)


def main() -> None:
    out = {
        "experiment": "41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026",
        "domain": "cais/mmlu (57 subjects; heldout_test = 128 packed 256-tok chunks = 32,640 preds/ckpt)",
        "t_cap": int(T_CAP),
        "bootstrap_draws": 20000,
        "multiple_comparison": "Holm-Bonferroni step-down (m=6 primary gates/model, Phipson-Smyth bootstrap p)",
        "models": {},
    }
    for tag, cfg in MODELS.items():
        files = sorted(RAW.glob(f"run_{tag}_s*.csv"))
        assert len(files) == 105, f"Expected 105 CSVs for {tag}, found {len(files)}"
        raw_rows = [(f.name, list(csv.DictReader(f.open()))) for f in files]
        meta = json.loads((RAW / f"data_meta_{tag}.json").read_text())
        assert meta["overlap_train_cal"] == 0 and meta["overlap_train_heldout"] == 0 and meta["overlap_cal_heldout"] == 0

        prim = analyze_model_threshold(raw_rows, cfg["seeds"], cfg["delta_star"], cfg["rng_seed"], mode="loglinear")
        gates = evaluate_gates(prim, cfg["seeds"])
        lin_sens = analyze_model_threshold(raw_rows, cfg["seeds"], cfg["delta_star"], cfg["rng_seed"], mode="linear")
        lin_gates = evaluate_gates(lin_sens, cfg["seeds"])
        sens = {}
        for d_val in cfg["sens_band"]:
            r_s = analyze_model_threshold(raw_rows, cfg["seeds"], d_val, cfg["rng_seed"], mode="loglinear")
            sens[f"{d_val:.3f}"] = {
                "n_censored": r_s["n_censored"],
                "point": r_s["point"],
                "ci95": r_s["ci95"],
                "holm_p_boot": r_s["holm_p_boot"],
                "gates": evaluate_gates(r_s, cfg["seeds"]),
            }
        out["models"][tag] = {
            "model_id": cfg["model_id"],
            "lr": cfg["lr"],
            "seeds": cfg["seeds"],
            "delta_star": cfg["delta_star"],
            "data_meta": meta,
            "primary": prim,
            "gates": gates,
            "linear_crossing_sensitivity": {"primary": lin_sens, "gates": lin_gates},
            "sensitivity_band": sens,
        }
        p = prim["point"]
        print(f"=== {tag} ({cfg['model_id']}, delta*={cfg['delta_star']}, cens={prim['n_censored']}/105, zero_int={prim['n_zero_interval_crossings']}) ===")
        print(f"  G1 e_B={p['e_B_tobit']:.3f} { [round(x,3) for x in prim['ci95']['e_B_tobit']] } p_Holm={prim['holm_p_boot']['G1_step_floor_eB']:.4f} -> {gates['G1_step_floor_eB']}")
        print(f"  G2 e_a(masked,128)={p['e_alpha_masked_B128_tobit']:.3f} { [round(x,3) for x in prim['ci95']['e_alpha_masked_B128_tobit']] } p_Holm={prim['holm_p_boot']['G2_masked_B128_sublinear']:.4f} -> {gates['G2_masked_B128_sublinear']}")
        print(f"  G3 delta_B={p['delta_B_masked_tobit']:+.3f} { [round(x,3) for x in prim['ci95']['delta_B_masked_tobit']] } p_Holm={prim['holm_p_boot']['G3_small_batch_amplification']:.4f} -> {gates['G3_small_batch_amplification']}")
        print(f"  G4a cut vs blind={p['extrap_B128_masked_cut_vs_blind']*100:+.1f}% { [round(x*100,1) for x in prim['ci95']['extrap_B128_masked_cut_vs_blind']] } -> {gates['G4a_extrap_B128_vs_blind']}")
        print(f"  G4b cut vs 2D-PL={p['extrap_B128_masked_cut_vs_2d_powerlaw']*100:+.1f}% { [round(x*100,1) for x in prim['ci95']['extrap_B128_masked_cut_vs_2d_powerlaw']] } -> {gates['G4b_extrap_B128_vs_2d_powerlaw']}")
        print(f"  G5 text-masked={p['diff_text_minus_masked_tobit']:+.3f} { [round(x,3) for x in prim['ci95']['diff_text_minus_masked_tobit']] } -> {gates['G5_active_text_interference']}")
        print(f"  Linear crossing sensitivity gates: {lin_gates}")

    (HERE / "summary41.json").write_text(json.dumps(out, indent=2) + "\n")
    make_figure(out)
    print("WROTE summary41.json and exp41_mmlu_multifamily_dilution.png/.pdf")


if __name__ == "__main__":
    main()
