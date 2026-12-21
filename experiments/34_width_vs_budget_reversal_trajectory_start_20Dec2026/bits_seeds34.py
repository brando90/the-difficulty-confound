#!/usr/bin/env python3
"""Exp 34 QA fix: per-seed sign counts for the BITS leads (the CSV column seeds_both_positive counts accuracy contrasts).
Reads the raw runs/ npz files and writes bits_seed_counts34.csv."""
import csv, json
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
C = json.loads((HERE / 'frozen_src' / 'config.json').read_text())
STEPS = [10, 20, 30, 50, 75, 100, 150, 200, 300, 450, 650, 1000, 1500, 2000, 3000, 4500, 6500, 10000, 15000, 20000, 30000]
WIDTHS = sorted(C['train_widths'] + C['heldout_widths'])
def sbits(seed, w, q, t):
    z = np.load(HERE / 'runs' / f'test_{seed}_{w}_{q:.2f}_{t}.npz')
    return {s: float(z['bits'][z['carry'] == s].mean()) for s in (0, 2)}
out = []
for w in WIDTHS:
    for t in STEPS:
        bl = [sbits(s, w, 0.1, t)[2] - sbits(s, w, 0.1, t)[0] for s in C['seeds']]
        bh = [sbits(s, w, 0.9, t)[0] - sbits(s, w, 0.9, t)[2] for s in C['seeds']]
        out.append(dict(width=w, step=t, bits_seeds_low_positive=sum(x > 0 for x in bl), bits_seeds_high_positive=sum(x > 0 for x in bh),
                        bits_seeds_both_positive=sum(a > 0 and b > 0 for a, b in zip(bl, bh))))
with open(HERE / 'bits_seed_counts34.csv', 'w', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=list(out[0])); wr.writeheader(); wr.writerows(out)
bad = [(r['width'], r['step'], r['bits_seeds_both_positive']) for r in out if r['step'] >= 75 and r['bits_seeds_both_positive'] != 8]
print('cells', len(out), 'cells step>=75 without 8/8 bits seeds positive on both contrasts:', bad)
