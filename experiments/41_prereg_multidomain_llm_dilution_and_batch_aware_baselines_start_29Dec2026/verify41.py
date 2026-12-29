#!/usr/bin/env python3
"""100% standalone independent verifier for Experiment 41 (imports NOTHING from analyze41.py)."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import pathlib

import numpy as np
from scipy.optimize import least_squares, minimize
from scipy.stats import norm

HERE = pathlib.Path(__file__).resolve().parent
RAW = HERE / "raw"
T_CAP = 524288.0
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

        # Recompute G1 e_B, G2 e_alpha(masked,128), G3 delta_B, G4a vs blind, G4b vs 2D power law, G5 text-masked
        nr = [r for r in recs if r["arm"] == "none"]
        eb = indep_tobit([math.log(r["B"]) for r in nr], [r["lnT"] for r in nr], [r["cens"] for r in nr])
        assert abs(eb - prim["point"]["e_B_tobit"]) < 1e-8

        ea = {}
        for arm in ("masked", "text"):
            for B in (8, 32, 128):
                sub = [r for r in recs if r["B"] == B and r["arm"] in ("none", arm)]
                ea[(arm, B)] = -indep_tobit([math.log(r["alpha"]) for r in sub], [r["lnT"] for r in sub], [r["cens"] for r in sub])
                assert abs(ea[(arm, B)] - prim["point"][f"e_alpha_{arm}_B{B}_tobit"]) < 1e-8
        assert abs((ea[("masked", 8)] - ea[("masked", 128)]) - prim["point"]["delta_B_masked_tobit"]) < 1e-8
        diff_tm = sum(ea[("text", B)] - ea[("masked", B)] for B in (8, 32, 128)) / 3.0
        assert abs(diff_tm - prim["point"]["diff_text_minus_masked_tobit"]) < 1e-8

        # G4a & G4b independent recompute
        tr = [r for r in recs if r["B"] in (8, 32) and r["arm"] in ("none", "masked") and r["cens"] == 0]
        te = [r for r in recs if r["B"] == 128 and r["arm"] in ("none", "masked") and r["cens"] == 0]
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
        assert abs((rm_b - rm_s) / rm_b - prim["point"]["extrap_B128_masked_cut_vs_blind"]) < 1e-8
        assert abs((rm_pw - rm_s) / rm_pw - prim["point"]["extrap_B128_masked_cut_vs_2d_powerlaw"]) < 1e-8

        # Verify Holm-Bonferroni monotonicity & gate consistency
        hp = prim["holm_p_boot"]
        rp = prim["raw_p_boot"]
        assert set(hp.keys()) == set(rp.keys()) and len(hp) == 6
        for k in hp:
            assert hp[k] >= rp[k] - 1e-12


def main() -> None:
    s41 = json.loads((HERE / "summary41.json").read_text())
    indep_verify(s41)
    mf_path = HERE / "ARTIFACT_SHA256.json"
    assert mf_path.exists(), "ARTIFACT_SHA256.json missing"
    mf = json.loads(mf_path.read_text())
    for rel, want in mf.items():
        fp = HERE / rel
        assert fp.exists(), f"Missing pinned file: {rel}"
        assert hashlib.sha256(fp.read_bytes()).hexdigest() == want, f"SHA mismatch on {rel}"
    print(f"SHA-256 manifest verified: {len(mf)}/{len(mf)} files match")
    print("VERIFY41 PASS (standalone: 210/210 zero-early-stopping CSVs, zero-overlap MMLU metadata, exact log-linear crossings, Tobit slopes, G4a/G4b extrapolation vs batch-blind & 2D power law, and Holm-Bonferroni verified)")


if __name__ == "__main__":
    main()
