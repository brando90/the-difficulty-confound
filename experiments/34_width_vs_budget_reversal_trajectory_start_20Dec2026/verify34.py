#!/usr/bin/env python3
"""Exp 34 independent verifier: plain Python (no numpy), recomputes leads, gate calls and the reproduction check from raw npz files
written by traj34.py and from the committed archive-03 npz files. Bootstrap CIs are not re-derived here (checked by seed means only)."""
import json, zipfile, struct, sys, ast
from pathlib import Path
HERE = Path(__file__).resolve().parent
ARCH = Path(sys.argv[1])

def npy(b):
    assert b[:6] == b'\x93NUMPY'
    hlen = struct.unpack('<H', b[8:10])[0]
    hdr = ast.literal_eval(b[10:10 + hlen].decode())
    data = b[10 + hlen:]
    d = hdr['descr']
    fmt = {'<i8': 'q', '<i4': 'i', '<f8': 'd', '<f4': 'f', '|i1': 'b', '|b1': '?'}[d]
    n = len(data) // struct.calcsize(fmt)
    return list(struct.unpack('<' + fmt * n, data))

def load(p):
    z = zipfile.ZipFile(p)
    return {n[:-4]: npy(z.read(n)) for n in z.namelist()}

C = json.load(open(HERE / 'frozen_src' / 'config.json'))
seeds = C['seeds']; widths = sorted(C['train_widths'] + C['heldout_widths'])
steps = [10, 20, 30, 50, 75, 100, 150, 200, 300, 450, 650, 1000, 1500, 2000, 3000, 4500, 6500, 10000, 15000, 20000, 30000]
# reproduction check
mism = 0; mx = 0.0; n = 0
for s in seeds:
    for w in widths:
        for q in ('0.10', '0.90'):
            for t in (300, 1000, 3000):
                a = load(HERE / 'runs' / f'test_{s}_{w}_{q}_{t}.npz'); b = load(ARCH / f'test_{s}_{w}_{q}_{t}.npz')
                assert len(a['prediction']) == len(b['prediction']) == len(a['item_id']) == len(b['item_id'])
                assert a['item_id'] == b['item_id']
                mism += sum(x != y for x, y in zip(a['prediction'], b['prediction']))
                mx = max(mx, max(abs(x - y) for x, y in zip(a['bits'], b['bits']))); n += 1
print('repro cells', n, 'pred mismatches', mism, 'max bits diff', mx)

def acc(s, w, q, t):
    z = load(HERE / 'runs' / f'test_{s}_{w}_{q}_{t}.npz')
    out = {}
    for c in (0, 2):
        ix = [i for i, k in enumerate(z['carry']) if k == c]
        out[c] = sum(z['prediction'][i] == z['target'][i] for i in ix) / len(ix)
    return out

tab = {(int(r['width']), int(r['step'])): r for r in csv_rows} if False else None
import csv
tab = {(int(r['width']), int(r['step'])): r for r in csv.DictReader(open(HERE / 'results_by_width_step.csv'))}
bad = 0
for w in widths:
    line = []
    for t in steps:
        el = [100 * (acc(s, w, '0.10', t)[0] - acc(s, w, '0.10', t)[2]) for s in seeds]
        eh = [100 * (acc(s, w, '0.90', t)[2] - acc(s, w, '0.90', t)[0]) for s in seeds]
        ml, mh = sum(el) / 8, sum(eh) / 8
        r = tab[(w, t)]
        if abs(ml - float(r['e_low'])) > 1e-9 or abs(mh - float(r['e_high'])) > 1e-9:
            bad += 1
        gp = ml >= 10 and mh >= 10 and float(r['e_low_lo']) > 0 and float(r['e_high_lo']) > 0
        if gp != (r['gate_pass'] == 'True'):
            bad += 1
        line.append(f"{t}:{'P' if gp else '-'}")
    print(w, ' '.join(line))
print('table mismatches', bad)

import sys as _s
ok = bad == 0 and mism == 0 and mx <= 1e-6 and n == 240
print('VERIFY', 'PASS' if ok else 'FAIL')
_s.exit(0 if ok else 1)
