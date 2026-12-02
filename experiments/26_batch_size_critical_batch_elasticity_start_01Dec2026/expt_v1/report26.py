"""Writes RESULTS_batch_elasticity.md, updates results.md, plots batch_elasticity_results.png/.pdf (ax.grid(True) on
every subplot), and records ARTIFACT_SHA256.json from expt_v1/results.
"""
import argparse
import csv
import hashlib
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(HERE.parent.parent / '13_ginc_hmm_complexity_vs_alignment' / 'expt_v1'))
from report import INK, MUTED, f3, interval, style  # noqa: E402

MTOK = 2 ** 20
PREDICTED = {
    'G1': 'SUPPORTED',
    'G2': 'SUPPORTED',
    'G3': 'SUPPORTED',
    'G4': 'SUPPORTED',
    'G5': 'NOT_ESTABLISHED',
}


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def load(res):
    G = json.loads((res / 'gates.json').read_text())
    A = json.loads((res / 'analysis.json').read_text())
    M = json.loads((res / 'manifest.json').read_text())
    P = json.loads((res / 'pilot_selection.json').read_text())
    with open(res / 'tstar.csv') as f:
        tab = list(csv.DictReader(f))
    return G, A, M, P, tab


def apply_grid(a, log_axes=False):
    style(a)
    a.grid(True, which='major', alpha=0.35, linewidth=0.6)
    if log_axes:
        a.grid(True, which='minor', alpha=0.15, linewidth=0.4)


def figures(G, A, tab, path):
    P, D = A['point'], G['detail']
    Bs = [16, 64, 128]
    alphas = [1.0, 0.25, 0.1]
    rows_a = [r for r in tab if 'A' in r['subgrids'].split('+')]

    fig, ax = plt.subplots(2, 2, figsize=(12.5, 9.2))

    # Panel (a): Held-out test geometric-mean T* vs 1/alpha across batch sizes B in {16, 64, 128} (hmm)
    a = ax[0, 0]
    b_colors = {16: '#0d366b', 64: '#3987e5', 128: '#eb6834'}
    inv = 1.0 / np.array(alphas)
    for B in Bs:
        ys = []
        for al in alphas:
            vals = [float(r['lnT']) for r in rows_a if int(r['batch_docs']) == B
                    and float(r['alpha']) == al and r['arm'] in ('none', 'hmm')]
            ys.append(math.exp(np.mean(vals)) / MTOK)
        a.plot(inv, ys, '-o', color=b_colors[B], lw=1.8, ms=6, label=f'B = {B} docs/step (hmm)')
    a.set_xscale('log')
    a.set_yscale('log')
    a.set_title('(a) Held-out test data bill T* vs 1/alpha across batch sizes (n=24/point)', fontsize=9, color=INK)
    a.set_xlabel('1 / alpha (held-out test, target share 1.0 -> 0.10)', fontsize=8, color=MUTED)
    a.set_ylabel('T* (millions of tokens, geometric mean, lower is better)', fontsize=8, color=MUTED)
    a.legend(fontsize=8, frameon=False)
    apply_grid(a, log_axes=True)

    # Panel (b): Target-share elasticity e_alpha(cond, B) vs batch size B
    a = ax[0, 1]
    xb = np.arange(len(Bs))
    for cond, col, lab in (('hmm', '#eb6834', 'hmm (disjoint HMMs)'), ('masked', '#0d366b', 'masked (no gradient)')):
        vals = [P[f'e_alpha|{cond}|B{B}'] for B in Bs]
        cis = [D['intervals'][f'e_alpha|{cond}|B{B}'] for B in Bs]
        yerr = [[v - c[0] for v, c in zip(vals, cis)], [c[1] - v for v, c in zip(vals, cis)]]
        off = -0.06 if cond == 'hmm' else 0.06
        a.errorbar(xb + off, vals, yerr=yerr, fmt='-o', color=col, lw=1.6, ms=6, capsize=3, label=lab)
    a.axhline(1.0, color=MUTED, lw=0.8, ls='--', label='full token price (e_alpha = 1)')
    a.set_xticks(xb, [f'B={B}' for B in Bs])
    a.set_ylim(0, 1.1)
    a.set_title('(b) Target-share elasticity e_alpha rises as batch size shrinks (test, S+M)', fontsize=9, color=INK)
    a.set_xlabel('Batch size B (documents per optimizer step)', fontsize=8, color=MUTED)
    a.set_ylabel('e_alpha = -d ln T* / d ln alpha (held-out test, 95% CI)', fontsize=8, color=MUTED)
    a.legend(fontsize=8, frameon=False)
    apply_grid(a)

    # Panel (c): Gates G1-G5 forest plot
    a = ax[1, 0]
    names = ['G1', 'G2', 'G3', 'G4', 'G5']
    labels = [
        'G1 e_B(alpha=1)',
        'G2 hmm: B16 - B128',
        'G3 step vs tok RMSE red.',
        'G4 masked: B16 - B128',
        'G5 B128: val-tuned - 4x',
    ]
    y = np.arange(len(names))[::-1]
    for yi, g in zip(y, names):
        d = D[g]
        col = INK if d['verdict'] == 'SUPPORTED' else ('#b02a2a' if d['verdict'] == 'NOT_SUPPORTED' else MUTED)
        a.plot(d['ci95'], [yi, yi], color=col, lw=2.2)
        a.plot(d['value'], yi, 'o', color=col, ms=7)
        a.plot(d['per_seed'], [yi] * len(d['per_seed']), '|', color=col, ms=10, alpha=0.7)
    a.axvline(0.0, color=MUTED, lw=0.8)
    a.axvline(0.25, color=MUTED, lw=0.8, ls=':')
    a.set_yticks(y, labels)
    a.set_title('(c) Pre-registered gates G1-G5 (held-out test, 95% 2-stage CI, | = seeds)', fontsize=9, color=INK)
    a.set_xlabel('Gate estimate and 95% bootstrap interval (20,000 draws)', fontsize=8, color=MUTED)
    apply_grid(a)

    # Panel (d): Extended learning-rate sweep at B = 128
    a = ax[1, 1]
    mults = [0.25, 4, 8, 16, 32]
    xm = np.arange(len(mults))
    vals_m = [P.get(f'e_alpha|hmm|B128_x{m:g}') for m in mults]
    vals_m = [np.nan if v is None else float(v) for v in vals_m]
    a.plot(xm, vals_m, '-o', color='#eb6834', lw=1.8, ms=6, label='fixed LR multiplier (B=128)')
    a.axhline(P['e_alpha|hmm|B128_val_tuned'], color='#0d366b', lw=1.2, ls='--',
              label=f"validation-tuned ({f3(P['e_alpha|hmm|B128_val_tuned'])})")
    a.set_xticks(xm, [f'{m:g}x' for m in mults])
    a.set_ylim(0, 1.0)
    a.set_title('(d) Extended learning-rate grid [0.25x..32x] at B=128 (held-out test)', fontsize=9, color=INK)
    a.set_xlabel('Learning-rate multiplier relative to 13-GPU base rate', fontsize=8, color=MUTED)
    a.set_ylabel('e_alpha(hmm, B=128) over alpha in {0.10, 1.00}', fontsize=8, color=MUTED)
    a.legend(fontsize=8, frameon=False)
    apply_grid(a)

    fig.suptitle('Experiment 26: Batch-Size and Extended-LR Test of Step-Limited Dilution Elasticity',
                 fontsize=11, color=INK)
    fig.tight_layout()
    fig.savefig(path.with_suffix('.png'), dpi=160)
    fig.savefig(path.with_suffix('.pdf'))
    plt.close(fig)


def write_reports(G, A, M, P_sel, tab):
    P, D, R = A['point'], G['detail'], A['reported']
    V = G['verdicts']
    CI = D['intervals']
    L = []
    w = L.append
    w('# Results: Experiment 26, Batch-Size and Extended-LR Test of Step-Limited Dilution Elasticity')
    w('')
    w('**As of:** 12-01-2026.')
    w(f"**Data & splits:** Held-out `test` split (`n = 1,024` 128-token documents/target, `eval_seed = 20261020`, zero "
      f"overlap with `train` and `validation`); learning-rate choices use independent `validation` split (`n = 256` "
      f"documents/target, `val_seed = 20261201`); zero-shot law backtest fits at `B = 128` (`n = 72` runs) and "
      f"evaluates on held-out batch sizes `B in {{16, 64}}` (`n = 144` runs). Disclosed pilot (`48` runs on dedicated "
      f"`seed = 26919`, `hmm_n032_p1`) is excluded from all gated fits.")
    w(f"**Metric:** Data bill $T^\\star$ (tokens to reach held-out `test` learning error $\\varepsilon_{{\\text{{learn}}}} "
      f"\\le 0.10$ bits/token, range $[2^{{18}}, 2^{{26}}]$, lower is better; reference $0$ bits/token = exact "
      f"forward-algorithm Bayes limit).")
    w(f"**Uncertainty:** 95% percentile intervals from two-stage cluster bootstrap (`3` gated seeds `26101, 26202, "
      f"26303` x `2` targets/level across $n \\in \\{{8, 32\\}}$, `{D['bootstrap']['draws']:,}` draws, "
      f"`{D['bootstrap']['degenerate']}` degenerate; `p-val=n/a`).")
    w(f"**Models, harness & hardware:** Causal decoder-only transformers `S` (`3,159,552` non-embedding params) and "
      f"`M` (`25,220,096` non-embedding params), custom PyTorch launcher on `skampere1` GPUs 1, 2, 3, 4 (`NVIDIA "
      f"A100-SXM4-80GB`; `{M['grid']['runs']}` gated runs = `{M['grid']['gated_gpu_hours']}` summed job-slot hours (about 4 jobs time-share each GPU, so physical GPU-card-hours are about a quarter of this; the autopilot caps physical card-hours at 24.0) + "
      f"`{M['grid']['pilot_gpu_hours']}` pilot GPU-hours; `{M['grid']['verified']}/{M['grid']['runs']}` replay-verified; "
      f"statistical analysis: `no LLM, python on skampere1`).")
    w('')
    w('## Pre-Registered Gates (Equal Prominence)')
    w('')
    w('| Gate | Quantity (subtraction order in words) | Estimate | 95% CI | Per seed | Verdict | Predicted |')
    w('|---|---|---|---|---|---|---|')
    gate_labels = [
        ('G1', 'e_B(alpha=1): log-token slope on +ln B across B in {16, 64, 128}'),
        ('G2', 'e_alpha(hmm, B=16) minus e_alpha(hmm, B=128)'),
        ('G3', '1 - RMSE(step_law) / RMSE(token_law) on held-out B in {16, 64}'),
        ('G4', 'e_alpha(masked, B=16) minus e_alpha(masked, B=128)'),
        ('G5', 'B=128: e_alpha(hmm, validation-tuned [0.25x..32x]) minus e_alpha(hmm, fixed 4x)'),
    ]
    for gk, desc in gate_labels:
        d = D[gk]
        w(f"| **{gk}** | {desc} | {f3(d['value'])} | {interval(d['ci95'])} | "
          f"{', '.join(f3(x) for x in d['per_seed'])} | **{V[gk]}** | {PREDICTED[gk]} |")
    w('')
    w('![Experiment 26 results](batch_elasticity_results.png)')
    w('')
    w('## Elasticities Across Batch Sizes (Subgrid A, Held-Out Test, `n = 72` Runs per Fit)')
    w('')
    w('| Condition | B = 16 [95% CI] | B = 64 [95% CI] | B = 128 [95% CI] | B=16 minus B=128 [95% CI] |')
    w('|---|---|---|---|---|')
    w(f"| `hmm` | {f3(P['e_alpha|hmm|B16'])} {interval(CI['e_alpha|hmm|B16'])} | "
      f"{f3(P['e_alpha|hmm|B64'])} {interval(CI['e_alpha|hmm|B64'])} | "
      f"{f3(P['e_alpha|hmm|B128'])} {interval(CI['e_alpha|hmm|B128'])} | "
      f"{f3(D['G2']['value'])} {interval(D['G2']['ci95'])} |")
    w(f"| `masked` | {f3(P['e_alpha|masked|B16'])} {interval(CI['e_alpha|masked|B16'])} | "
      f"{f3(P['e_alpha|masked|B64'])} {interval(CI['e_alpha|masked|B64'])} | "
      f"{f3(P['e_alpha|masked|B128'])} {interval(CI['e_alpha|masked|B128'])} | "
      f"{f3(D['G4']['value'])} {interval(D['G4']['ci95'])} |")
    w('')
    w(f"- **Out-of-sample critical-batch law (`G3`):** Held-out $B \\in \\{{16, 64\\}}$ log-bill RMSE falls from "
      f"`{f3(P['G3_rmse_tok'])}` (`token_law`) to `{f3(P['G3_rmse_step'])}` (`step_law`), relative reduction "
      f"`{f3(D['G3']['value'])} {interval(D['G3']['ci95'])}`.")
    w(f"- **Disclosed pilot selections (`seed = 26919`, `hmm_n032_p1`):** `{json.dumps(P_sel['lr_selected'])}`.")
    w(f"- **Extended LR grid at `B = 128` (`[0.25x, 4x, 8x, 16x, 32x]`):** validation-tuned `e_alpha(hmm) = "
      f"{f3(P['e_alpha|hmm|B128_val_tuned'])}` vs fixed `4x = {f3(P['e_alpha|hmm|B128_x4'])}`; grid-edge settings "
      f"(`0.25x` or `32x`): `{len(R['val_lr_choice_at_grid_edge'])}/{len(R['val_lr_choice_B128'])}`.")
    w(f"- **Independent second-fitter check:** `{'AGREE' if R['independent_fit']['agree'] else 'DISAGREE'}` "
      f"(max relative difference `{R['independent_fit']['worst_relative']:.2e}`).")
    w('')
    w(f"**TLDR-end:** [the-difficulty-confound: Exp 26 results] Verdicts across {M['grid']['runs']} verified runs on "
      f"skampere1 GPUs 1–4: " + ', '.join(f'{k} {V[k]}' for k in ('G1', 'G2', 'G3', 'G4', 'G5')) + '.')

    (EXP / 'RESULTS_batch_elasticity.md').write_text('\n'.join(L) + '\n')
    (EXP / 'results.md').write_text('\n'.join(L) + '\n')


def write_sha256(res):
    files = {}
    for p in sorted(res.rglob('*')):
        if p.is_file() and p.name != 'verify_log.json':
            files[p.relative_to(EXP).as_posix()] = sha256_file(p)
    for name in ('PROTOCOL.md', 'PREDICTIONS.md', 'RESULTS_batch_elasticity.md',
                 'batch_elasticity_results.png', 'batch_elasticity_results.pdf', 'expt_v1/report26.py'):
        fp = EXP / name
        if fp.exists():
            files[name] = sha256_file(fp)
    (EXP / 'ARTIFACT_SHA256.json').write_text(json.dumps(dict(files=files), indent=1, sort_keys=True) + '\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--results', default=str(HERE / 'results'))
    a = ap.parse_args()
    res = Path(a.results)
    G, A, M, P_sel, tab = load(res)
    figures(G, A, tab, EXP / 'batch_elasticity_results')
    write_reports(G, A, M, P_sel, tab)
    write_sha256(res)
    print('wrote RESULTS_batch_elasticity.md, batch_elasticity_results.png/.pdf, ARTIFACT_SHA256.json', flush=True)


if __name__ == '__main__':
    main()
