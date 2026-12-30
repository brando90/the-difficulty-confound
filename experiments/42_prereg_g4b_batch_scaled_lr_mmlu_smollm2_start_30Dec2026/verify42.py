#!/usr/bin/env python3
"""Standalone independent verifier for Experiment 42 (imports NOTHING from analyze42.py)."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import pathlib
from collections import defaultdict

import numpy as np
from scipy.optimize import least_squares, minimize
from scipy.stats import norm

HERE = pathlib.Path(__file__).resolve().parent
RAW = HERE / "raw"
T_CAP = 524288.0
BOOT_DRAWS = 20000
SEEDS = [42101, 42102, 42103, 42104, 42105]
DELTA = 0.055
RNG_SEED = 42155
CENSOR_ABORT = 12


def indep_crossing(rows: list[dict], delta: float) -> tuple[float, int]:
    pts = sorted([(int(r["tokens"]), float(r["test_nll"])) for r in rows], key=lambda z: z[0])
    l0 = pts[0][1]
    ds = [(t, l0 - v) for t, v in pts]
    for i in range(1, len(ds)):
        t1, d1 = ds[i]
        if d1 >= delta:
            t0, d0 = ds[i - 1]
            if d1 - d0 <= 1e-12:
                return math.log(max(t1, 1)), 0
            f = (delta - d0) / (d1 - d0)
            if t0 > 0:
                return math.log(t0) + f * (math.log(t1) - math.log(t0)), 0
            return math.log(max(t0 + f * (t1 - t0), 1.0)), 0
    return math.log(T_CAP), 1


def indep_tobit(x, y, c) -> float:
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    c = np.asarray(c, int)
    b1, b0 = np.polyfit(x, y, 1)
    if int(c.sum()) == 0:
        return float(b1)
    s0 = max(float(np.std(y - (b0 + b1 * x))), 1e-3)

    def nll(p):
        s = math.exp(p[2])
        mu = p[0] + p[1] * x
        u = c == 0
        return -(float(norm.logpdf(y[u], mu[u], s).sum()) + float(norm.logsf(y[~u], mu[~u], s).sum()))

    return float(minimize(nll, [b0, b1, math.log(s0)], method="BFGS").x[1])


def indep_stats(recs: list[dict]) -> dict[str, float]:
    out: dict[str, float] = {}
    nr = [r for r in recs if r["arm"] == "none"]
    out["e_B_tobit"] = indep_tobit([math.log(r["B"]) for r in nr], [r["lnT"] for r in nr], [r["cens"] for r in nr])
    ea = {}
    for B in (8, 32, 128):
        sub = [r for r in recs if r["B"] == B and r["arm"] in ("none", "masked")]
        val = -indep_tobit([math.log(r["alpha"]) for r in sub], [r["lnT"] for r in sub], [r["cens"] for r in sub])
        ea[B] = val
        out[f"e_alpha_masked_B{B}_tobit"] = val
    out["delta_B_masked_tobit"] = ea[8] - ea[128]
    for split_name, train_bs, test_b in [("extrap_B128", (8, 32), 128), ("interp_B32", (8, 128), 32)]:
        tr = [r for r in recs if r["B"] in train_bs and r["arm"] in ("none", "masked") and r["cens"] == 0]
        te = [r for r in recs if r["B"] == test_b and r["arm"] in ("none", "masked") and r["cens"] == 0]
        Bs_tr = np.array([r["B"] for r in tr], float)
        al_tr = np.array([r["alpha"] for r in tr], float)
        y_tr = np.array([r["lnT"] for r in tr], float)
        sol_s = least_squares(lambda p: np.log(np.exp(p[0]) * Bs_tr + np.exp(p[1]) / al_tr) - y_tr, [math.log(500.0), math.log(5000.0)], bounds=([-5.0, -5.0], [20.0, 20.0]))
        sol_b = least_squares(lambda p: np.log(np.exp(p[0]) + np.exp(p[1]) / al_tr) - y_tr, [math.log(20000.0), math.log(5000.0)], bounds=([-5.0, -5.0], [20.0, 20.0]))
        X_tr = np.column_stack([np.ones(len(tr)), np.log(Bs_tr), -np.log(al_tr)])
        beta_pw, *_ = np.linalg.lstsq(X_tr, y_tr, rcond=None)
        y_te = np.array([r["lnT"] for r in te], float)
        rm_s = float(np.sqrt(np.mean((y_te - np.array([math.log(math.exp(sol_s.x[0]) * r["B"] + math.exp(sol_s.x[1]) / r["alpha"]) for r in te])) ** 2)))
        rm_b = float(np.sqrt(np.mean((y_te - np.array([math.log(math.exp(sol_b.x[0]) + math.exp(sol_b.x[1]) / r["alpha"]) for r in te])) ** 2)))
        X_te = np.column_stack([np.ones(len(te)), [math.log(r["B"]) for r in te], [-math.log(r["alpha"]) for r in te]])
        rm_pw = float(np.sqrt(np.mean((y_te - X_te @ beta_pw) ** 2)))
        out[f"{split_name}_masked_rmse_step"] = rm_s
        out[f"{split_name}_masked_rmse_blind"] = rm_b
        out[f"{split_name}_masked_rmse_2d_powerlaw"] = rm_pw
        out[f"{split_name}_masked_cut_vs_blind"] = (rm_b - rm_s) / rm_b
        out[f"{split_name}_masked_cut_vs_2d_powerlaw"] = (rm_pw - rm_s) / rm_pw
    return out


def indep_holm(raw_p: dict[str, float]) -> dict[str, float]:
    items = sorted(raw_p.items(), key=lambda kv: kv[1])
    m = len(items)
    out: dict[str, float] = {}
    prev = 0.0
    for idx, (k, p) in enumerate(items):
        adj = min(1.0, max(prev, (m - idx) * p))
        out[k] = adj
        prev = adj
    return out


def indep_gates(point, ci95, per_seed, hp, n_cens) -> dict[str, str]:
    abort = n_cens > CENSOR_ABORT
    g1 = (not abort) and point["e_B_tobit"] > 0.20 and ci95["e_B_tobit"][0] > 0.0 and all(per_seed[str(s)]["e_B_tobit"] > 0.0 for s in SEEDS) and hp["G1_step_floor_eB"] < 0.05
    g2 = (not abort) and 0.0 < point["e_alpha_masked_B128_tobit"] < 0.80 and ci95["e_alpha_masked_B128_tobit"][0] > 0.0 and ci95["e_alpha_masked_B128_tobit"][1] < 0.85 and hp["G2_masked_B128_sublinear"] < 0.05
    g4a = (not abort) and point["extrap_B128_masked_cut_vs_blind"] >= 0.25 and ci95["extrap_B128_masked_cut_vs_blind"][0] > 0.0 and all(per_seed[str(s)]["extrap_B128_masked_cut_vs_blind"] > 0.0 for s in SEEDS) and hp["G4a_extrap_B128_vs_blind"] < 0.05
    g4b = (not abort) and point["extrap_B128_masked_cut_vs_2d_powerlaw"] >= 0.15 and ci95["extrap_B128_masked_cut_vs_2d_powerlaw"][0] > 0.0 and all(per_seed[str(s)]["extrap_B128_masked_cut_vs_2d_powerlaw"] > 0.0 for s in SEEDS) and hp["G4b_extrap_B128_vs_2d_powerlaw"] < 0.05
    g3 = point["delta_B_masked_tobit"] >= 0.10 and ci95["delta_B_masked_tobit"][0] > 0.0
    return {
        "G1_step_floor_eB": "SUPPORTED" if g1 else "NOT_ESTABLISHED",
        "G2_masked_B128_sublinear": "SUPPORTED" if g2 else "NOT_ESTABLISHED",
        "G4a_extrap_B128_vs_blind": "SUPPORTED" if g4a else "NOT_ESTABLISHED",
        "G4b_extrap_B128_vs_2d_powerlaw": "SUPPORTED" if g4b else "NOT_ESTABLISHED",
        "G3_small_batch_amplification_secondary": "SUPPORTED" if g3 else "NOT_ESTABLISHED",
    }


def indep_verify(s42: dict) -> None:
    meta = json.loads((RAW / "data_meta_smollm2_360m.json").read_text())
    assert meta["overlap_train_cal"] == 0 and meta["overlap_train_heldout"] == 0 and meta["overlap_cal_heldout"] == 0
    assert meta["split_seed"] == 42000
    csvs = sorted(RAW.glob("run_smollm2_360m_s*.csv"))
    assert len(csvs) == 60
    recs = []
    for f in csvs:
        rows = list(csv.DictReader(f.open()))
        assert int(rows[-1]["tokens"]) == int(T_CAP), f"Early-stopped run: {f.name}"
        lnT, cens = indep_crossing(rows, DELTA)
        r0 = rows[0]
        recs.append({"seed": int(r0["seed"]), "B": int(r0["B"]), "arm": r0["arm"], "alpha": float(r0["alpha"]), "lnT": lnT, "cens": cens})
    prim = s42["primary"]
    n_cens = sum(r["cens"] for r in recs)
    assert prim["n_runs"] == 60 and prim["n_censored"] == n_cens
    pt = indep_stats(recs)
    for k, v in pt.items():
        assert abs(v - prim["point"][k]) < 1e-8, f"Point mismatch {k}: {v} vs {prim['point'][k]}"
    by_seed = {s: [r for r in recs if r["seed"] == s] for s in SEEDS}
    per_seed = {str(s): indep_stats(by_seed[s]) for s in SEEDS}
    rng = np.random.default_rng(RNG_SEED)
    idx = rng.integers(0, len(SEEDS), size=(BOOT_DRAWS, len(SEEDS)))
    boot = defaultdict(list)
    cache = {}
    for row in idx:
        key = tuple(sorted(int(i) for i in row))
        if key not in cache:
            samp = []
            for i in key:
                samp.extend(by_seed[SEEDS[i]])
            cache[key] = indep_stats(samp)
        st = cache[key]
        for k, v in st.items():
            boot[k].append(v)
    for k in ["e_B_tobit", "e_alpha_masked_B128_tobit", "delta_B_masked_tobit", "extrap_B128_masked_cut_vs_blind", "extrap_B128_masked_cut_vs_2d_powerlaw"]:
        lo, hi = float(np.nanpercentile(boot[k], 2.5)), float(np.nanpercentile(boot[k], 97.5))
        got_lo, got_hi = prim["ci95"][k]
        assert abs(lo - got_lo) < 1e-8 and abs(hi - got_hi) < 1e-8, f"CI95 mismatch {k}"

    def ps_p(vals, fn) -> float:
        return float((1 + sum(1 for x in vals if math.isnan(x) or fn(x))) / (1 + len(vals)))

    raw_p = {
        "G1_step_floor_eB": ps_p(boot["e_B_tobit"], lambda x: x <= 0.0),
        "G2_masked_B128_sublinear": ps_p(boot["e_alpha_masked_B128_tobit"], lambda x: x <= 0.0 or x >= 0.85),
        "G4a_extrap_B128_vs_blind": ps_p(boot["extrap_B128_masked_cut_vs_blind"], lambda x: x <= 0.0),
        "G4b_extrap_B128_vs_2d_powerlaw": ps_p(boot["extrap_B128_masked_cut_vs_2d_powerlaw"], lambda x: x <= 0.0),
    }
    hp = indep_holm(raw_p)
    for k in raw_p:
        assert abs(raw_p[k] - prim["raw_p_boot"][k]) < 1e-12
        assert abs(hp[k] - prim["holm_p_boot"][k]) < 1e-12
    want = indep_gates(pt, prim["ci95"], per_seed, hp, n_cens)
    assert s42["gates"] == want, f"Gate mismatch {s42['gates']} vs {want}"


def verify_results_md(s42: dict) -> None:
    txt = (HERE / "results.md").read_text()
    p = s42["primary"]["point"]
    snippets = [
        f"{p['e_B_tobit']:.3f}",
        f"{p['e_alpha_masked_B128_tobit']:.3f}",
        f"{100.0 * p['extrap_B128_masked_cut_vs_2d_powerlaw']:+.1f}%".replace("+", "+") ,
        "60/60",
    ]
    # signed G4b percent as written in results
    g4b = 100.0 * p["extrap_B128_masked_cut_vs_2d_powerlaw"]
    snippets[2] = f"{g4b:+.1f}%"
    for snip in snippets:
        assert snip in txt, f"results.md missing verified number: {snip}"


def main() -> None:
    s42 = json.loads((HERE / "summary42.json").read_text())
    indep_verify(s42)
    verify_results_md(s42)
    mf = json.loads((HERE / "ARTIFACT_SHA256.json").read_text())
    for rel, want in mf.items():
        fp = HERE / rel
        assert fp.exists(), f"Missing pinned file: {rel}"
        assert hashlib.sha256(fp.read_bytes()).hexdigest() == want, f"SHA mismatch on {rel}"
    print(f"SHA-256 manifest verified: {len(mf)}/{len(mf)} files match")
    print("VERIFY42 PASS")


if __name__ == "__main__":
    main()
