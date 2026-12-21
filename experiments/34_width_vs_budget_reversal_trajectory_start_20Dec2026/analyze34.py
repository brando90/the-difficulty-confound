#!/usr/bin/env python3
"""Exp 34 analysis: per-width reversal leads over training steps, seed-block bootstrap CIs, pre-stated readings."""
import json, csv
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
C = json.loads((HERE / 'frozen_src' / 'config.json').read_text())
STEPS = [10, 20, 30, 50, 75, 100, 150, 200, 300, 450, 650, 1000, 1500, 2000, 3000, 4500, 6500, 10000, 15000, 20000, 30000]
WIDTHS = sorted(C['train_widths'] + C['heldout_widths'])
SEEDS = C['seeds']
B = 20000
rng = np.random.default_rng(20261220)
IDX = rng.integers(0, len(SEEDS), size=(B, len(SEEDS)))

def ci(v):
    v = np.asarray(v, float); bs = v[IDX].mean(1)
    return float(v.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))

def strat(seed, w, q, t):
    z = np.load(HERE / 'runs' / f'test_{seed}_{w}_{q:.2f}_{t}.npz')
    ok = z['prediction'] == z['target']
    out = {}
    for s in (0, 2):
        m = z['carry'] == s
        out[s] = (float(ok[m].mean()), float(z['bits'][m].mean()))
    return out

rows = []
for w in WIDTHS:
    for t in STEPS:
        el, eh, bl, bh, accs = [], [], [], [], {k: [] for k in ('lo0', 'lo2', 'hi2', 'hi0')}
        for s in SEEDS:
            lo = strat(s, w, 0.1, t); hi = strat(s, w, 0.9, t)
            el.append(100 * (lo[0][0] - lo[2][0])); eh.append(100 * (hi[2][0] - hi[0][0]))
            bl.append(lo[2][1] - lo[0][1]); bh.append(hi[0][1] - hi[2][1])
            for key, val in zip(('lo0', 'lo2', 'hi2', 'hi0'), (lo[0][0], lo[2][0], hi[2][0], hi[0][0])):
                accs[key].append(100 * val)
        L, H, BL, BH = ci(el), ci(eh), ci(bl), ci(bh)
        rows.append(dict(width=w, step=t, e_low=L[0], e_low_lo=L[1], e_low_hi=L[2], e_high=H[0], e_high_lo=H[1], e_high_hi=H[2],
                         gate_pass=bool(L[0] >= 10 and H[0] >= 10 and L[1] > 0 and H[1] > 0),
                         bits_low=BL[0], bits_low_lo=BL[1], bits_low_hi=BL[2], bits_high=BH[0], bits_high_lo=BH[1], bits_high_hi=BH[2],
                         seeds_both_positive=int(sum(a > 0 and b > 0 for a, b in zip(el, eh))),
                         **{f'acc_{k}': float(np.mean(v)) for k, v in accs.items()},
                         align=(L[0] + H[0]) / 2))

with open(HERE / 'results_by_width_step.csv', 'w', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)

def get(w, t):
    return next(r for r in rows if r['width'] == w and r['step'] == t)

per_width = {}
for w in WIDTHS:
    rs = [r for r in rows if r['width'] == w]
    passing = [r['step'] for r in rs if r['gate_pass']]
    peak = max(rs, key=lambda r: r['align'])
    per_width[w] = dict(passing_steps=passing, first_pass=passing[0] if passing else None, last_pass=passing[-1] if passing else None,
                        peak_step=peak['step'], peak_align=peak['align'], at_3000=(get(w, 3000)['e_low'], get(w, 3000)['e_high']),
                        at_30000=(get(w, 30000)['e_low'], get(w, 30000)['e_high']), pass_30000=get(w, 30000)['gate_pass'])
big, small = max(WIDTHS), min(WIDTHS)
big_early = any(t < 300 for t in per_width[big]['passing_steps'])
big_never = len(per_width[big]['passing_steps']) == 0
e32 = get(small, 30000)
small_fails_end = (e32['e_low'] < 10 and e32['e_high'] < 10) or e32['e_low_lo'] <= 0 or e32['e_high_lo'] <= 0  # protocol wording
small_passes_3000 = get(small, 3000)['gate_pass']
if big_early and small_fails_end and small_passes_3000:
    reading = 'BUDGET/LEARNING-STAGE supported'
elif big_never and per_width[small]['pass_30000']:
    reading = 'CAPACITY supported'
else:
    reading = 'MIXED / BOUNDARY'
summary = dict(reading=reading, big_width=big, big_passes_before_300=big_early, big_never_passes=big_never,
               small_width=small, small_passes_3000=small_passes_3000, small_fails_30000=small_fails_end,
               per_width={str(k): v for k, v in per_width.items()}, repro=json.loads((HERE / 'repro_check.json').read_text())['REPRO_PASS'])
(HERE / 'summary34.json').write_text(json.dumps(summary, indent=1))
print(json.dumps({k: v for k, v in summary.items() if k != 'per_width'}, indent=1))
for w in WIDTHS:
    print(w, per_width[w])
print('width step  E_low [CI]  E_high [CI]  pass  bits_low bits_high  acc lo0 lo2 hi2 hi0')
for r in rows:
    print(f"{r['width']:4d} {r['step']:6d}  {r['e_low']:6.2f} [{r['e_low_lo']:.2f},{r['e_low_hi']:.2f}]  {r['e_high']:6.2f} [{r['e_high_lo']:.2f},{r['e_high_hi']:.2f}]  {'PASS' if r['gate_pass'] else '    '}  {r['bits_low']:.3f} {r['bits_high']:.3f}  {r['acc_lo0']:.1f} {r['acc_lo2']:.1f} {r['acc_hi2']:.1f} {r['acc_hi0']:.1f}")
