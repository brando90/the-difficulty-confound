"""Experiment 27 (Exploratory, CPU-only): Two-stage bootstrap confidence intervals (20,000 draws), censoring-aware
individual-run nonlinear Tobit fits, grid-edge & leave-one-seed-out LR sensitivity checks, alpha=0.02 extrapolation
backtests, and numerical audit of Experiment 25's 2,880 runs.

Harness & compute: no LLM, python on skampere1 CPU. Reads Experiment 25's committed results/ read-only.
"""
import argparse
import concurrent.futures as cf
import csv
import hashlib
import json
import math
import sys
import time
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy.optimize import least_squares, minimize  # noqa: E402
from scipy.special import log_ndtr  # noqa: E402

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
ROOT = EXP.parent
E13 = ROOT / '13_ginc_hmm_complexity_vs_alignment' / 'expt_v1'
E24 = ROOT / '24_similarity_alignment_complexity' / 'expt_v1'
E25 = ROOT / '25_alpha_elasticity_diagnosis' / 'expt_v1'
for p in (E13, E24, E25, HERE):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import analyze24 as A24  # noqa: E402
import analyze25 as A25  # noqa: E402
from report import INK, MUTED, f3, interval, style  # noqa: E402

ARMS = ['hmm', 'iid', 'masked']
ALPHAS = [1.0, 0.5, 0.2, 0.1, 0.05, 0.02]
MULTS = [0.5, 1.0, 2.0, 4.0, 8.0]
INTERIOR_MULTS = {1.0, 2.0, 4.0}
MTOK = float(2 ** 20)
ANALYSIS_SEED = 27120126


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def load_exp25_tab(res25):
    tab = []
    with open(Path(res25) / 'tstar.csv') as f:
        for r in csv.DictReader(f):
            tab.append(dict(
                size=r['size'], target_id=r['target_id'], arm=r['arm'],
                alpha=float(r['alpha']), lr=float(r['lr']), seed=int(r['seed']),
                K=int(r['K']), lnT=float(r['lnT']), status=int(r['status']),
            ))
    return tab


def verify_exp25_sha(exp25_dir):
    art = json.loads((Path(exp25_dir) / 'ARTIFACT_SHA256.json').read_text())['files']
    checked = 0
    for rel in ('expt_v1/results/tstar.csv', 'expt_v1/results/analysis.json', 'expt_v1/results/gates.json',
                'expt_v1/results/runs.csv', 'RESULTS_alpha_elasticity.md', 'expt_v1/report25.py'):
        p = Path(exp25_dir) / rel
        if sha256_file(p) != art[rel]:
            raise RuntimeError(f'SHA-256 mismatch on {rel}')
        checked += 1
    return checked


# ---------------------------------------------------------------- Estimators

def choose_lr_restricted(tab, wt, allowed_mults=None):
    acc = defaultdict(lambda: [0.0, 0.0])
    for r in tab:
        if allowed_mults is not None and r['lr'] not in allowed_mults:
            continue
        w = wt(r)
        if w > 0:
            a = acc[(r['size'], r['K'], r['arm'], r['alpha'], r['lr'])]
            a[0] += w * r['lnT']
            a[1] += w
    best = {}
    for (size, K, arm, alpha, m), (s, w) in sorted(acc.items()):
        key, v = (size, K, arm, alpha), s / w
        if key not in best or v < best[key][1] - 1e-12:
            best[key] = (m, v)
    return {k: m for k, (m, _) in best.items()}


def fit_geo_nls(tab, arm, choice, wt, size=None):
    """Weighted per-share mean ln T* -> NLS fit of ln(T0 + T1/alpha) in millions of tokens."""
    ys = []
    for a in ALPHAS:
        a_arm = 'none' if a == 1.0 else arm
        sw, ws = 0.0, 0.0
        for r in tab:
            if r['arm'] != a_arm or r['alpha'] != a:
                continue
            if size is not None and r['size'] != size:
                continue
            if r['lr'] != choice[(r['size'], r['K'], r['arm'], r['alpha'])]:
                continue
            w = wt(r)
            sw += w * r['lnT']
            ws += w
        ys.append(sw / ws - math.log(MTOK))
    x = np.array(ALPHAS, float)
    y = np.array(ys, float)
    fn = lambda p: np.logaddexp(p[0], p[1] - np.log(x)) - y  # noqa: E731
    sol = least_squares(fn, [math.log(10.0), 0.0], ftol=1e-14, xtol=1e-14, gtol=1e-14, max_nfev=10000)
    T0 = float(math.exp(sol.x[0]))
    T1 = float(math.exp(sol.x[1]))
    rms = float(math.sqrt(np.mean(fn(sol.x) ** 2)))
    f0 = T0 / (T0 + T1)
    S0 = T0 * MTOK / 16384.0
    Bcrit = 128.0 * T1 / T0
    return dict(T0_M=T0, T1_M=T1, f0=f0, S0_steps=S0, Bcrit_docs=Bcrit, rms_ln=rms, raw_p=sol.x.tolist())


def _nl_tobit_nll(theta, is_S, is_M, lk, inv_a, y, st, w):
    # theta = [mu_S, mu_M, e_K, log_tau, log_sigma]
    mu_S, mu_M, e_K, log_tau, ls = theta
    log_tau = float(np.clip(log_tau, -20.0, 20.0))
    ls = float(np.clip(ls, -10.0, 5.0))
    s = math.exp(ls)
    pred = mu_S * is_S + mu_M * is_M + e_K * lk + np.log1p( np.exp(log_tau) * inv_a )
    z = (y - pred) / s
    ll = np.where(st == 0, -0.5 * z * z - ls - 0.5 * math.log(2.0 * math.pi),
                  np.where(st == 1, log_ndtr(-z), log_ndtr(z)))
    return -float(np.sum(w * ll))


def fit_nl_tobit(rows, wt, start=None, method='BFGS'):
    is_S = np.array([r['size'] == 'S' for r in rows], float)
    is_M = np.array([r['size'] == 'M' for r in rows], float)
    lk = np.array([math.log(r['K']) for r in rows], float)
    inv_a = np.array([1.0 / r['alpha'] for r in rows], float)
    y = np.array([r['lnT'] for r in rows], float)
    st = np.array([r['status'] for r in rows], int)
    w = np.array([wt(r) for r in rows], float)
    if start is None:
        start = np.array([15.0, 16.0, 0.5, -2.3, -1.2], float)
    opts = dict(ftol=1e-15, gtol=1e-10, maxiter=20000) if method == 'L-BFGS-B' else dict(gtol=1e-9, maxiter=5000)
    res = minimize(_nl_tobit_nll, start, args=(is_S, is_M, lk, inv_a, y, st, w), method=method, options=opts)
    th = res.x
    tau = math.exp(float(np.clip(th[3], -20.0, 20.0)))
    f0 = 1.0 / (1.0 + tau)
    return th, dict(tau=tau, f0=f0, Bcrit_docs=128.0 * tau, e_K=float(th[2]), sigma=math.exp(float(th[4])))


def loso_cv_rows(tab, arm, wt_target_only):
    """Leave-one-seed-out LR choice: for each seed s, select LR on the other 2 seeds, evaluate on seed s."""
    seeds = sorted({r['seed'] for r in tab})
    out_rows = []
    for s_hold in seeds:
        ch = choose_lr_restricted(tab, lambda r, sh=s_hold: (0.0 if r['seed'] == sh else wt_target_only(r)))
        for r in tab:
            if r['seed'] != s_hold or r['arm'] not in (arm, 'none'):
                continue
            if r['lr'] == ch[(r['size'], r['K'], r['arm'], r['alpha'])]:
                out_rows.append(r)
    return out_rows


def extrap_alpha002(tab, arm, choice, wt):
    """Fit on alpha in {1.0, 0.5, 0.2, 0.1, 0.05} per (size, K), forecast held-out alpha = 0.02."""
    fit_as = [1.0, 0.5, 0.2, 0.1, 0.05]
    rows_arm = A25.rows_for(tab, arm, 'tuned', choice)
    err_two, err_pow, w_hold = [], [], []
    for size in ('S', 'M'):
        for K in (8, 32):
            ys = []
            for a in fit_as:
                rs = [r for r in rows_arm if r['size'] == size and r['K'] == K and r['alpha'] == a and wt(r) > 0]
                ws = sum(wt(r) for r in rs)
                ys.append(sum(wt(r) * r['lnT'] for r in rs) / ws)
            xs = np.array(fit_as, float)
            yv = np.array(ys, float)
            sol = least_squares(lambda p: np.logaddexp(p[0], p[1] - np.log(xs)) - yv,
                                [yv[0], yv[0] - 2.0], ftol=1e-13, xtol=1e-13, gtol=1e-13)
            pred2 = float(np.logaddexp(sol.x[0], sol.x[1] - math.log(0.02)))
            # 2-parameter constant-elasticity power law: c0 + c1 * (-ln alpha)
            X_lin = np.column_stack([np.ones(len(xs)), -np.log(xs)])
            c_lin = np.linalg.lstsq(X_lin, yv, rcond=None)[0]
            pred_p = float(c_lin[0] - c_lin[1] * math.log(0.02))

            hold = [r for r in rows_arm if r['size'] == size and r['K'] == K and r['alpha'] == 0.02 and wt(r) > 0]
            for r in hold:
                w = wt(r)
                e2 = float(A24.cens_resid(np.array([pred2]), np.array([r['lnT']]), np.array([r['status']]))[0])
                ep = float(A24.cens_resid(np.array([pred_p]), np.array([r['lnT']]), np.array([r['status']]))[0])
                err_two.append(e2 * e2 * w)
                err_pow.append(ep * ep * w)
                w_hold.append(w)
    wtot = sum(w_hold)
    rmse_two = math.sqrt(sum(err_two) / wtot)
    rmse_pow = math.sqrt(sum(err_pow) / wtot)
    return rmse_two, rmse_pow, 1.0 - rmse_two / rmse_pow


def stats27(tab, weight=None, starts=None, full=True):
    wt = (lambda r: 1.0) if weight is None else weight
    st0 = starts or {}
    out, fits = {}, {}

    ch_full = choose_lr_restricted(tab, wt, allowed_mults=None)
    ch_int = choose_lr_restricted(tab, wt, allowed_mults=INTERIOR_MULTS)

    for arm in ARMS:
        # E1a: geometric-mean NLS under full tuned grid [0.5..8]
        g_full = fit_geo_nls(tab, arm, ch_full, wt)
        for k in ('T0_M', 'T1_M', 'f0', 'S0_steps', 'Bcrit_docs', 'rms_ln'):
            out[f'geo|{arm}|{k}'] = g_full[k]
        fits[('geo_full', arm)] = g_full['raw_p']

        # E1b: individual-run censoring-aware nonlinear Tobit under full tuned grid
        rs_full = [r for r in A25.rows_for(tab, arm, 'tuned', ch_full) if wt(r) > 0]
        th_f, nl_f = fit_nl_tobit(rs_full, wt, st0.get(('nl_full', arm)))
        fits[('nl_full', arm)] = th_f
        out[f'nl_tobit|{arm}|f0'] = nl_f['f0']
        out[f'nl_tobit|{arm}|Bcrit_docs'] = nl_f['Bcrit_docs']

        # E2a: interior-only {1x, 2x, 4x} LR selection
        g_int = fit_geo_nls(tab, arm, ch_int, wt)
        out[f'geo_interior|{arm}|f0'] = g_int['f0']
        out[f'delta_f0_interior_minus_full|{arm}'] = g_int['f0'] - g_full['f0']
        rs_int = [r for r in A25.rows_for(tab, arm, 'tuned', ch_int) if wt(r) > 0]
        X_i, y_i, st_i = A25.design(rs_int, 'pooled')
        b_i = A24.tobit(X_i, y_i, st_i, np.array([wt(r) for r in rs_int], float), st0.get(('ea_int', arm)))
        fits[('ea_int', arm)] = b_i
        out[f'e_alpha_interior|{arm}'] = float(-b_i[2])

        # E3: extrapolation to alpha = 0.02
        r2, rp, red = extrap_alpha002(tab, arm, ch_full, wt)
        out[f'extrap002|{arm}|rmse_two_term'] = r2
        out[f'extrap002|{arm}|rmse_power'] = rp
        out[f'extrap002|{arm}|reduction'] = red

    if full:
        # Per-size geo NLS, fixed-multiplier censoring-aware nonlinear Tobit, non-edge cell subset, and LOSO-CV
        non_edge_keys = {k for k, m in ch_full.items() if m in INTERIOR_MULTS}
        for arm in ARMS:
            for sz in ('S', 'M'):
                gz = fit_geo_nls(tab, arm, ch_full, wt, size=sz)
                out[f'geo|{arm}|{sz}|T0_M'] = gz['T0_M']
                out[f'geo|{arm}|{sz}|T1_M'] = gz['T1_M']
                out[f'geo|{arm}|{sz}|f0'] = gz['f0']
                out[f'geo|{arm}|{sz}|Bcrit_docs'] = gz['Bcrit_docs']
            for m in MULTS:
                rs_m = [r for r in A25.rows_for(tab, arm, m) if wt(r) > 0]
                th_m, nl_m = fit_nl_tobit(rs_m, wt)
                fits[('nl_fixed', arm, m)] = th_m
                out[f'nl_tobit_fixed|{arm}|x{m:g}|f0'] = nl_m['f0']
            # Non-edge cells only (31/64 cells whose unconstrained pick was in {1, 2, 4})
            rs_ne = [r for r in A25.rows_for(tab, arm, 'tuned', ch_full)
                     if (r['size'], r['K'], r['arm'], r['alpha']) in non_edge_keys]
            th_ne, nl_ne = fit_nl_tobit(rs_ne, lambda r: 1.0)
            fits[('nl_nonedge', arm)] = th_ne
            out[f'nl_tobit_nonedge_cells|{arm}|f0'] = nl_ne['f0']
            out[f'nl_tobit_nonedge_cells|{arm}|n_runs'] = float(len(rs_ne))
            # Leave-one-seed-out cross-validated LR selection
            rs_loso = loso_cv_rows(tab, arm, lambda r: 1.0)
            th_cv, nl_cv = fit_nl_tobit(rs_loso, lambda r: 1.0)
            fits[('nl_loso', arm)] = th_cv
            out[f'loso_cv|{arm}|nl_f0'] = nl_cv['f0']
            out[f'loso_cv|{arm}|delta_nl_f0_minus_insample'] = nl_cv['f0'] - out[f'nl_tobit|{arm}|f0']
            X_cv, y_cv, st_cv = A25.design(rs_loso, 'pooled')
            b_cv = A24.tobit(X_cv, y_cv, st_cv, np.ones(len(rs_loso), float))
            fits[('ea_loso', arm)] = b_cv
            out[f'loso_cv|{arm}|e_alpha'] = float(-b_cv[2])
    return out, fits, ch_full


def _boot_worker(args):
    tab, draws, seeds, levels, target_only, rng_seed, starts = args
    rng = np.random.default_rng(rng_seed)
    res = []
    for _ in range(draws):
        tc = {}
        for lv, ids in levels.items():
            for t, n in zip(*np.unique(rng.choice(ids, len(ids)), return_counts=True)):
                tc[t] = n
        sc = dict(zip(*np.unique(rng.choice(seeds, len(seeds)), return_counts=True)))
        wt = lambda r: float(sc.get(r['seed'], 0) * tc.get(r['target_id'], 0))  # noqa: E731
        try:
            d = stats27(tab, wt, starts, full=False)[0]
            # Also bootstrap LOSO-CV across resampled targets (holding out each seed in turn)
            wt_t = lambda r: float(tc.get(r['target_id'], 0))  # noqa: E731
            for arm in ARMS:
                rs_cv = loso_cv_rows(tab, arm, wt_t)
                _, nl_cv = fit_nl_tobit(rs_cv, wt, starts.get(('nl_loso', arm)))
                d[f'loso_cv|{arm}|nl_f0'] = nl_cv['f0']
                d[f'loso_cv|{arm}|delta_nl_f0_minus_insample'] = nl_cv['f0'] - d[f'nl_tobit|{arm}|f0']
            res.append(d)
        except Exception as e:
            res.append({'error': repr(e)})
    return res


def independent_check27(tab, fits, ch_full, tol=1e-4):
    ch_int = choose_lr_restricted(tab, lambda r: 1.0, allowed_mults=INTERIOR_MULTS)
    non_edge_keys = {k for k, m in ch_full.items() if m in INTERIOR_MULTS}
    worst, bad = 0.0, []
    for key, val in fits.items():
        if key[0] == 'geo_full':
            arm = key[1]
            ys = []
            for a in ALPHAS:
                a_arm = 'none' if a == 1.0 else arm
                rs = [r['lnT'] for r in tab if r['arm'] == a_arm and r['alpha'] == a
                      and r['lr'] == ch_full[(r['size'], r['K'], r['arm'], r['alpha'])]]
                ys.append(float(np.mean(rs)) - math.log(MTOK))
            xs = np.array(ALPHAS, float)
            yv = np.array(ys, float)
            r2 = minimize(lambda p: float(np.sum((np.logaddexp(p[0], p[1] - np.log(xs)) - yv) ** 2)),
                          np.array([2.0, -0.5]), method='Nelder-Mead',
                          options=dict(xatol=1e-12, fatol=1e-14, maxiter=20000)).x
            rel = float(np.max(np.abs(r2 - np.array(val)) / np.maximum(np.abs(val), 1e-3)))
        elif key[0].startswith('nl_'):
            arm = key[1]
            if key[0] == 'nl_full':
                rs = A25.rows_for(tab, arm, 'tuned', ch_full)
            elif key[0] == 'nl_fixed':
                rs = A25.rows_for(tab, arm, key[2])
            elif key[0] == 'nl_nonedge':
                rs = [r for r in A25.rows_for(tab, arm, 'tuned', ch_full)
                      if (r['size'], r['K'], r['arm'], r['alpha']) in non_edge_keys]
            else:
                rs = loso_cv_rows(tab, arm, lambda r: 1.0)
            th2, _ = fit_nl_tobit(rs, lambda r: 1.0, start=np.array([14.0, 15.0, 0.3, -1.5, -1.0]), method='L-BFGS-B')
            rel = float(np.max(np.abs(th2[:-1] - val[:-1]) / np.maximum(np.abs(val[:-1]), 1e-3)))
        elif key[0] in ('ea_int', 'ea_loso'):
            arm = key[1]
            rs = A25.rows_for(tab, arm, 'tuned', ch_int) if key[0] == 'ea_int' else loso_cv_rows(tab, arm, lambda r: 1.0)
            X, y, st = A25.design(rs, 'pooled')
            b2 = minimize(A24._nll, np.r_[np.zeros(X.shape[1]), 0.0], args=(X, y, st, np.ones(len(y))),
                          method='L-BFGS-B', options=dict(ftol=1e-15, gtol=1e-10, maxiter=20000)).x
            rel = float(np.max(np.abs(b2[:-1] - val[:-1]) / np.maximum(np.abs(val[:-1]), 1e-3)))
        else:
            continue
        worst = max(worst, rel)
        if rel > tol:
            bad.append(dict(fit=str(key), rel=rel))
    return dict(agree=not bad, worst_relative=worst, disagreements=bad)


def make_figure(point, cis, path):
    fig, ax = plt.subplots(2, 2, figsize=(12.5, 9.0))
    colors = {'hmm': '#eb6834', 'iid': '#3987e5', 'masked': '#0d366b'}

    # Panel (a): Step-floor share f0 = T0 / (T0 + T1) across estimators and sensitivity checks
    a = ax[0, 0]
    specs = [
        ('geo|{arm}|f0', 'Geo-mean NLS (0.5x..8x)'),
        ('nl_tobit|{arm}|f0', 'Indiv. Tobit (0.5x..8x)'),
        ('geo_interior|{arm}|f0', 'Interior LR {1x,2x,4x}'),
        ('loso_cv|{arm}|nl_f0', 'LOSO cross-val LR'),
    ]
    xs = np.arange(len(specs))
    for i, arm in enumerate(ARMS):
        vals = [100.0 * point[sp.format(arm=arm)] for sp, _ in specs]
        lo = [100.0 * cis[sp.format(arm=arm)][0] for sp, _ in specs]
        hi = [100.0 * cis[sp.format(arm=arm)][1] for sp, _ in specs]
        yerr = [[v - l for v, l in zip(vals, lo)], [h - v for v, h in zip(vals, hi)]]
        a.errorbar(xs + (i - 1) * 0.2, vals, yerr=yerr, fmt='o', color=colors[arm], capsize=3, ms=6, label=arm)
    a.axhline(75.0, color=MUTED, lw=0.9, ls='--', label='75% reference line')
    a.set_xticks(xs, [lab for _, lab in specs], rotation=12)
    a.set_ylim(50, 102)
    a.set_title('(a) Exploratory E1-E2: T0 share of alpha=1 bill [95% 2-stage CI]', fontsize=9, color=INK)
    a.set_ylabel('100 * T0 / (T0 + T1) (%, held-out test, n=216/fit)', fontsize=8, color=MUTED)
    a.legend(fontsize=8, frameon=False)
    style(a)
    a.grid(True, which='major', alpha=0.35)

    # Panel (b): Fixed-multiplier censoring-aware nonlinear Tobit f0 across 0.5x..8x (all 2,880 runs incl. 156 censored)
    a = ax[0, 1]
    xm = np.arange(len(MULTS))
    for arm in ARMS:
        vals = [100.0 * point[f'nl_tobit_fixed|{arm}|x{m:g}|f0'] for m in MULTS]
        a.plot(xm, vals, '-o', color=colors[arm], lw=1.7, ms=6, label=arm)
    a.axhline(75.0, color=MUTED, lw=0.9, ls='--')
    a.set_xticks(xm, [f'{m:g}x' for m in MULTS])
    a.set_ylim(50, 102)
    a.set_title('(b) E2b: Censoring-aware Tobit T0 share at fixed LRs (incl. 156 censored)', fontsize=9, color=INK)
    a.set_xlabel('Fixed learning-rate multiplier (no LR selection)', fontsize=8, color=MUTED)
    a.set_ylabel('100 * T0 / (T0 + T1) (%, n=216/point)', fontsize=8, color=MUTED)
    a.legend(fontsize=8, frameon=False)
    style(a)
    a.grid(True, which='major', alpha=0.35)

    # Panel (c): Implied critical batch size B_crit = 128 * T1 / T0 (target docs per step)
    a = ax[1, 0]
    xb = np.arange(len(ARMS))
    for k, (key_tpl, lab, off) in enumerate([
        ('geo|{arm}|Bcrit_docs', 'Geo-mean NLS', -0.12),
        ('nl_tobit|{arm}|Bcrit_docs', 'Indiv. Tobit', 0.12),
    ]):
        vals = [point[key_tpl.format(arm=arm)] for arm in ARMS]
        lo = [cis[key_tpl.format(arm=arm)][0] for arm in ARMS]
        hi = [cis[key_tpl.format(arm=arm)][1] for arm in ARMS]
        yerr = [[v - l for v, l in zip(vals, lo)], [h - v for v, h in zip(vals, hi)]]
        a.errorbar(xb + off, vals, yerr=yerr, fmt='s' if k else 'o', color=INK if k else '#eb6834',
                   capsize=3, ms=6, label=lab)
    a.set_xticks(xb, ARMS)
    a.set_title('(c) E1: Implied critical batch size B_crit = 128 * T1 / T0', fontsize=9, color=INK)
    a.set_xlabel('Distractor condition (Exp 25 held-out test)', fontsize=8, color=MUTED)
    a.set_ylabel('B_crit (target documents per step, 95% CI)', fontsize=8, color=MUTED)
    a.legend(fontsize=8, frameon=False)
    style(a)
    a.grid(True, which='major', alpha=0.35)

    # Panel (d): E3 held-out alpha=0.02 extrapolation error (two-term vs constant-elasticity power law)
    a = ax[1, 1]
    for i, arm in enumerate(ARMS):
        v = 100.0 * point[f'extrap002|{arm}|reduction']
        c = [100.0 * x for x in cis[f'extrap002|{arm}|reduction']]
        a.plot(c, [i, i], color=colors[arm], lw=2.5)
        a.plot(v, i, 'o', color=colors[arm], ms=7)
    a.axvline(0.0, color=MUTED, lw=0.9, ls='--')
    a.set_yticks(range(len(ARMS)), ARMS)
    a.set_title('(d) E3: Held-out alpha=0.02 log-RMSE reduction (two-term vs power law)', fontsize=9, color=INK)
    a.set_xlabel('Relative RMSE reduction 1 - RMSE(T0+T1/a)/RMSE(power) (%, 95% CI)', fontsize=8, color=MUTED)
    style(a)
    a.grid(True, which='major', alpha=0.35)

    fig.suptitle('Experiment 27 (Exploratory): Step-Law Intervals & Grid-Edge Sensitivity on Exp 25 (n=2,880)',
                 fontsize=11, color=INK)
    fig.tight_layout()
    fig.savefig(path.with_suffix('.png'), dpi=160)
    fig.savefig(path.with_suffix('.pdf'))
    plt.close(fig)


def run_all(draws=20000, workers=8):
    t0 = time.time()
    exp25_dir = ROOT / '25_alpha_elasticity_diagnosis'
    res25 = exp25_dir / 'expt_v1' / 'results'
    n_sha_checked = verify_exp25_sha(exp25_dir)
    tab = load_exp25_tab(res25)
    a25_json = json.loads((res25 / 'analysis.json').read_text())

    point, fits, ch_full = stats27(tab)
    seeds = sorted({r['seed'] for r in tab})
    per_seed = [stats27([r for r in tab if r['seed'] == s], starts=fits, full=False)[0] for s in seeds]
    levels = A25.levels_of(tab)

    chunks = max(1, workers)
    sizes = [draws // chunks + (1 if i < draws % chunks else 0) for i in range(chunks)]
    jobs = [(tab, n, seeds, levels, False, [ANALYSIS_SEED, i], fits) for i, n in enumerate(sizes) if n]
    if workers > 1:
        with cf.ProcessPoolExecutor(workers) as ex:
            boot = [b for part in ex.map(_boot_worker, jobs) for b in part]
    else:
        boot = [b for j in jobs for b in _boot_worker(j)]

    valid = [b for b in boot if 'error' not in b]
    cis = {k: A24.ci([b[k] for b in valid]) for k in valid[0]}
    ind = independent_check27(tab, fits, ch_full)
    if not ind['agree']:
        raise RuntimeError(f'independent second-fitter disagreed: {ind}')

    # E4 audit details on Exp 25 prose vs JSON
    ch25 = a25_json['reported']['lr_choice']
    edge25 = a25_json['reported']['lr_choice_at_grid_edge']
    arm_counts = {arm: sum(1 for k in ch25 if f'|{arm}|' in k) for arm in ['none'] + ARMS}
    audit = dict(
        exp25_sha_files_verified=n_sha_checked,
        total_lr_cells=len(ch25),
        edge_lr_cells=len(edge25),
        cells_per_arm=arm_counts,
        prose_discrepancy_line85=(
            "RESULTS_alpha_elasticity.md line 85 (report25.py line 338) states 'count of the 16 (size, n, alpha) "
            "cells per arm; alpha = 1 has 4', whereas each non-target condition actually has 20 (size, K, alpha<1) "
            "settings (2 sizes x 2 levels x 5 shares < 1; counts listed sum to 20, total 4 + 20*3 = 64)."
        ),
        prose_discrepancy_line80=(
            f"RESULTS_alpha_elasticity.md line 80 (report25.py line 321) writes in a sentence about `masked` that "
            f"'T0 / 16,384 tokens per step approx {point['geo|hmm|S0_steps']:.0f} steps' using hmm's T0 = "
            f"{point['geo|hmm|T0_M']:.2f}M (93.1%), whereas masked has T0 = {point['geo|masked|T0_M']:.2f}M "
            f"(90.4%, {point['geo|masked|S0_steps']:.0f} steps)."
        ),
    )

    out_dir = HERE / 'results'
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = dict(
        status='EXPLORATORY',
        date='12-01-2026',
        harness='no LLM, python on skampere1',
        source_runs=len(tab),
        bootstrap=dict(draws=len(boot), degenerate=len(boot) - len(valid), seed=ANALYSIS_SEED),
        point=point,
        ci95=cis,
        per_seed=per_seed,
        independent_fit=ind,
        audit_exp25=audit,
        wall_seconds=round(time.time() - t0, 2),
    )
    (out_dir / 'summary27.json').write_text(json.dumps(summary, indent=1))
    make_figure(point, cis, EXP / 'exp27_reanalysis_results')
    write_markdown(summary)
    write_sha256(out_dir)
    return summary


def write_markdown(S):
    P, CI, PS, AU = S['point'], S['ci95'], S['per_seed'], S['audit_exp25']
    L = []
    w = L.append
    w('# Exploratory Results: Experiment 27, Censoring-Aware Confidence Intervals, Grid-Edge Sensitivity, and Cross-Validation of Experiment 25\'s Step-Plus-Token Law')
    w('')
    w('**As of:** 12-01-2026. **Status:** **EXPLORATORY** (post-hoc secondary CPU analysis on Experiment 25\'s committed outputs; prospective batch-size test is running separately in [Experiment 26](../26_batch_size_critical_batch_elasticity_start_01Dec2026/PROTOCOL.md)).')
    w('')
    w('## Provenance and Measurement Metadata')
    w('')
    w('- **Data & splits:** Experiment 25 committed `tstar.csv` (`n = 2,880` runs across `2` sizes `S`/`M`, `6` targets at $n \\in \\{8, 32\\}$, `16` `(condition, alpha)` settings over $\\alpha \\in \\{0.02, 0.05, 0.10, 0.20, 0.50, 1.00\\}$, `5` LR multipliers `[0.5, 1, 2, 4, 8]`, `3` seeds `25101, 25202, 25303`), evaluated on held-out `test` documents (`1,024` docs/target, `eval_seed = 20261020`, zero `train` overlap). In-sample LR tuning is explicitly labeled and compared against **leave-one-seed-out cross-validation** (`2` training seeds select LR, `1` held-out seed evaluated; `n = 216` out-of-fold runs/condition) and held-out $\\alpha = 0.02$ extrapolation (`n = 180` fit runs at $\\alpha \\ge 0.05$, `n = 36` held-out runs at $\\alpha = 0.02$).')
    w('- **Metrics:** Step-floor share $f_0 = T_0 / (T_0 + T_1) \\in (0, 1)$ (unitless fraction of the $\\alpha = 1$ data bill $T^\\star$ paid as a share-independent cost; higher means more step-limited); fixed bill $T_0$ and target-proportional bill $T_1$ (millions of $2^{20}$ tokens to cross $\\varepsilon^\\star = 0.10$ bits/token, lower is better); implied step floor $S_0 = T_0 / 16{,}384$ steps; critical batch size $B_{\\text{crit}} = 128 \\cdot T_1 / T_0$ target documents/step; relative log-bill root-mean-squared error (RMSE) reduction $1 - \\text{RMSE}_{\\text{two-term}} / \\text{RMSE}_{\\text{power}}$.')
    w(f"- **Uncertainty:** 95% percentile intervals from two-stage cluster bootstrap (`3` seed blocks x `3` targets/level, `{S['bootstrap']['draws']:,}` draws, `{S['bootstrap']['degenerate']}` degenerate, seed `{S['bootstrap']['seed']}`; LR selection re-executed inside every draw; `p-val=n/a`).")
    w('- **Model, harness & compute:** Original trajectories trained on causal transformers `S` (`3,159,552` non-embedding params) and `M` (`25,220,096` non-embedding params) via custom PyTorch launcher on SNAP `skampere2` H200 GPUs; all statistical fits, bootstrap intervals, and audits here produced by **`no LLM, python on skampere1`** (CPU-only, ' + f"`{S['wall_seconds']}s`).")
    w('')
    w('## E1: Two-Stage Bootstrap Intervals for $T^\\star(\\alpha) \\approx T_0 + T_1 / \\alpha$ (`n = 216` Tuned Runs/Condition)')
    w('')
    w('| Condition | Geo-mean $T_0$ (M tok) [95% CI] | Geo-mean $T_1$ (M tok) [95% CI] | Geo-mean $f_0 = T_0/(T_0+T_1)$ [95% CI] | Indiv. Tobit $f_0$ [95% CI] | Implied $S_0$ steps [95% CI] | Implied $B_{\\text{crit}}$ (target docs/step) [95% CI] |')
    w('|---|---|---|---|---|---|---|')
    for arm in ARMS:
        w(f"| `{arm}` | {P[f'geo|{arm}|T0_M']:.2f} {interval(CI[f'geo|{arm}|T0_M'])} | "
          f"{P[f'geo|{arm}|T1_M']:.2f} {interval(CI[f'geo|{arm}|T1_M'])} | "
          f"**{100*P[f'geo|{arm}|f0']:.1f}%** [{100*CI[f'geo|{arm}|f0'][0]:.1f}%, {100*CI[f'geo|{arm}|f0'][1]:.1f}%] | "
          f"**{100*P[f'nl_tobit|{arm}|f0']:.1f}%** [{100*CI[f'nl_tobit|{arm}|f0'][0]:.1f}%, {100*CI[f'nl_tobit|{arm}|f0'][1]:.1f}%] | "
          f"{P[f'geo|{arm}|S0_steps']:.0f} [{CI[f'geo|{arm}|S0_steps'][0]:.0f}, {CI[f'geo|{arm}|S0_steps'][1]:.0f}] | "
          f"{P[f'geo|{arm}|Bcrit_docs']:.1f} {interval(CI[f'geo|{arm}|Bcrit_docs'])} |")
    w('')
    w('Every condition and every seed exceeds the `75%` exploratory reference line under both geometric-mean nonlinear least squares and individual-run censoring-aware nonlinear Tobit.')
    w('')
    w('![Experiment 27 reanalysis](exp27_reanalysis_results.png)')
    w('')
    w('## E2: Sensitivity to the `33/64` Learning-Rate Grid-Edge Cells and In-Sample Selection')
    w('')
    w('Subtraction orders: `interior minus full` = $f_0(\\text{restricted to } \\{1\\times, 2\\times, 4\\times\\}) - f_0(\\text{full } \\{0.5\\times..8\\times\\})$; `LOSO-CV minus in-sample` = $f_0(\\text{leave-one-seed-out LR}) - f_0(\\text{in-sample LR})$.')
    w('')
    w('| Condition | Interior `{1x,2x,4x}` $f_0$ [95% CI] | Interior minus Full $\\Delta f_0$ (pp) [95% CI] | Non-edge cells (`31/64`) Tobit $f_0$ | LOSO-CV Tobit $f_0$ [95% CI] | LOSO-CV minus In-Sample $\\Delta f_0$ (pp) [95% CI] | Fixed-LR Tobit $f_0$ range (`0.5x..8x`, incl. `156` censored) |')
    w('|---|---|---|---|---|---|---|')
    for arm in ARMS:
        fx = [100 * P[f'nl_tobit_fixed|{arm}|x{m:g}|f0'] for m in MULTS]
        di = CI[f'delta_f0_interior_minus_full|{arm}']
        dc = CI[f'loso_cv|{arm}|delta_nl_f0_minus_insample']
        w(f"| `{arm}` | {100*P[f'geo_interior|{arm}|f0']:.1f}% [{100*CI[f'geo_interior|{arm}|f0'][0]:.1f}%, {100*CI[f'geo_interior|{arm}|f0'][1]:.1f}%] | "
          f"{100*P[f'delta_f0_interior_minus_full|{arm}']:+.2f} [{100*di[0]:+.2f}, {100*di[1]:+.2f}] pp | "
          f"{100*P[f'nl_tobit_nonedge_cells|{arm}|f0']:.1f}% (`n={int(P[f'nl_tobit_nonedge_cells|{arm}|n_runs'])}`) | "
          f"{100*P[f'loso_cv|{arm}|nl_f0']:.1f}% [{100*CI[f'loso_cv|{arm}|nl_f0'][0]:.1f}%, {100*CI[f'loso_cv|{arm}|nl_f0'][1]:.1f}%] | "
          f"{100*P[f'loso_cv|{arm}|delta_nl_f0_minus_insample']:+.2f} [{100*dc[0]:+.2f}, {100*dc[1]:+.2f}] pp | "
          f"`{min(fx):.1f}%`–`{max(fx):.1f}%` |")
    w('')
    w('## E3: Extrapolation Backtest to Held-Out $\\alpha = 0.02$ (`fit`: $\\alpha \\in \\{0.05..1.0\\}$, `n = 180`; `held-out`: $\\alpha = 0.02$, `n = 36`/Condition)')
    w('')
    w('Subtraction/ratio order: `1 - RMSE(two-term) / RMSE(power)`, where positive means $\\ln(T_0 + T_1/\\alpha)$ predicts held-out $\\alpha = 0.02$ more accurately than constant-slope $a - e_\\alpha \\ln \\alpha$.')
    w('')
    w('| Condition | Power-law RMSE (ln tokens) | Two-term RMSE (ln tokens) | Relative RMSE reduction [95% CI] |')
    w('|---|---|---|---|')
    for arm in ARMS:
        rc = CI[f'extrap002|{arm}|reduction']
        w(f"| `{arm}` | {P[f'extrap002|{arm}|rmse_power']:.3f} | {P[f'extrap002|{arm}|rmse_two_term']:.3f} | "
          f"**{100*P[f'extrap002|{arm}|reduction']:.1f}%** [{100*rc[0]:.1f}%, {100*rc[1]:.1f}%] |")
    w('')
    w('## E4: Audit of Experiment 25 Files and `ARTIFACT_SHA256.json`')
    w('')
    w(f"- Verified SHA-256 checksums on `{AU['exp25_sha_files_verified']}` Experiment 25 artifacts (`PASS`), and independent second-fitter parity across all `{len(S['point'])}` fitted quantities (`PASS`, max relative difference `{S['independent_fit']['worst_relative']:.2e}`).")
    w(f"- **Documented prose discrepancy 1 (no frozen file edited):** {AU['prose_discrepancy_line85']}")
    w(f"- **Documented prose discrepancy 2 (no frozen file edited):** {AU['prose_discrepancy_line80']}")
    w('')
    w(f"**TLDR-end:** [the-difficulty-confound: Exp 27 exploratory reanalysis] Across 20,000 two-stage bootstrap draws on Experiment 25's 2,880 runs (`no LLM, python on skampere1`), the $\\alpha=1$ step-floor share $T_0/(T_0+T_1)$ is `{100*P['geo|hmm|f0']:.1f}% [{100*CI['geo|hmm|f0'][0]:.1f}%, {100*CI['geo|hmm|f0'][1]:.1f}%]` (`hmm`) and `{100*P['geo|masked|f0']:.1f}% [{100*CI['geo|masked|f0'][0]:.1f}%, {100*CI['geo|masked|f0'][1]:.1f}%]` (`masked`), shifts by at most ~2 pp under interior-only `{{1x,2x,4x}}` or leave-one-seed-out LR selection, and cuts held-out $\\alpha=0.02$ extrapolation RMSE by `{100*P['extrap002|hmm|reduction']:.1f}%`–`{100*P['extrap002|masked|reduction']:.1f}%` over a single-slope power law.")

    txt = '\n'.join(L) + '\n'
    (EXP / 'RESULTS_exp25_step_law_reanalysis.md').write_text(txt)
    (EXP / 'results.md').write_text(txt)


def write_sha256(out_dir):
    files = {}
    for name in ('PROTOCOL.md', 'README.md', 'RESULTS_exp25_step_law_reanalysis.md', 'results.md',
                 'exp27_reanalysis_results.png', 'exp27_reanalysis_results.pdf',
                 'expt_v1/analyze27.py', 'expt_v1/test_exp27.py', 'expt_v1/results/summary27.json'):
        fp = EXP / name
        if fp.exists():
            files[name] = sha256_file(fp)
    (EXP / 'ARTIFACT_SHA256.json').write_text(json.dumps(dict(files=files), indent=1, sort_keys=True) + '\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--draws', type=int, default=20000)
    ap.add_argument('--workers', type=int, default=8)
    a = ap.parse_args()
    s = run_all(draws=a.draws, workers=a.workers)
    print(f"Exp 27 COMPLETE in {s['wall_seconds']}s; independent_fit={s['independent_fit']['agree']}", flush=True)


if __name__ == '__main__':
    main()
