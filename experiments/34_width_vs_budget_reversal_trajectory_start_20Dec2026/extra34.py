#!/usr/bin/env python3
"""Exp 34 extras: peak leads per width with CIs, and the frozen width-averaged gate recomputed at each step."""
import json, csv
import numpy as np
import analyze34 as A  # reuses loader; reruns analysis (deterministic)
rows = list(csv.DictReader(open(A.HERE / 'results_by_width_step.csv')))
B = 20000; rng = np.random.default_rng(20261221)
S, W, T = A.SEEDS, A.WIDTHS, A.STEPS
def per_seed(w, t, q):
    out = []
    for s in S:
        lo = A.strat(s, w, 0.1, t); hi = A.strat(s, w, 0.9, t)
        out.append(100 * ((lo[0][0] - lo[2][0]) if q == 'low' else (hi[2][0] - hi[0][0])))
    return np.array(out)
# per-seed leads: width x step x seed
E = {q: np.array([[per_seed(w, t, q) for t in T] for w in W]) for q in ('low', 'high')}
res = {'peak_by_width': {}, 'frozen_width_avg_gate_by_step': {}}
for i, w in enumerate(W):
    al = (E['low'][i] + E['high'][i]).mean(1) / 2  # seed-mean alignment per step
    j = int(np.argmax(al))
    idx = rng.integers(0, len(S), size=(B, len(S)))
    d = {}
    for q in ('low', 'high'):
        v = E[q][i][j]; bs = v[idx].mean(1)
        d[q] = [float(v.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
        # bootstrap of (10 - peak) using max over steps within each bootstrap sample? report peak-step CI only
    d['peak_step'] = T[j]
    d['peak_below_10_both'] = bool(d['low'][2] < 10 and d['high'][2] < 10)
    res['peak_by_width'][w] = d
for k, t in enumerate(T):
    idx = rng.integers(0, len(S), size=(B, len(S)))
    d = {}
    for q in ('low', 'high'):
        v = E[q][:, k, :].mean(0)  # average widths within seed, as frozen
        bs = v[idx].mean(1)
        d[q] = [float(v.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
    pos_each_width = bool(all(E[q][i, k, :].mean() > 0 for q in ('low', 'high') for i in range(len(W))))
    d['positive_point_estimate_at_each_width'] = pos_each_width
    d['pass'] = bool(d['low'][0] >= 10 and d['high'][0] >= 10 and d['low'][1] > 0 and d['high'][1] > 0 and pos_each_width)
    res['frozen_width_avg_gate_by_step'][t] = d
json.dump(res, open(A.HERE / 'extra34.json', 'w'), indent=1)
for w, d in res['peak_by_width'].items():
    print('peak', w, d['peak_step'], 'low %.2f [%.2f, %.2f] high %.2f [%.2f, %.2f]' % (*d['low'], *d['high']), 'both upper<10:', d['peak_below_10_both'])
for t, d in res['frozen_width_avg_gate_by_step'].items():
    print('avg', t, 'low %.2f [%.2f, %.2f] high %.2f [%.2f, %.2f]' % (*d['low'], *d['high']), 'PASS' if d['pass'] else '')
