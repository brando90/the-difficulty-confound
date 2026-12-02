"""Experiment 26 analysis (PROTOCOL Section 4): held-out test and validation data bills T*, batch-size elasticity e_B,
per-batch-size target-share elasticities e_alpha(cond, B), zero-shot critical-batch law backtest on held-out B in
{16, 64}, extended learning-rate validation-tuned test at B=128, two-stage cluster bootstrap (20,000 draws),
SUPPORTED / NOT_ESTABLISHED / NOT_SUPPORTED gate verdicts, and independent second-fitter checks.
"""
import argparse
import csv
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares, minimize

HERE = Path(__file__).resolve().parent
E24 = HERE.parent.parent / '24_similarity_alignment_complexity' / 'expt_v1'
for p in (E24, HERE):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import analyze24 as A24  # noqa: E402

ARMS = ['hmm', 'masked']
tobit, ci, cens_resid = A24.tobit, A24.ci, A24.cens_resid


def load_config():
    return json.loads((HERE / 'config.json').read_text())


def read_runs(res):
    """key (size, target_id, batch_docs, arm, alpha, lr_multiplier, seed) -> run dict."""
    runs = {}
    with open(Path(res) / 'runs.csv') as f:
        for r in csv.DictReader(f):
            k = (r['size'], r['target_id'], int(r['batch_docs']), r['arm'],
                 float(r['alpha']), float(r['lr_multiplier']), int(r['seed']))
            runs[k] = dict(
                shard=int(r['shard']), K=int(r['K']),
                subgrids=r['subgrids'].split('+'),
                diverged=bool(r['diverged_at']),
                pts=[], val_pts=[],
            )
    with open(Path(res) / 'metrics.csv') as f:
        for r in csv.DictReader(f):
            if r['slice'] != 'all':
                continue
            k = (r['size'], r['target_id'], int(r['batch_docs']), r['arm'],
                 float(r['alpha']), float(r['lr_multiplier']), int(r['seed']))
            T = int(r['T'])
            runs[k]['pts'].append((T, float(r['learn_bits']), float(r['excess_bits']), float(r['ident_bits'])))
            runs[k]['val_pts'].append((T, float(r['val_learn_bits']), float(r['val_excess_bits']),
                                       float(r['val_ident_bits'])))
    for d in runs.values():
        d['pts'].sort()
        d['val_pts'].sort()
    return runs


def crossing(pts, diverged, eps, T_cap):
    if not pts:
        return math.log(T_cap), 1
    y, st = A24.tstar(pts, eps)
    if diverged and st == 1:
        return math.log(T_cap), 1
    return y, st


def tstar_table(runs, eps, T_cap):
    out = []
    for (size, tid, B, arm, alpha, m, seed), d in sorted(runs.items()):
        y_test, st_test = crossing(d['pts'], d['diverged'], eps, T_cap)
        y_val, st_val = crossing(d['val_pts'], d['diverged'], eps, T_cap)
        out.append(dict(
            size=size, target_id=tid, K=d['K'], batch_docs=B, arm=arm, alpha=alpha,
            lr=m, seed=seed, subgrids='+'.join(d['subgrids']),
            lnT=y_test, status=st_test, val_lnT=y_val, val_status=st_val,
        ))
    return out


# ---------------------------------------------------------------- designs and fits

def subgrid_a_rows(tab):
    return [r for r in tab if 'A' in r['subgrids'].split('+')]


def subgrid_b_rows(tab):
    return [r for r in tab if 'B' in r['subgrids'].split('+')]


def design_batch(rows, single_size=False):
    """[S, M dummies (or 1), +ln B, +ln K] on alpha=1 rows."""
    lb = np.array([math.log(r['batch_docs']) for r in rows], float)
    lk = np.array([math.log(r['K']) for r in rows], float)
    if single_size:
        cols = [np.ones(len(rows), float), lb, lk]
    else:
        cols = [np.array([r['size'] == 'S' for r in rows], float),
                np.array([r['size'] == 'M' for r in rows], float), lb, lk]
    return np.column_stack(cols), np.array([r['lnT'] for r in rows], float), np.array([r['status'] for r in rows], int)


def design_alpha(rows, single_size=False):
    """[S, M dummies (or 1), +ln alpha, +ln K]. Slope e_alpha = -beta[j]."""
    la = np.array([math.log(r['alpha']) for r in rows], float)
    lk = np.array([math.log(r['K']) for r in rows], float)
    if single_size:
        cols = [np.ones(len(rows), float), la, lk]
    else:
        cols = [np.array([r['size'] == 'S' for r in rows], float),
                np.array([r['size'] == 'M' for r in rows], float), la, lk]
    return np.column_stack(cols), np.array([r['lnT'] for r in rows], float), np.array([r['status'] for r in rows], int)


def choose_lr_split(rows, wt, field='val_lnT'):
    """Per (size, K, arm, alpha), choose lr minimizing weighted mean field ('val_lnT' or 'lnT'); ties -> smaller lr."""
    acc = defaultdict(lambda: [0.0, 0.0])
    for r in rows:
        w = wt(r)
        if w > 0:
            a = acc[(r['size'], r['K'], r['arm'], r['alpha'], r['lr'])]
            a[0] += w * r[field]
            a[1] += w
    best = {}
    for (size, K, arm, alpha, m), (s, w) in sorted(acc.items()):
        key, v = (size, K, arm, alpha), s / w
        if key not in best or v < best[key][1] - 1e-12:
            best[key] = (m, v)
    return {k: m for k, (m, _) in best.items()}


def fit_two_term_stratum(alphas, mean_lnT):
    """Fit ln(T0 + T1 / alpha) to per-alpha mean ln T* via nonlinear least squares on (ln T0, ln T1)."""
    x = np.asarray(alphas, float)
    y = np.asarray(mean_lnT, float)
    fn = lambda p: np.logaddexp(p[0], p[1] - np.log(x)) - y  # noqa: E731
    p0 = np.clip([float(y[x == 1.0][0]) if np.any(x == 1.0) else float(np.min(y)), float(np.min(y)) - 2.0], 0.0, 30.0)
    sol = least_squares(fn, p0, bounds=([0.0, 0.0], [30.0, 30.0]), ftol=1e-14, xtol=1e-14, gtol=1e-14, max_nfev=10000)
    return float(sol.x[0]), float(sol.x[1])


def g3_backtest(cfg, rows_a, wt):
    """Fit T*(128, alpha) = T0(128) + T1/alpha per (size, K) on B=128 (hmm + none), forecast held-out B in {16, 64}."""
    fit_B = int(cfg['analysis']['fit_batch_docs'])
    held_Bs = set(int(b) for b in cfg['analysis']['heldout_batch_docs'])
    # Fit per (size, K) on B = fit_B
    acc = defaultdict(lambda: [0.0, 0.0])
    for r in rows_a:
        if r['batch_docs'] == fit_B and r['arm'] in ('none', 'hmm'):
            w = wt(r)
            if w > 0:
                a = acc[(r['size'], r['K'], r['alpha'])]
                a[0] += w * r['lnT']
                a[1] += w
    strata = sorted({(k[0], k[1]) for k in acc})
    law_params = {}
    for size, K in strata:
        pts = sorted((a, acc[(size, K, a)][0] / acc[(size, K, a)][1])
                     for (sz, kk, a) in acc if sz == size and kk == K and acc[(size, K, a)][1] > 0)
        al = [p[0] for p in pts]
        yl = [p[1] for p in pts]
        lp0, lp1 = fit_two_term_stratum(al, yl)
        law_params[f'{size}|{K}'] = (lp0, lp1)

    held = [r for r in rows_a if r['batch_docs'] in held_Bs and r['arm'] in ('none', 'hmm') and wt(r) > 0]
    hw = np.array([wt(r) for r in held], float)
    yh = np.array([r['lnT'] for r in held], float)
    sth = np.array([r['status'] for r in held], int)
    pred_step = np.empty(len(held), float)
    pred_tok = np.empty(len(held), float)
    for idx, r in enumerate(held):
        lp0, lp1 = law_params[f"{r['size']}|{r['K']}"]
        pred_step[idx] = np.logaddexp(lp0 + math.log(r['batch_docs'] / float(fit_B)), lp1 - math.log(r['alpha']))
        pred_tok[idx] = np.logaddexp(lp0, lp1 - math.log(r['alpha']))
    e_step = cens_resid(pred_step, yh, sth)
    e_tok = cens_resid(pred_tok, yh, sth)
    rmse_step = math.sqrt(float(np.sum(hw * e_step * e_step) / np.sum(hw)))
    rmse_tok = math.sqrt(float(np.sum(hw * e_tok * e_tok) / np.sum(hw)))
    red = 1.0 - rmse_step / rmse_tok if rmse_tok > 0 else float('nan')
    return rmse_step, rmse_tok, red, law_params


def stats(cfg, tab, weight=None, starts=None, full=True):
    wt = (lambda r: 1.0) if weight is None else weight
    st0 = starts or {}
    out, fits = {}, {}
    rows_a = subgrid_a_rows(tab)
    rows_b = subgrid_b_rows(tab)

    def fit_tobit(key, X, y, st, rs):
        w = np.array([wt(r) for r in rs], float)
        b = tobit(X, y, st, w, st0.get(key))
        fits[key] = b
        return b

    # G1: batch-size elasticity at alpha = 1
    r_a1 = [r for r in rows_a if r['arm'] == 'none' and wt(r) > 0]
    X, y, st = design_batch(r_a1, single_size=False)
    b = fit_tobit(('eB_a1', 'pooled'), X, y, st, r_a1)
    out['e_B|alpha1'] = float(b[2])
    out['e_K|alpha1'] = float(b[3])
    out['G1'] = out['e_B|alpha1']

    # Per-batch-size target-share elasticities on Subgrid A (G2, G4)
    Bs = sorted(cfg['grid']['batch_docs_list'])
    for arm in ARMS:
        for B in Bs:
            rs = [r for r in rows_a if r['batch_docs'] == B and r['arm'] in (arm, 'none') and wt(r) > 0]
            X, y, st = design_alpha(rs, single_size=False)
            b = fit_tobit(('ea_A', arm, B), X, y, st, rs)
            ea, ek = float(-b[2]), float(b[3])
            out[f'e_alpha|{arm}|B{B}'] = ea
            out[f'e_K|{arm}|B{B}'] = ek
            out[f'E|{arm}|B{B}'] = ea / ek if ek > 0 else math.inf

    B_lo, B_hi = min(Bs), max(Bs)
    out['G2'] = out[f'e_alpha|hmm|B{B_lo}'] - out[f'e_alpha|hmm|B{B_hi}']
    out['G4'] = out[f'e_alpha|masked|B{B_lo}'] - out[f'e_alpha|masked|B{B_hi}']

    # G3: out-of-sample critical-batch law backtest from B=128 to held-out B in {16, 64}
    rmse_step, rmse_tok, red, law_params = g3_backtest(cfg, rows_a, wt)
    out['G3_rmse_step'] = rmse_step
    out['G3_rmse_tok'] = rmse_tok
    out['G3'] = red
    fits[('law_B128',)] = law_params

    # G5: extended LR [0.25, 4, 8, 16, 32] on Subgrid B (B=128) using validation-split selection
    ref = float(cfg['grid']['reference_multiplier'])
    val_choice = choose_lr_split(rows_b, wt, field='val_lnT')
    rs_vt = [r for r in rows_b if r['lr'] == val_choice[(r['size'], r['K'], r['arm'], r['alpha'])] and wt(r) > 0]
    X, y, st = design_alpha(rs_vt, single_size=False)
    b_vt = fit_tobit(('ea_B', 'val_tuned'), X, y, st, rs_vt)
    out['e_alpha|hmm|B128_val_tuned'] = float(-b_vt[2])

    rs_ref = [r for r in rows_b if r['lr'] == ref and wt(r) > 0]
    X, y, st = design_alpha(rs_ref, single_size=False)
    b_ref = fit_tobit(('ea_B', 'ref4x'), X, y, st, rs_ref)
    out['e_alpha|hmm|B128_x4'] = float(-b_ref[2])
    out['G5'] = out['e_alpha|hmm|B128_val_tuned'] - out['e_alpha|hmm|B128_x4']

    if full:
        # Per-size elasticities and matched alpha*B=16 diagnostic
        for size in cfg['grid']['sizes']:
            r_sz = [r for r in rows_a if r['arm'] == 'none' and r['size'] == size and wt(r) > 0]
            X, y, st = design_batch(r_sz, single_size=True)
            bz = fit_tobit(('eB_a1', size), X, y, st, r_sz)
            out[f'e_B|alpha1|{size}'] = float(bz[1])
            for arm in ARMS:
                for B in Bs:
                    rs = [r for r in rows_a if r['size'] == size and r['batch_docs'] == B
                          and r['arm'] in (arm, 'none') and wt(r) > 0]
                    X, y, st = design_alpha(rs, single_size=True)
                    bz = fit_tobit(('ea_A', arm, B, size), X, y, st, rs)
                    out[f'e_alpha|{arm}|B{B}|{size}'] = float(-bz[1])
        for B in Bs:
            out[f'masked_minus_hmm|B{B}'] = out[f'e_alpha|masked|B{B}'] - out[f'e_alpha|hmm|B{B}']
        # Fixed multipliers in Subgrid B (if all/nearly-all runs at an extreme LR diverge/censor, Tobit is unidentified)
        for m in cfg['grid']['subgrid_b_lr_multipliers']:
            rs_m = [r for r in rows_b if r['lr'] == float(m) and wt(r) > 0]
            X, y, st = design_alpha(rs_m, single_size=False)
            if int(np.sum(st == 0)) >= X.shape[1] + 1 and np.linalg.matrix_rank(X[st == 0]) == X.shape[1]:
                bm = fit_tobit(('ea_B', 'fixed', float(m)), X, y, st, rs_m)
                out[f'e_alpha|hmm|B128_x{m:g}'] = float(-bm[2])
            else:
                out[f'e_alpha|hmm|B128_x{m:g}'] = float('nan')
        # Same-split test-selected diagnostic (Exp 25 style) vs leak-free validation-selected
        test_choice = choose_lr_split(rows_b, wt, field='lnT')
        rs_tt = [r for r in rows_b if r['lr'] == test_choice[(r['size'], r['K'], r['arm'], r['alpha'])] and wt(r) > 0]
        X, y, st = design_alpha(rs_tt, single_size=False)
        b_tt = fit_tobit(('ea_B', 'test_tuned'), X, y, st, rs_tt)
        out['e_alpha|hmm|B128_test_tuned'] = float(-b_tt[2])
        out['G5_same_split_diagnostic'] = out['e_alpha|hmm|B128_test_tuned'] - out['e_alpha|hmm|B128_x4']
        # Matched target docs/step = 16 control: ln(0.25 * T*(64, 0.25, masked)) - ln(T*(16, 1.0, none))
        m64 = {(r['size'], r['target_id'], r['seed']): r['lnT'] + math.log(0.25)
               for r in rows_a if r['batch_docs'] == 64 and r['arm'] == 'masked' and r['alpha'] == 0.25}
        n16 = {(r['size'], r['target_id'], r['seed']): r['lnT']
               for r in rows_a if r['batch_docs'] == 16 and r['arm'] == 'none' and r['alpha'] == 1.0}
        common = sorted(set(m64) & set(n16))
        if common:
            out['matched_16docs_target_ln_diff'] = float(np.mean([m64[k] - n16[k] for k in common]))
    return out, fits, val_choice


def _boot_job(args):
    cfg, tab, draws, seeds, levels, rng_seed, starts = args
    rng = np.random.default_rng(rng_seed)
    starts_tobit = {k: v for k, v in starts.items() if k != ('law_B128',)}
    res = []
    for _ in range(draws):
        sc = dict(zip(*np.unique(rng.choice(seeds, len(seeds)), return_counts=True)))
        tc = {}
        for lv, ids in levels.items():
            for t, n in zip(*np.unique(rng.choice(ids, len(ids)), return_counts=True)):
                tc[t] = n
        wt = lambda r: float(sc.get(r['seed'], 0) * tc.get(r['target_id'], 0))  # noqa: E731
        try:
            res.append(stats(cfg, tab, wt, starts_tobit, full=False)[0])
        except Exception as e:
            res.append({'error': repr(e)})
    return res


def evaluate_gates(cfg, point, boot, per_seed):
    ac = cfg['analysis']
    B = [b for b in boot if 'error' not in b]
    get = lambda k: [b[k] for b in B]  # noqa: E731
    g = {}

    def record(name, claim, sup_cond, not_sup_cond):
        val = point[name]
        c95 = ci(get(name))
        ps = [p[name] for p in per_seed]
        if sup_cond(val, c95, ps):
            verdict = 'SUPPORTED'
        elif not_sup_cond(val, c95, ps):
            verdict = 'NOT_SUPPORTED'
        else:
            verdict = 'NOT_ESTABLISHED'
        g[name] = dict(claim=claim, value=val, ci95=c95, per_seed=ps, verdict=verdict)

    record(
        'G1',
        'all-target data bill scales up with batch size: e_B(alpha=1) > 0.25',
        lambda v, c, ps: v > ac['g1_min_eB'] and c[0] > 0.0 and all(x > 0.0 for x in ps),
        lambda v, c, ps: v <= ac['g1_falsified_max_eB'] and c[1] < ac['g1_min_eB'] and all(x < ac['g1_min_eB'] for x in ps),
    )
    record(
        'G2',
        'disjoint-HMM target-share elasticity rises at small batch: e_alpha(hmm, B=16) - e_alpha(hmm, B=128) >= 0.10',
        lambda v, c, ps: v >= ac['g2_min_delta'] and c[0] > 0.0 and all(x > 0.0 for x in ps),
        lambda v, c, ps: v < ac['g2_falsified_max_est'] and c[1] < ac['g2_falsified_max_ci'] and all(x < ac['g2_falsified_max_ci'] for x in ps),
    )
    record(
        'G3',
        'zero-shot critical-batch step law T0(128)*(B/128)+T1/alpha beats fixed-token-floor null on held-out B in {16, 64}',
        lambda v, c, ps: v >= ac['g3_min_reduction'] and c[0] > 0.0 and all(x > 0.0 for x in ps),
        lambda v, c, ps: v <= 0.0 and c[1] < ac['g3_falsified_max_ci'] and all(x < ac['g3_falsified_max_ci'] for x in ps),
    )
    record(
        'G4',
        'pure-batch masked target-share elasticity rises at small batch: e_alpha(masked, B=16) - e_alpha(masked, B=128) >= 0.10',
        lambda v, c, ps: v >= ac['g2_min_delta'] and c[0] > 0.0 and all(x > 0.0 for x in ps),
        lambda v, c, ps: v < ac['g2_falsified_max_est'] and c[1] < ac['g2_falsified_max_ci'] and all(x < ac['g2_falsified_max_ci'] for x in ps),
    )
    record(
        'G5',
        'extended validation-tuned LR [0.25x..32x] at B=128 raises e_alpha(hmm) over fixed 4x by >= 0.05',
        lambda v, c, ps: v >= ac['g5_min_delta'] and c[0] > 0.0 and all(x > 0.0 for x in ps),
        lambda v, c, ps: v < ac['g5_falsified_max_ci'] and c[1] < ac['g5_falsified_max_ci'] and all(x < ac['g5_falsified_max_ci'] for x in ps),
    )

    g['intervals'] = {k: ci(get(k)) for k in B[0] if k not in g} if B else {}
    g['bootstrap'] = dict(draws=len(boot), degenerate=len(boot) - len(B))
    return g


def levels_of(tab):
    lv = defaultdict(set)
    for r in tab:
        lv[r['K']].add(r['target_id'])
    return {k: sorted(v) for k, v in lv.items()}


def full_analysis(cfg, tab, draws, workers, rng_seed):
    point, fits, val_choice = stats(cfg, tab)
    seeds = sorted({r['seed'] for r in tab})
    starts_tobit = {k: v for k, v in fits.items() if k != ('law_B128',)}
    per_seed = [stats(cfg, [r for r in tab if r['seed'] == s], starts=starts_tobit, full=False)[0] for s in seeds]
    levels = levels_of(tab)
    chunks = max(1, workers)
    sizes = [draws // chunks + (1 if i < draws % chunks else 0) for i in range(chunks)]
    jobs = [(cfg, tab, n, seeds, levels, [rng_seed, i], fits) for i, n in enumerate(sizes) if n]
    if workers > 1:
        import concurrent.futures as cf
        with cf.ProcessPoolExecutor(workers) as ex:
            boot = [b for part in ex.map(_boot_job, jobs) for b in part]
    else:
        boot = [b for j in jobs for b in _boot_job(j)]
    return point, fits, val_choice, per_seed, boot, evaluate_gates(cfg, point, boot, per_seed)


def independent_check(cfg, tab, fits, val_choice, tol):
    """Independent L-BFGS-B refit from zero for all Tobit models and Nelder-Mead refit for all (T0, T1) strata."""
    rows_a = subgrid_a_rows(tab)
    rows_b = subgrid_b_rows(tab)
    test_choice = choose_lr_split(rows_b, lambda r: 1.0, field='lnT')
    worst, bad = 0.0, []

    for key, b in fits.items():
        if key == ('law_B128',):
            fit_B = int(cfg['analysis']['fit_batch_docs'])
            for sk, (lp0, lp1) in b.items():
                sz, K = sk.split('|')
                K = int(K)
                pts = {}
                for a in sorted(cfg['grid']['alphas']):
                    vals = [r['lnT'] for r in rows_a if r['size'] == sz and r['K'] == K
                            and r['batch_docs'] == fit_B and r['arm'] in ('none', 'hmm') and r['alpha'] == a]
                    pts[a] = float(np.mean(vals))
                xs = np.array(sorted(pts), float)
                ys = np.array([pts[a] for a in xs], float)
                obj = lambda p: float(np.sum((np.logaddexp(p[0], p[1] - np.log(xs)) - ys) ** 2))  # noqa: E731
                r2 = minimize(obj, np.array([15.0, 14.0]), method='Nelder-Mead', bounds=[(0.0, 30.0), (0.0, 30.0)],
                              options=dict(xatol=1e-12, fatol=1e-14, maxiter=20000))
                rel = float(np.max(np.abs(r2.x - np.array([lp0, lp1])) / np.maximum(np.abs([lp0, lp1]), 1e-3)))
                worst = max(worst, rel)
                if rel > tol:
                    bad.append(dict(fit=f'law_B128|{sk}', rel=rel))
            continue

        if key[0] == 'eB_a1':
            if key[1] == 'pooled':
                rs = [r for r in rows_a if r['arm'] == 'none']
                X, y, st = design_batch(rs, single_size=False)
            else:
                rs = [r for r in rows_a if r['arm'] == 'none' and r['size'] == key[1]]
                X, y, st = design_batch(rs, single_size=True)
        elif key[0] == 'ea_A':
            if len(key) == 3:
                rs = [r for r in rows_a if r['batch_docs'] == key[2] and r['arm'] in (key[1], 'none')]
                X, y, st = design_alpha(rs, single_size=False)
            else:
                rs = [r for r in rows_a if r['size'] == key[3] and r['batch_docs'] == key[2]
                      and r['arm'] in (key[1], 'none')]
                X, y, st = design_alpha(rs, single_size=True)
        elif key[0] == 'ea_B':
            if key[1] == 'val_tuned':
                rs = [r for r in rows_b if r['lr'] == val_choice[(r['size'], r['K'], r['arm'], r['alpha'])]]
            elif key[1] == 'test_tuned':
                rs = [r for r in rows_b if r['lr'] == test_choice[(r['size'], r['K'], r['arm'], r['alpha'])]]
            elif key[1] == 'ref4x':
                rs = [r for r in rows_b if r['lr'] == float(cfg['grid']['reference_multiplier'])]
            else:
                rs = [r for r in rows_b if r['lr'] == float(key[2])]
            X, y, st = design_alpha(rs, single_size=False)
        else:
            continue

        b2 = minimize(A24._nll, np.r_[np.zeros(X.shape[1]), 0.0], args=(X, y, st, np.ones(len(y))),
                      method='L-BFGS-B', options=dict(ftol=1e-15, gtol=1e-10, maxiter=20000)).x
        rel = float(np.max(np.abs(b2[:-1] - b[:-1]) / np.maximum(np.abs(b[:-1]), 1e-3)))
        worst = max(worst, rel)
        if rel > tol:
            bad.append(dict(fit=str(key), rel=rel))
    return dict(agree=not bad, worst_relative=worst, disagreements=bad)


def reported(cfg, res, runs, tab, fits, val_choice):
    T_cap = cfg['grid']['T_checkpoints'][-1]
    mults_b = cfg['grid']['subgrid_b_lr_multipliers']
    rep = dict(
        val_lr_choice_B128={'|'.join(map(str, k)): v for k, v in sorted(val_choice.items())},
        val_lr_choice_at_grid_edge=sorted(
            '|'.join(map(str, k)) for k, v in val_choice.items() if v in (min(mults_b), max(mults_b))
        ),
        law_B128_params={k: dict(T0_tokens=math.exp(v[0]), T1_tokens=math.exp(v[1]),
                                 T0_share_alpha1=math.exp(v[0]) / (math.exp(v[0]) + math.exp(v[1])))
                         for k, v in sorted(fits[('law_B128',)].items())},
    )
    for eps in cfg['analysis']['eps_secondary']:
        p, _, _ = stats(cfg, tstar_table(runs, eps, T_cap), full=False)
        rep[f'eps_{eps}'] = p
    rep['censoring'] = {}
    for r in tab:
        key = f"{r['size']}|{r['K']}|B{r['batch_docs']}|{r['arm']}|{r['alpha']}|x{r['lr']:g}"
        c = rep['censoring'].setdefault(key, [0, 0, 0])
        c[{0: 0, 1: 1, -1: 2}[r['status']]] += 1
    rep['diverged'] = sorted('|'.join(map(str, k)) for k, d in runs.items() if d['diverged'])
    rep['independent_fit'] = independent_check(cfg, tab, fits, val_choice, cfg['analysis']['independent_fit_tol'])
    return rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--results', default=str(HERE / 'results'))
    ap.add_argument('--draws', type=int, default=None)
    ap.add_argument('--workers', type=int, default=8)
    a = ap.parse_args()
    cfg = load_config()
    res = Path(a.results)
    runs = read_runs(res)
    tab = tstar_table(runs, cfg['analysis']['eps_star'], cfg['grid']['T_checkpoints'][-1])
    with open(res / 'tstar.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, list(tab[0]))
        w.writeheader()
        w.writerows(tab)
    draws = a.draws or cfg['analysis']['bootstrap_draws']
    point, fits, val_choice, per_seed, boot, g = full_analysis(
        cfg, tab, draws, a.workers, cfg['analysis']['analysis_seed']
    )
    rep = reported(cfg, res, runs, tab, fits, val_choice)
    verdicts = {k: v['verdict'] for k, v in g.items() if isinstance(v, dict) and 'verdict' in v}
    (res / 'gates.json').write_text(json.dumps(
        dict(eps_star=cfg['analysis']['eps_star'], verdicts=verdicts, detail=g), indent=1, default=float
    ))
    (res / 'analysis.json').write_text(json.dumps(
        dict(point=point, per_seed=per_seed, gates=g, reported=rep, n_runs=len(tab)), indent=1, default=float
    ))
    for k, v in sorted(verdicts.items()):
        print(k, v)
    print('independent fitter', 'AGREE' if rep['independent_fit']['agree'] else 'DISAGREE')


if __name__ == '__main__':
    main()
