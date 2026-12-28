#!/usr/bin/env python3
"""Experiment 39 analysis: censoring-aware right-censored Gaussian Tobit MLE + OLS sensitivity,
pre-registered threshold sensitivity bands, 20,000-draw 5-seed block bootstrap (126 distinct
multisets), G1-G5 gate evaluation per 3B model family, and publication-grade figure.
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
from scipy.optimize import least_squares, minimize
from scipy.stats import norm

HERE = pathlib.Path(__file__).resolve().parent
RAW = HERE / "raw"
T_CAP = 524288.0
BS = [8, 32, 128]
MODELS = {
    "qwen3b": {
        "model_id": "Qwen/Qwen2.5-3B",
        "label": "Qwen2.5-3B (3.09B)",
        "seeds": [39101, 39102, 39103, 39104, 39105],
        "eps_star": 1.41,
        "sens_band": [1.40, 1.41, 1.42],
        "rng_seed": 39141,
    },
    "granite3b": {
        "model_id": "ibm-granite/granite-3b-code-base",
        "label": "Granite-3B-Code (3.3B)",
        "seeds": [39401, 39402, 39403, 39404, 39405],
        "eps_star": 1.22,
        "sens_band": [1.20, 1.22, 1.24],
        "rng_seed": 39422,
    },
}


def first_crossing(rows, eps: float):
    """First log-linear interpolated crossing of test_nll <= eps; returns (lnT, censored)."""
    pts = [(int(r["tokens"]), float(r["test_nll"])) for r in rows]
    pts.sort(key=lambda z: z[0])
    for i, (tok, nll) in enumerate(pts):
        if nll <= eps:
            if i == 0:
                return math.log(max(tok, 1)), 0
            t0, l0 = pts[i - 1]
            if l0 <= eps or abs(l0 - nll) < 1e-12:
                return math.log(max(tok, 1)), 0
            frac = (l0 - eps) / (l0 - nll)
            t_star = max(t0 + frac * (tok - t0), 1.0)
            return math.log(t_star), 0
    return math.log(T_CAP), 1


def tobit_slope(x, y, cens):
    """Right-censored Gaussian Tobit MLE for y = b0 + b1*x + N(0, sigma^2).
    Returns (b0, b1, sigma). When 0 censored, coincides with OLS."""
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


def fit_step_law(recs):
    """Fit T*(B, alpha) = s0L*B + T1/alpha in log space on uncensored records."""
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


def fit_batch_blind_null(recs):
    """Fit batch-blind null T*(alpha) = T0 + T1/alpha in log space on uncensored records."""
    sub = [r for r in recs if r["cens"] == 0]
    al = np.array([r["alpha"] for r in sub], dtype=np.float64)
    y = np.array([r["lnT"] for r in sub], dtype=np.float64)
    sol = least_squares(
        lambda p: np.log(np.exp(p[0]) + np.exp(p[1]) / al) - y,
        [math.log(20000.0), math.log(5000.0)],
        bounds=([-5.0, -5.0], [20.0, 20.0]),
    )
    return float(math.exp(sol.x[0])), float(math.exp(sol.x[1]))


def fit_pure_token_null(recs):
    """Fit pure token null T*(alpha) = T1/alpha in log space on uncensored records."""
    sub = [r for r in recs if r["cens"] == 0]
    al = np.array([r["alpha"] for r in sub], dtype=np.float64)
    y = np.array([r["lnT"] for r in sub], dtype=np.float64)
    return float(math.exp(np.mean(y + np.log(al))))


def compute_stats(recs):
    st = {}
    # G1: e_B at alpha=1 (none arm)
    none_r = [r for r in recs if r["arm"] == "none"]
    _, eb_tobit, _ = tobit_slope([math.log(r["B"]) for r in none_r], [r["lnT"] for r in none_r], [r["cens"] for r in none_r])
    eb_ols = float(np.polyfit([math.log(r["B"]) for r in none_r], [r["lnT"] for r in none_r], 1)[0])
    st["e_B_tobit"] = eb_tobit
    st["e_B_ols"] = eb_ols

    for arm in ["masked", "text"]:
        ea_tobit_list = []
        for B in BS:
            sub = [r for r in recs if r["B"] == B and r["arm"] in ("none", arm)]
            _, b1_t, _ = tobit_slope([math.log(r["alpha"]) for r in sub], [r["lnT"] for r in sub], [r["cens"] for r in sub])
            b1_o = float(np.polyfit([math.log(r["alpha"]) for r in sub], [r["lnT"] for r in sub], 1)[0])
            st[f"e_alpha_{arm}_B{B}_tobit"] = -b1_t
            st[f"e_alpha_{arm}_B{B}_ols"] = -b1_o
            ea_tobit_list.append(-b1_t)
        st[f"delta_B_{arm}_tobit"] = st[f"e_alpha_{arm}_B8_tobit"] - st[f"e_alpha_{arm}_B128_tobit"]
        st[f"mean_e_alpha_{arm}_tobit"] = float(np.mean(ea_tobit_list))

    # G5: paired mean e_alpha(text) - e_alpha(masked) across B in {8, 32, 128}
    st["diff_text_minus_masked_tobit"] = st["mean_e_alpha_text_tobit"] - st["mean_e_alpha_masked_tobit"]

    # G4: Out-of-sample batch extrapolation B in {8, 32} -> held-out B = 128 on masked (+ none)
    for arm in ["masked", "text"]:
        tr_ext = [r for r in recs if r["B"] in (8, 32) and r["arm"] in ("none", arm)]
        te_ext = [r for r in recs if r["B"] == 128 and r["arm"] in ("none", arm) and r["cens"] == 0]
        if len(te_ext) >= 2 and len([r for r in tr_ext if r["cens"] == 0]) >= 3:
            s0L, T1 = fit_step_law(tr_ext)
            t0_b, t1_b = fit_batch_blind_null(tr_ext)
            t1_p = fit_pure_token_null(tr_ext)
            y_te = np.array([r["lnT"] for r in te_ext], dtype=np.float64)
            yhat_step = np.array([math.log(s0L * r["B"] + T1 / r["alpha"]) for r in te_ext], dtype=np.float64)
            yhat_blind = np.array([math.log(t0_b + t1_b / r["alpha"]) for r in te_ext], dtype=np.float64)
            yhat_tok = np.array([math.log(t1_p / r["alpha"]) for r in te_ext], dtype=np.float64)
            rmse_step = float(np.sqrt(np.mean((y_te - yhat_step) ** 2)))
            rmse_blind = float(np.sqrt(np.mean((y_te - yhat_blind) ** 2)))
            rmse_tok = float(np.sqrt(np.mean((y_te - yhat_tok) ** 2)))
            st[f"extrap_B128_{arm}_rmse_step"] = rmse_step
            st[f"extrap_B128_{arm}_rmse_blind"] = rmse_blind
            st[f"extrap_B128_{arm}_cut_vs_blind"] = (rmse_blind - rmse_step) / rmse_blind
            st[f"extrap_B128_{arm}_cut_vs_token"] = (rmse_tok - rmse_step) / rmse_tok
        else:
            st[f"extrap_B128_{arm}_rmse_step"] = float("nan")
            st[f"extrap_B128_{arm}_rmse_blind"] = float("nan")
            st[f"extrap_B128_{arm}_cut_vs_blind"] = float("nan")
            st[f"extrap_B128_{arm}_cut_vs_token"] = float("nan")

        # Companion interpolation B in {8, 128} -> held-out B = 32
        tr_int = [r for r in recs if r["B"] in (8, 128) and r["arm"] in ("none", arm)]
        te_int = [r for r in recs if r["B"] == 32 and r["arm"] in ("none", arm) and r["cens"] == 0]
        if len(te_int) >= 2 and len([r for r in tr_int if r["cens"] == 0]) >= 3:
            s0L_i, T1_i = fit_step_law(tr_int)
            t0_bi, t1_bi = fit_batch_blind_null(tr_int)
            y_ti = np.array([r["lnT"] for r in te_int], dtype=np.float64)
            yh_si = np.array([math.log(s0L_i * r["B"] + T1_i / r["alpha"]) for r in te_int], dtype=np.float64)
            yh_bi = np.array([math.log(t0_bi + t1_bi / r["alpha"]) for r in te_int], dtype=np.float64)
            rm_si = float(np.sqrt(np.mean((y_ti - yh_si) ** 2)))
            rm_bi = float(np.sqrt(np.mean((y_ti - yh_bi) ** 2)))
            st[f"interp_B32_{arm}_rmse_step"] = rm_si
            st[f"interp_B32_{arm}_cut_vs_blind"] = (rm_bi - rm_si) / rm_bi
        else:
            st[f"interp_B32_{arm}_rmse_step"] = float("nan")
            st[f"interp_B32_{arm}_cut_vs_blind"] = float("nan")
    return st


def analyze_model_threshold(raw_rows, seeds, eps: float, rng_seed: int, draws: int = 20000):
    recs = []
    for fname, rows in raw_rows:
        r0 = rows[0]
        lnT, cens = first_crossing(rows, eps)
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
    return {
        "eps_nats": eps,
        "n_runs": len(recs),
        "n_censored": int(sum(r["cens"] for r in recs)),
        "point": point,
        "ci95": ci95,
        "per_seed": per_seed,
    }


def evaluate_gates(res, seeds):
    p, ci, ps = res["point"], res["ci95"], res["per_seed"]
    g1 = (
        p["e_B_tobit"] > 0.20
        and ci["e_B_tobit"][0] > 0.0
        and all(ps[str(s)]["e_B_tobit"] > 0.0 for s in seeds)
    )
    g2 = (
        0.0 < p["e_alpha_masked_B128_tobit"] < 0.80
        and ci["e_alpha_masked_B128_tobit"][0] > 0.0
        and ci["e_alpha_masked_B128_tobit"][1] < 0.85
    )
    g3 = p["delta_B_masked_tobit"] >= 0.10 and ci["delta_B_masked_tobit"][0] > 0.0
    g4 = (
        p["extrap_B128_masked_cut_vs_blind"] >= 0.25
        and ci["extrap_B128_masked_cut_vs_blind"][0] > 0.0
        and all(ps[str(s)]["extrap_B128_masked_cut_vs_blind"] > 0.0 for s in seeds)
    )
    g5 = p["diff_text_minus_masked_tobit"] > 0.05 and ci["diff_text_minus_masked_tobit"][0] > 0.0
    return {
        "G1_batch_scaling_alpha1": "SUPPORTED" if g1 else "NOT_ESTABLISHED",
        "G2_masked_sublinear_B128": "SUPPORTED" if g2 else "NOT_ESTABLISHED",
        "G3_small_batch_amplification_masked": "SUPPORTED" if g3 else "NOT_ESTABLISHED",
        "G4_extrap_B128_masked_beats_blind": "SUPPORTED" if g4 else "NOT_ESTABLISHED",
        "G5_text_exceeds_masked_interference": "SUPPORTED" if g5 else "NOT_ESTABLISHED",
    }


def main():
    summary = {
        "experiment": "39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026",
        "t_cap_tokens": int(T_CAP),
        "bootstrap_draws": 20000,
        "models": {},
    }

    for tag, cfg in MODELS.items():
        csvs = sorted(RAW.glob(f"run_{tag}_s*.csv"))
        assert len(csvs) == 105, f"Expected 105 CSVs for {tag}, found {len(csvs)}"
        raw_rows = [(p.name, list(csv.DictReader(p.open()))) for p in csvs]
        base_test = float(raw_rows[0][1][0]["test_nll"])
        min_tests = [min(float(r["test_nll"]) for r in rows) for _, rows in raw_rows]

        prim = analyze_model_threshold(raw_rows, cfg["seeds"], cfg["eps_star"], cfg["rng_seed"])
        gates = evaluate_gates(prim, cfg["seeds"])
        sens = {}
        for j, eps in enumerate(cfg["sens_band"]):
            if abs(eps - cfg["eps_star"]) < 1e-9:
                sens[f"{eps:.2f}"] = prim
            else:
                sens[f"{eps:.2f}"] = analyze_model_threshold(raw_rows, cfg["seeds"], eps, cfg["rng_seed"] + 10 + j)

        summary["models"][tag] = {
            "model_id": cfg["model_id"],
            "n_runs": len(raw_rows),
            "n_seeds": len(cfg["seeds"]),
            "base_heldout_test_nll": base_test,
            "min_observed_heldout_test_nll": min(min_tests),
            "primary_eps_nats": cfg["eps_star"],
            "gates": gates,
            "primary": prim,
            "sensitivity_band": {
                k: {
                    "n_censored": v["n_censored"],
                    "e_B_tobit": v["point"]["e_B_tobit"],
                    "e_alpha_masked_B128": v["point"]["e_alpha_masked_B128_tobit"],
                    "e_alpha_masked_B8": v["point"]["e_alpha_masked_B8_tobit"],
                    "delta_B_masked": v["point"]["delta_B_masked_tobit"],
                    "e_alpha_text_B128": v["point"]["e_alpha_text_B128_tobit"],
                    "e_alpha_text_B32": v["point"]["e_alpha_text_B32_tobit"],
                    "e_alpha_text_B8": v["point"]["e_alpha_text_B8_tobit"],
                    "diff_text_minus_masked": v["point"]["diff_text_minus_masked_tobit"],
                    "extrap_B128_masked_cut": v["point"]["extrap_B128_masked_cut_vs_blind"],
                }
                for k, v in sens.items()
            },
        }
        p = prim["point"]
        print(f"=== {tag} ({cfg['model_id']}, eps*={cfg['eps_star']}, cens={prim['n_censored']}/105) ===")
        print("  GATES:", gates)
        print(f"  e_B={p['e_B_tobit']:.3f} {prim['ci95']['e_B_tobit']}")
        print(f"  masked: B128={p['e_alpha_masked_B128_tobit']:.3f} -> B32={p['e_alpha_masked_B32_tobit']:.3f} -> B8={p['e_alpha_masked_B8_tobit']:.3f} (dB={p['delta_B_masked_tobit']:+.3f} {prim['ci95']['delta_B_masked_tobit']})")
        print(f"  text:   B128={p['e_alpha_text_B128_tobit']:.3f} -> B32={p['e_alpha_text_B32_tobit']:.3f} -> B8={p['e_alpha_text_B8_tobit']:.3f} (diff={p['diff_text_minus_masked_tobit']:+.3f} {prim['ci95']['diff_text_minus_masked_tobit']})")
        print(f"  extrap B128 masked cut vs blind={p['extrap_B128_masked_cut_vs_blind']*100:+.1f}% {prim['ci95']['extrap_B128_masked_cut_vs_blind']}, vs token={p['extrap_B128_masked_cut_vs_token']*100:+.1f}%")

    (HERE / "summary39.json").write_text(json.dumps(summary, indent=2) + "\n")

    # Publication-grade 2-panel figure with ax.grid(True)
    fig, axes = plt.subplots(1, 2, figsize=(12.4, 4.4))
    x = np.arange(len(BS))
    w = 0.34
    for ax, tag in zip(axes, ["qwen3b", "granite3b"]):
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
        ax.axhline(1.0, ls="--", color="black", lw=1.1, label=r"Pure token bound ($e_\alpha = 1$)")
        ax.set_xticks(x)
        ax.set_xticklabels([f"B = {B}" for B in BS])
        ax.set_ylabel(r"Share elasticity $e_\alpha$ (Tobit MLE, 5 seeds)")
        n_supp = sum(1 for v in m["gates"].values() if v == "SUPPORTED")
        ax.set_title(
            f"{MODELS[tag]['label']} (held-out GSM8K $\\leq {m['primary_eps_nats']:.2f}$, {res['n_censored']}/105 cens)\n"
            f"$e_B={p['e_B_tobit']:.2f}$, extrap $B{{=}}128$ cut {p['extrap_B128_masked_cut_vs_blind']*100:+.1f}% ({n_supp}/5 gates Supp.)",
            fontsize=9.5,
        )
        ax.grid(True, axis="y", alpha=0.35)
        ax.legend(fontsize=8, loc="upper right")
    fig.tight_layout()
    fig.savefig(HERE / "exp39_multiscale_multifamily_dilution.png", dpi=200)
    fig.savefig(HERE / "exp39_multiscale_multifamily_dilution.pdf")
    plt.close(fig)
    print("EXP39_ANALYSIS_AND_FIGURE_OK")


if __name__ == "__main__":
    main()
