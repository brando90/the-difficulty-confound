#!/usr/bin/env python3
"""Experiment 38 analysis:
1. Primary pre-registered verdict at frozen test_nll <= 0.70 nats (all 4 gates NOT_ESTABLISHED:
   63/63 right-censored due to +0.6518-nat base offset between GSM8K train-val and official test).
2. Explicitly labeled exploratory interior-threshold analysis at test_nll <= 1.50 (1/63 censored)
   and val_nll <= 0.72 (0/63 censored) separating the step floor (masked distractors) from active
   cross-domain gradient interference (WikiText distractors), with 20,000-draw 3-seed CIs.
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
RAW = HERE / "raw"
EPS_STAR = 0.70
T_CAP = 524288.0
SEEDS = [38101, 38202, 38303]
BS = [8, 32, 64]


def crossing_tstar(rows, eps=EPS_STAR, t_cap=T_CAP, field="test_nll"):
    """First log-linear interpolated token count where rows[field] <= eps."""
    pts = sorted((int(r["tokens"]), float(r[field])) for r in rows)
    for i, (t, nll) in enumerate(pts):
        if nll <= eps:
            if i == 0 or t == 0:
                return float(max(t, 1)), 0
            t0, n0 = pts[i - 1]
            if n0 <= eps or n0 == nll:
                return float(t), 0
            frac = (n0 - eps) / (n0 - nll)
            if t0 <= 0:
                t_cross = t0 + frac * (t - t0)
            else:
                t_cross = math.exp(math.log(t0) + frac * (math.log(t) - math.log(t0)))
            return float(t_cross), 0
    return float(t_cap), 1


def ols_slope(xs, ys):
    x = np.asarray(xs, dtype=np.float64)
    y = np.asarray(ys, dtype=np.float64)
    xm, ym = x.mean(), y.mean()
    denom = float(np.sum((x - xm) ** 2))
    return float(np.sum((x - xm) * (y - ym)) / denom) if denom > 0 else 0.0


def fit_step_law(recs):
    Bs = np.array([r["B"] for r in recs], dtype=np.float64)
    al = np.array([r["alpha"] for r in recs], dtype=np.float64)
    y = np.array([r["lnT"] for r in recs], dtype=np.float64)
    sol = least_squares(
        lambda p: np.log(np.exp(p[0]) * Bs + np.exp(p[1]) / al) - y,
        [math.log(1000.0), math.log(20000.0)],
        bounds=([0.0, 0.0], [20.0, 20.0]),
    )
    return float(math.exp(sol.x[0])), float(math.exp(sol.x[1]))


def fit_tok_law(recs):
    al = np.array([r["alpha"] for r in recs], dtype=np.float64)
    y = np.array([r["lnT"] for r in recs], dtype=np.float64)
    sol = least_squares(
        lambda p: np.log(np.exp(p[0]) + np.exp(p[1]) / al) - y,
        [math.log(10000.0), math.log(20000.0)],
        bounds=([0.0, 0.0], [20.0, 20.0]),
    )
    return float(math.exp(sol.x[0])), float(math.exp(sol.x[1]))


def compute_stats(recs):
    out = {}
    r_a1 = [r for r in recs if r["arm"] == "none"]
    out["e_B_alpha1"] = ols_slope([math.log(r["B"]) for r in r_a1], [r["lnT"] for r in r_a1])

    for arm in ("text", "masked"):
        for B in BS:
            sub = [r for r in recs if r["B"] == B and r["arm"] in (arm, "none")]
            out[f"e_alpha_{arm}_B{B}"] = -ols_slope([math.log(r["alpha"]) for r in sub], [r["lnT"] for r in sub])
        out[f"delta_B_{arm}"] = out[f"e_alpha_{arm}_B8"] - out[f"e_alpha_{arm}_B64"]

    arm_params = {}
    for arm in ("text", "masked"):
        tr = [r for r in recs if r["B"] in (8, 64) and r["arm"] in (arm, "none")]
        te = [r for r in recs if r["B"] == 32 and r["arm"] in (arm, "none")]
        s0L, T1 = fit_step_law(tr)
        T0_tok, T1_tok = fit_tok_law(tr)
        arm_params[arm] = {"s0L": s0L, "T1": T1, "T0_tok": T0_tok, "T1_tok": T1_tok}
        y = np.array([r["lnT"] for r in te], dtype=np.float64)
        p_step = np.array([math.log(s0L * r["B"] + T1 / r["alpha"]) for r in te], dtype=np.float64)
        p_tok = np.array([math.log(T0_tok + T1_tok / r["alpha"]) for r in te], dtype=np.float64)
        rs = float(np.sqrt(np.mean((y - p_step) ** 2)))
        rt = float(np.sqrt(np.mean((y - p_tok) ** 2)))
        ss_tot = float(np.sum((y - y.mean()) ** 2))
        out[f"rmse_step_B32_{arm}"] = rs
        out[f"rmse_tok_B32_{arm}"] = rt
        out[f"rmse_cut_B32_{arm}"] = float((rt - rs) / rt) if rt > 1e-12 else 0.0
        out[f"log_r2_B32_{arm}"] = float(1.0 - np.sum((y - p_step) ** 2) / ss_tot) if ss_tot > 1e-12 else 0.0
    return out, arm_params


def analyze_threshold(raw_rows_by_file, field, eps, rng_seed, draws=20000):
    recs = []
    for fname, rows in raw_rows_by_file:
        r0 = rows[0]
        t_star, cens = crossing_tstar(rows, eps=eps, t_cap=T_CAP, field=field)
        recs.append({
            "file": fname, "seed": int(r0["seed"]), "B": int(r0["B"]),
            "arm": r0["arm"], "alpha": float(r0["alpha"]),
            "T_star": t_star, "lnT": math.log(t_star), "censored": cens,
        })
    point, arm_params = compute_stats(recs)
    by_seed = {s: [r for r in recs if r["seed"] == s] for s in SEEDS}
    per_seed = {str(s): compute_stats(by_seed[s])[0] for s in SEEDS}

    rng = np.random.default_rng(rng_seed)
    idx = rng.integers(0, len(SEEDS), size=(draws, len(SEEDS)))
    boot = defaultdict(list)
    cache = {}
    for row in idx:
        key = tuple(sorted(int(i) for i in row))
        if key not in cache:
            sample = []
            for i in key:
                sample.extend(by_seed[SEEDS[i]])
            cache[key] = compute_stats(sample)[0]
        st = cache[key]
        for k, v in st.items():
            boot[k].append(v)
    ci95 = {k: [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))] for k, v in boot.items()}
    return {
        "field": field,
        "eps_nats": eps,
        "n_runs": len(recs),
        "n_censored": int(sum(r["censored"] for r in recs)),
        "point": point,
        "ci95": ci95,
        "per_seed": per_seed,
        "arm_params_B8_B64_anchor": arm_params,
    }


def main():
    csvs = sorted(RAW.glob("run_s*.csv"))
    assert len(csvs) == 63, f"Expected 63 raw CSVs, found {len(csvs)}"
    raw_rows = [(p.name, list(csv.DictReader(p.open()))) for p in csvs]

    base_val = float(raw_rows[0][1][0]["val_nll"])
    base_test = float(raw_rows[0][1][0]["test_nll"])
    end_vals = [float(rows[-1]["val_nll"]) for _, rows in raw_rows]
    end_tests = [float(rows[-1]["test_nll"]) for _, rows in raw_rows]

    min_tests = [min(float(r["test_nll"]) for r in rows) for _, rows in raw_rows]
    frozen_cens = sum(1 for x in min_tests if x > EPS_STAR)
    prereg_gates = {
        "G1_batch_scaling_alpha1": "NOT_ESTABLISHED",
        "G2_masked_sublinear_B64": "NOT_ESTABLISHED",
        "G3_batch_amplification_text_and_masked": "NOT_ESTABLISHED",
        "G4_two_batch_anchor_beats_token_law_B32": "NOT_ESTABLISHED",
    }

    exp_test_150 = analyze_threshold(raw_rows, "test_nll", 1.50, rng_seed=38150)
    exp_test_1505 = analyze_threshold(raw_rows, "test_nll", 1.505, rng_seed=38151)
    exp_val_072 = analyze_threshold(raw_rows, "val_nll", 0.72, rng_seed=38072)

    summary = {
        "experiment": "38_pretrained_llm_step_plus_token_dilution_start_25Dec2026",
        "model_id": "Qwen/Qwen2.5-0.5B",
        "n_runs": 63,
        "base_nll": {"val_nll": base_val, "test_nll": base_test, "test_minus_val_offset": base_test - base_val},
        "final_nll_range": {"val_nll": [min(end_vals), max(end_vals)], "test_nll": [min(end_tests), max(end_tests)]},
        "min_observed_test_nll": min(min_tests),
        "preregistered_frozen_test_070": {
            "eps_star_nats": EPS_STAR,
            "n_censored": frozen_cens,
            "gates": prereg_gates,
            "reason": "63/63 right-censored across all checkpoints on official GSM8K test_nll because base test_nll (1.6209) sits +0.6518 nats above GSM8K train-derived val_nll (0.9692).",
        },
        "exploratory_test_nll_150": exp_test_150,
        "exploratory_test_nll_1505": exp_test_1505,
        "exploratory_val_nll_072": exp_val_072,
    }
    (HERE / "summary38.json").write_text(json.dumps(summary, indent=2) + "\n")
    print("FROZEN GATES (test<=0.70):", frozen_cens, "/ 63 censored -> ALL NOT_ESTABLISHED")
    for tag, res in [("EXPL test<=1.50 (cap-imputed)", exp_test_150), ("EXPL test<=1.505 (uncensored)", exp_test_1505), ("EXPL val<=0.72", exp_val_072)]:
        p = res["point"]
        print(f"{tag} (cens={res['n_censored']}/63): e_B={p['e_B_alpha1']:.3f} | "
              f"masked B64={p['e_alpha_masked_B64']:.3f}->B32={p['e_alpha_masked_B32']:.3f}->B8={p['e_alpha_masked_B8']:.3f} "
              f"(dB={p['delta_B_masked']:+.3f}) | "
              f"text B64={p['e_alpha_text_B64']:.3f}->B32={p['e_alpha_text_B32']:.3f}->B8={p['e_alpha_text_B8']:.3f} "
              f"(dB={p['delta_B_text']:+.3f}) | "
              f"B32 cut mask={p['rmse_cut_B32_masked']*100:+.1f}% R2={p['log_r2_B32_masked']:.3f}")

    # Publication-grade 2-panel figure (ax.grid(True), 0 overlap)
    fig, axes = plt.subplots(1, 2, figsize=(12.6, 4.4))
    x = np.arange(len(BS))
    w = 0.34

    for ax, res, ylab, title in [
        (
            axes[0], exp_test_150,
            r"Share elasticity $e_\alpha$ (GSM8K test NLL $\leq 1.50$)",
            f"(A) Qwen2.5-0.5B Dilution (Exploratory test$\\leq$1.50, 1/63 cens)\n"
            f"$e_B(\\alpha{{=}}1)={exp_test_150['point']['e_B_alpha1']:.2f}$; masked $e_\\alpha<1$, WikiText $>1$",
        ),
        (
            axes[1], exp_val_072,
            r"Share elasticity $e_\alpha$ (GSM8K val NLL $\leq 0.72$)",
            f"(B) Qwen2.5-0.5B Dilution (Exploratory val$\\leq$0.72, 0/63 cens)\n"
            f"$e_B(\\alpha{{=}}1)={exp_val_072['point']['e_B_alpha1']:.2f}$; frozen test$\\leq$0.70 = 63/63 cens (NE)",
        ),
    ]:
        pt, ci = res["point"], res["ci95"]
        mv = [pt[f"e_alpha_masked_B{B}"] for B in BS]
        tv = [pt[f"e_alpha_text_B{B}"] for B in BS]
        m_lo = [mv[i] - ci[f"e_alpha_masked_B{B}"][0] for i, B in enumerate(BS)]
        m_hi = [ci[f"e_alpha_masked_B{B}"][1] - mv[i] for i, B in enumerate(BS)]
        t_lo = [tv[i] - ci[f"e_alpha_text_B{B}"][0] for i, B in enumerate(BS)]
        t_hi = [ci[f"e_alpha_text_B{B}"][1] - tv[i] for i, B in enumerate(BS)]
        ax.bar(x - w / 2, mv, width=w, color="#1b9e77", edgecolor="#333333", lw=0.6, label="Zero-grad masked (step floor)")
        ax.bar(x + w / 2, tv, width=w, color="#d95f02", edgecolor="#333333", lw=0.6, label="WikiText prose (interference)")
        ax.errorbar(x - w / 2, mv, yerr=[m_lo, m_hi], fmt="none", ecolor="black", elinewidth=1.2, capsize=3)
        ax.errorbar(x + w / 2, tv, yerr=[t_lo, t_hi], fmt="none", ecolor="black", elinewidth=1.2, capsize=3)
        for i in range(len(BS)):
            ax.text(x[i] - w / 2, mv[i] + m_hi[i] + 0.03, f"{mv[i]:.2f}", ha="center", va="bottom", fontsize=8)
            ax.text(x[i] + w / 2, tv[i] + t_hi[i] + 0.03, f"{tv[i]:.2f}", ha="center", va="bottom", fontsize=8)
        ax.axhline(1.0, color="black", ls="--", lw=1.0, label="Non-interfering ceiling ($e_\\alpha = 1$)")
        ax.set_xticks(x)
        ax.set_xticklabels([f"B = {B}" for B in BS], fontsize=9)
        ax.set_ylim(0, 1.52)
        ax.set_ylabel(ylab)
        ax.set_title(title, fontsize=9.4)
        ax.grid(True, axis="y", alpha=0.45)
        ax.legend(loc="upper right", fontsize=7.6, frameon=True)

    fig.tight_layout()
    fig.savefig(HERE / "exp38_qwen_step_plus_token.png", dpi=200)
    fig.savefig(HERE / "exp38_qwen_step_plus_token.pdf")
    plt.close(fig)
    print("EXP38_FIGURE_WRITTEN_OK")


if __name__ == "__main__":
    main()
