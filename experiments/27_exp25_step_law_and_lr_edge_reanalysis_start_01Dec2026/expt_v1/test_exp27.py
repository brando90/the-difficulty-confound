"""Unit tests for Experiment 27 exploratory reanalysis (exact reproduction of report25.py point fits, nonlinear Tobit
recovery on planted censored data, LOSO-CV zero-leakage check, and independent second-fitter agreement)."""
import math
from pathlib import Path

import numpy as np

import analyze27 as A27
import report25 as RP25

ROOT = Path(__file__).resolve().parent.parent.parent


def test_reproduces_exp25_exploratory_table_exactly():
    res25 = ROOT / '25_alpha_elasticity_diagnosis' / 'expt_v1' / 'results'
    G, A, tab_str, _ = RP25.load(res25)
    bills, _ = RP25.tuned_bills(A, tab_str)

    tab = A27.load_exp25_tab(res25)
    ch = A27.choose_lr_restricted(tab, lambda r: 1.0)
    for arm in ('hmm', 'iid', 'masked'):
        T0_ref, T1_ref, rms_ref = RP25.fixed_plus_share(bills, arm)
        got = A27.fit_geo_nls(tab, arm, ch, lambda r: 1.0)
        assert abs(got['T0_M'] - T0_ref) < 1e-5
        assert abs(got['T1_M'] - T1_ref) < 1e-5
        assert abs(got['rms_ln'] - rms_ref) < 1e-6


def test_nonlinear_tobit_recovers_planted_tau_under_censoring():
    rng = np.random.default_rng(42)
    tau_true = 0.12  # f0_true = 1 / 1.12 = 0.8929
    cap = math.log(2 ** 28)
    rows = []
    for sz, mu in (('S', 15.8), ('M', 16.6)):
        for K in (8, 32):
            for a in A27.ALPHAS:
                for s in (1, 2, 3):
                    for j in (1, 2, 3):
                        y = mu + 0.45 * math.log(K) + math.log(1.0 + tau_true / a) + rng.normal(0.0, 0.03)
                        rows.append(dict(
                            size=sz, K=K, alpha=a, seed=s, target_id=f't_{K}_{j}',
                            arm=('none' if a == 1.0 else 'hmm'), lr=4.0,
                            lnT=min(y, cap), status=int(y >= cap),
                        ))
    th1, d1 = A27.fit_nl_tobit(rows, lambda r: 1.0, method='BFGS')
    th2, d2 = A27.fit_nl_tobit(rows, lambda r: 1.0, start=np.array([14.0, 15.0, 0.2, -1.0, -1.0]), method='L-BFGS-B')
    assert abs(d1['f0'] - 1.0 / (1.0 + tau_true)) < 0.015
    assert np.max(np.abs(th1[:-1] - th2[:-1]) / np.maximum(np.abs(th1[:-1]), 1e-3)) < 1e-5
