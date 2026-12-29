#!/usr/bin/env python3
"""100% standalone independent verifier for Experiment 41 (imports NOTHING from analyze41.py)."""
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
CFG = {
    "qwen3_06b": ([41101, 41102, 41103, 41104, 41105], 0.050, 41150),
    "smollm2_360m": ([41401, 41402, 41403, 41404, 41405], 0.055, 41455),
}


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

    ea: dict[tuple[str, int], float] = {}
    for arm in ("masked", "text"):
        for B in (8, 32, 128):
            sub = [r for r in recs if r["B"] == B and r["arm"] in ("none", arm)]
            val = -indep_tobit([math.log(r["alpha"]) for r in sub], [r["lnT"] for r in sub], [r["cens"] for r in sub])
            ea[(arm, B)] = val
            out[f"e_alpha_{arm}_B{B}_tobit"] = val

    out["delta_B_masked_tobit"] = ea[("masked", 8)] - ea[("masked", 128)]
    out["diff_text_minus_masked_tobit"] = sum(ea[("text", B)] - ea[("masked", B)] for B in (8, 32, 128)) / 3.0

    for split_name, train_bs, test_b in [("extrap_B128", (8, 32), 128), ("interp_B32", (8, 128), 32)]:
        for arm in ("masked", "text"):
            tr = [r for r in recs if r["B"] in train_bs and r["arm"] in ("none", arm) and r["cens"] == 0]
            te = [r for r in recs if r["B"] == test_b and r["arm"] in ("none", arm) and r["cens"] == 0]
            Bs_tr = np.array([r["B"] for r in tr], float)
            al_tr = np.array([r["alpha"] for r in tr], float)
            y_tr = np.array([r["lnT"] for r in tr], float)
            sol_s = least_squares(
                lambda p: np.log(np.exp(p[0]) * Bs_tr + np.exp(p[1]) / al_tr) - y_tr,
                [math.log(500.0), math.log(5000.0)],
                bounds=([-5.0, -5.0], [20.0, 20.0]),
            )
            sol_b = least_squares(
                lambda p: np.log(np.exp(p[0]) + np.exp(p[1]) / al_tr) - y_tr,
                [math.log(20000.0), math.log(5000.0)],
                bounds=([-5.0, -5.0], [20.0, 20.0]),
            )
            X_tr = np.column_stack([np.ones(len(tr)), np.log(Bs_tr), -np.log(al_tr)])
            beta_pw, *_ = np.linalg.lstsq(X_tr, y_tr, rcond=None)
            y_te = np.array([r["lnT"] for r in te], float)
            rm_s = float(np.sqrt(np.mean((y_te - np.array([math.log(math.exp(sol_s.x[0]) * r["B"] + math.exp(sol_s.x[1]) / r["alpha"]) for r in te])) ** 2)))
            rm_b = float(np.sqrt(np.mean((y_te - np.array([math.log(math.exp(sol_b.x[0]) + math.exp(sol_b.x[1]) / r["alpha"]) for r in te])) ** 2)))
            X_te = np.column_stack([np.ones(len(te)), [math.log(r["B"]) for r in te], [-math.log(r["alpha"]) for r in te]])
            rm_pw = float(np.sqrt(np.mean((y_te - X_te @ beta_pw) ** 2)))
            out[f"{split_name}_{arm}_rmse_step"] = rm_s
            out[f"{split_name}_{arm}_rmse_blind"] = rm_b
            out[f"{split_name}_{arm}_rmse_2d_powerlaw"] = rm_pw
            out[f"{split_name}_{arm}_cut_vs_blind"] = (rm_b - rm_s) / rm_b
            out[f"{split_name}_{arm}_cut_vs_2d_powerlaw"] = (rm_pw - rm_s) / rm_pw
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


def indep_gates(point: dict, ci95: dict, per_seed: dict, hp: dict, seeds: list[int]) -> dict[str, str]:
    g1 = point["e_B_tobit"] > 0.20 and ci95["e_B_tobit"][0] > 0.0 and all(per_seed[str(s)]["e_B_tobit"] > 0.0 for s in seeds) and hp["G1_step_floor_eB"] < 0.05
    g2 = 0.0 < point["e_alpha_masked_B128_tobit"] < 0.80 and ci95["e_alpha_masked_B128_tobit"][0] > 0.0 and ci95["e_alpha_masked_B128_tobit"][1] < 0.85 and hp["G2_masked_B128_sublinear"] < 0.05
    g3 = point["delta_B_masked_tobit"] >= 0.10 and ci95["delta_B_masked_tobit"][0] > 0.0 and hp["G3_small_batch_amplification"] < 0.05
    g4a = point["extrap_B128_masked_cut_vs_blind"] >= 0.25 and ci95["extrap_B128_masked_cut_vs_blind"][0] > 0.0 and all(per_seed[str(s)]["extrap_B128_masked_cut_vs_blind"] > 0.0 for s in seeds) and hp["G4a_extrap_B128_vs_blind"] < 0.05
    g4b = point["extrap_B128_masked_cut_vs_2d_powerlaw"] >= 0.15 and ci95["extrap_B128_masked_cut_vs_2d_powerlaw"][0] > 0.0 and all(per_seed[str(s)]["extrap_B128_masked_cut_vs_2d_powerlaw"] > 0.0 for s in seeds) and hp["G4b_extrap_B128_vs_2d_powerlaw"] < 0.05
    g5 = point["diff_text_minus_masked_tobit"] > 0.05 and ci95["diff_text_minus_masked_tobit"][0] > 0.0 and hp["G5_active_text_interference"] < 0.05
    return {
        "G1_step_floor_eB": "SUPPORTED" if g1 else "NOT_ESTABLISHED",
        "G2_masked_B128_sublinear": "SUPPORTED" if g2 else "NOT_ESTABLISHED",
        "G3_small_batch_amplification": "SUPPORTED" if g3 else "NOT_ESTABLISHED",
        "G4a_extrap_B128_vs_blind": "SUPPORTED" if g4a else "NOT_ESTABLISHED",
        "G4b_extrap_B128_vs_2d_powerlaw": "SUPPORTED" if g4b else "NOT_ESTABLISHED",
        "G5_active_text_interference": "SUPPORTED" if g5 else "NOT_ESTABLISHED",
    }


def indep_verify(s41: dict) -> None:
    for tag, (seeds, delta, rseed) in CFG.items():
        meta = json.loads((RAW / f"data_meta_{tag}.json").read_text())
        assert meta["overlap_train_cal"] == 0 and meta["overlap_train_heldout"] == 0 and meta["overlap_cal_heldout"] == 0
        csvs = sorted(RAW.glob(f"run_{tag}_s*.csv"))
        assert len(csvs) == 105
        recs = []
        for f in csvs:
            rows = list(csv.DictReader(f.open()))
            assert int(rows[-1]["tokens"]) == int(T_CAP), f"Early-stopped run: {f.name}"
            lnT, cens = indep_crossing(rows, delta)
            r0 = rows[0]
            recs.append({"seed": int(r0["seed"]), "B": int(r0["B"]), "arm": r0["arm"], "alpha": float(r0["alpha"]), "lnT": lnT, "cens": cens})

        prim = s41["models"][tag]["primary"]
        assert prim["n_runs"] == 105 and prim["n_censored"] == sum(r["cens"] for r in recs)

        # 1. Independently recompute primary point estimates and per-seed estimates
        pt = indep_stats(recs)
        for k, v in pt.items():
            assert abs(v - prim["point"][k]) < 1e-8, f"Point mismatch {tag}.{k}: {v} vs {prim['point'][k]}"

        by_seed = {s: [r for r in recs if r["seed"] == s] for s in seeds}
        per_seed = {str(s): indep_stats(by_seed[s]) for s in seeds}
        for s in seeds:
            for k, v in per_seed[str(s)].items():
                assert abs(v - prim["per_seed"][str(s)][k]) < 1e-8, f"Per-seed mismatch {tag}.{s}.{k}"

        # 2. Independently recompute exact 20,000-draw 5-seed block bootstrap CIs & raw tail-count p-values
        rng = np.random.default_rng(rseed)
        idx = rng.integers(0, len(seeds), size=(BOOT_DRAWS, len(seeds)))
        boot = defaultdict(list)
        cache: dict[tuple[int, ...], dict[str, float]] = {}
        for row in idx:
            key = tuple(sorted(int(i) for i in row))
            if key not in cache:
                samp = []
                for i in key:
                    samp.extend(by_seed[seeds[i]])
                cache[key] = indep_stats(samp)
            st = cache[key]
            for k, v in st.items():
                boot[k].append(v)

        ci_check_keys = [
            "e_B_tobit",
            "e_alpha_masked_B128_tobit",
            "delta_B_masked_tobit",
            "extrap_B128_masked_cut_vs_blind",
            "extrap_B128_masked_cut_vs_2d_powerlaw",
            "diff_text_minus_masked_tobit",
            "interp_B32_masked_cut_vs_blind",
            "interp_B32_masked_cut_vs_2d_powerlaw",
        ]
        for k in ci_check_keys:
            lo, hi = float(np.nanpercentile(boot[k], 2.5)), float(np.nanpercentile(boot[k], 97.5))
            got_lo, got_hi = prim["ci95"][k]
            assert abs(lo - got_lo) < 1e-8 and abs(hi - got_hi) < 1e-8, f"CI95 mismatch {tag}.{k}: [{lo},{hi}] vs [{got_lo},{got_hi}]"

        def ps_p(vals: list[float], fn) -> float:
            return float((1 + sum(1 for x in vals if math.isnan(x) or fn(x))) / (1 + len(vals)))

        raw_p = {
            "G1_step_floor_eB": ps_p(boot["e_B_tobit"], lambda x: x <= 0.0),
            "G2_masked_B128_sublinear": ps_p(boot["e_alpha_masked_B128_tobit"], lambda x: x <= 0.0 or x >= 0.85),
            "G3_small_batch_amplification": ps_p(boot["delta_B_masked_tobit"], lambda x: x <= 0.0),
            "G4a_extrap_B128_vs_blind": ps_p(boot["extrap_B128_masked_cut_vs_blind"], lambda x: x <= 0.0),
            "G4b_extrap_B128_vs_2d_powerlaw": ps_p(boot["extrap_B128_masked_cut_vs_2d_powerlaw"], lambda x: x <= 0.0),
            "G5_active_text_interference": ps_p(boot["diff_text_minus_masked_tobit"], lambda x: x <= 0.0),
        }
        hp = indep_holm(raw_p)
        assert set(prim["raw_p_boot"].keys()) == set(raw_p.keys()) and set(prim["holm_p_boot"].keys()) == set(hp.keys())
        for k in raw_p:
            assert abs(raw_p[k] - prim["raw_p_boot"][k]) < 1e-12, f"raw_p mismatch {tag}.{k}"
            assert abs(hp[k] - prim["holm_p_boot"][k]) < 1e-12, f"holm_p mismatch {tag}.{k}"

        # 3. Independently verify every gate verdict against recomputed point, ci95, per_seed, and exact Holm p-values
        want_gates = indep_gates(pt, prim["ci95"], per_seed, hp, seeds)
        got_gates = s41["models"][tag]["gates"]
        assert got_gates == want_gates, f"Gate mismatch {tag}: {got_gates} vs {want_gates}"


def verify_results_md(s41: dict) -> None:
    md_path = HERE / "results.md"
    assert md_path.exists(), "results.md missing"
    txt = md_path.read_text()
    q3 = s41["models"]["qwen3_06b"]["primary"]["point"]
    sm = s41["models"]["smollm2_360m"]["primary"]["point"]
    required_snippets = [
        f"{q3['e_B_tobit']:.3f}",
        f"{sm['e_B_tobit']:.3f}",
        f"{q3['e_alpha_masked_B128_tobit']:.3f}",
        f"{sm['e_alpha_masked_B128_tobit']:.3f}",
        f"+{q3['delta_B_masked_tobit']:.3f}",
        f"+{sm['delta_B_masked_tobit']:.3f}",
        f"+{100.0 * q3['extrap_B128_masked_cut_vs_blind']:.1f}%",
        f"+{100.0 * sm['extrap_B128_masked_cut_vs_blind']:.1f}%",
        f"+{100.0 * q3['extrap_B128_masked_cut_vs_2d_powerlaw']:.1f}%",
        f"{100.0 * sm['extrap_B128_masked_cut_vs_2d_powerlaw']:.1f}%",
        f"{100.0 * sm['interp_B32_masked_cut_vs_blind']:.1f}%",
        f"+{q3['diff_text_minus_masked_tobit']:.3f}",
        f"+{sm['diff_text_minus_masked_tobit']:.3f}",
        "14,015",
    ]
    for snip in required_snippets:
        assert snip in txt, f"results.md missing verified number: {snip}"


def main() -> None:
    s41 = json.loads((HERE / "summary41.json").read_text())
    indep_verify(s41)
    verify_results_md(s41)
    mf_path = HERE / "ARTIFACT_SHA256.json"
    assert mf_path.exists(), "ARTIFACT_SHA256.json missing"
    mf = json.loads(mf_path.read_text())
    for rel, want in mf.items():
        fp = HERE / rel
        assert fp.exists(), f"Missing pinned file: {rel}"
        assert hashlib.sha256(fp.read_bytes()).hexdigest() == want, f"SHA mismatch on {rel}"
    print(f"SHA-256 manifest verified: {len(mf)}/{len(mf)} files match")
    print("VERIFY41 PASS (standalone: 210/210 zero-early-stopping CSVs, zero-overlap MMLU metadata, exact log-linear crossings, Tobit slopes, 20,000-draw 5-seed bootstrap CI95, exact Holm-Bonferroni step-down, all 12 gate verdicts, and results.md cells verified)")


if __name__ == "__main__":
    main()
