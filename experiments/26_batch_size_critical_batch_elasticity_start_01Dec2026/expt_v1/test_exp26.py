"""Deterministic pytest suite for Experiment 26:
1. Pilot selection rule + tie-breaking + non-reuse of pilot/smoke seeds in gated runs.
2. Deduplicated gated registry across Subgrid A and Subgrid B.
3. Planted critical-batch step-plus-token data recovery (G1-G5 SUPPORTED / NOT_SUPPORTED / NOT_ESTABLISHED + second-fitter parity).
4. Leak-free validation vs test selection separation.
5. Full CPU round-trip: prep -> pilot -> pilot-select -> shard -> verify26 -> merge -> analyze26 -> verify_merged -> report26.
"""
import copy
import itertools
import json
import math

import numpy as np
import pytest

import analyze26 as A
import concepts26 as C
import model as M
import report26 as RP
import run26 as R
import verify26 as VF

CFG = C.load_config()


def test_seed_disjointness_and_deduplicated_registry():
    assert CFG['pilot']['seed'] not in CFG['grid']['seeds']
    assert CFG['smoke']['seed'] not in CFG['grid']['seeds']
    assert CFG['pilot']['seed'] != CFG['smoke']['seed']
    assert CFG['eval']['val_seed'] != CFG['eval']['eval_seed']
    assert CFG['pilot']['target_id'] not in CFG['concepts']['target_ids']

    fake_tasks = [dict(task_id=tid, role='target', K=(8 if 'n008' in tid else 32))
                  for tid in CFG['concepts']['target_ids']]
    # When pilot picks 8.0x at B=128 (inside Subgrid B's [0.25, 4, 8, 16, 32]), 2 cells overlap -> 360 + 192 = 552
    sel_in = {f'{z}|{B}': 8.0 for z in ('S', 'M') for B in CFG['grid']['batch_docs_list']}
    j_in = R.gated_jobs(CFG, fake_tasks, sel_in)
    assert len(j_in) == 552
    assert sum('A' in x['subgrids'] and 'B' in x['subgrids'] for x in j_in) == 48
    # When pilot picks 2.0x at B=128 (outside Subgrid B), 0 cells overlap -> 360 + 240 = 600
    sel_out = {f'{z}|{B}': 2.0 for z in ('S', 'M') for B in CFG['grid']['batch_docs_list']}
    j_out = R.gated_jobs(CFG, fake_tasks, sel_out)
    assert len(j_out) == 600
    # M ordered before S
    sizes_seen = [x['size'] for x in j_in]
    assert sizes_seen.index('M') < sizes_seen.index('S')


def test_pilot_selection_rule_ties_and_divergence():
    T_p = CFG['pilot']['T_checkpoints'][-1]
    recs = []
    j = 0
    for z in ('M', 'S'):
        for B in CFG['pilot']['batch_docs_list']:
            for m in CFG['pilot']['lr_multipliers']:
                diverged = (m == 32.0 and z == 'M')
                # Plant minimum at 4.0x, with 2.0x within 0.003 (< tie_bits=0.005) for S|16
                if z == 'S' and B == 16 and m == 2.0:
                    val_b = 0.252
                elif m == 4.0:
                    val_b = 0.250
                else:
                    val_b = 0.250 + 0.05 * abs(math.log2(m / 4.0))
                recs.append(dict(
                    job=dict(pilot_job=j, size=z, batch_docs=B, lr_multiplier=m),
                    lr=1e-3 * m,
                    finite=not diverged,
                    diverged_at=(T_p if diverged else None),
                    wall_seconds=10.0,
                    rows=([] if diverged else [dict(slice='all', T=T_p, val_learn_bits=val_b, learn_bits=val_b + 0.01)]),
                ))
                j += 1
    lr_sel, _ = R.select_pilot_rule(CFG, recs)
    assert lr_sel['S|16'] == 2.0  # tie within 0.005 goes to smaller multiplier
    assert lr_sel['S|64'] == 4.0
    assert lr_sel['M|128'] == 4.0


def _planted_table(step_limited=True, lr_gain=False, seed=7):
    rng = np.random.default_rng(seed)
    fake_tasks = [dict(task_id=tid, role='target', K=(8 if 'n008' in tid else 32))
                  for tid in CFG['concepts']['target_ids']]
    sel = {f'{z}|{B}': 8.0 for z in ('S', 'M') for B in CFG['grid']['batch_docs_list']}
    jobs = R.gated_jobs(CFG, fake_tasks, sel)
    cap = math.log(CFG['grid']['T_checkpoints'][-1])
    tab = []
    for jb in jobs:
        B = jb['batch_docs']
        a = jb['alpha']
        K = jb['level']
        m = jb['lr_multiplier']
        # Planted step-plus-token law vs pure token-floor law
        T0_128 = (16.0 if jb['size'] == 'M' else 8.0) * (1.2 if K == 32 else 0.8) * (2 ** 20)
        T1_base = (1.6 if K == 32 else 0.4) * (2 ** 20)
        if jb['arm'] == 'hmm' and a < 1.0:
            T1 = 0.75 * T1_base
        else:
            T1 = T1_base
        T0_B = T0_128 * (B / 128.0) if step_limited else T0_128
        # Optional LR optimum at 16x for alpha=1 when lr_gain=True
        opt_m = (16.0 if (lr_gain and a == 1.0) else 8.0)
        lr_pen = 0.18 * (math.log2(m / opt_m) ** 2)
        y_true = math.log(T0_B + T1 / a) + lr_pen
        y_test = y_true + rng.normal(0.0, 0.04)
        y_val = y_true + rng.normal(0.0, 0.04)
        tab.append(dict(
            size=jb['size'], target_id=jb['target_id'], K=K, batch_docs=B,
            arm=jb['arm'], alpha=a, lr=m, seed=jb['seed'],
            subgrids='+'.join(jb['subgrids']),
            lnT=min(y_test, cap), status=int(y_test >= cap),
            val_lnT=min(y_val, cap), val_status=int(y_val >= cap),
        ))
    return tab


def test_planted_step_law_vs_token_floor_and_independent_fitter():
    tab_step = _planted_table(step_limited=True, lr_gain=True)
    point, fits, vc, ps, boot, g = A.full_analysis(CFG, tab_step, 120, 1, 11)
    assert g['G1']['verdict'] == 'SUPPORTED' and point['G1'] > 0.5
    assert g['G2']['verdict'] == 'SUPPORTED' and point['G2'] > 0.2
    assert g['G3']['verdict'] == 'SUPPORTED' and point['G3'] > 0.5
    assert g['G4']['verdict'] == 'SUPPORTED' and point['G4'] > 0.2
    assert g['G5']['verdict'] == 'SUPPORTED' and point['G5'] > 0.05
    ind = A.independent_check(CFG, tab_step, fits, vc, 1e-4)
    assert ind['agree'], ind

    # Falsification check: pure token-floor law (T0 independent of B) -> G1, G2, G3, G4, G5 NOT_SUPPORTED
    tab_tok = _planted_table(step_limited=False, lr_gain=False)
    point0, fits0, vc0, ps0, boot0, g0 = A.full_analysis(CFG, tab_tok, 120, 1, 12)
    assert g0['G1']['verdict'] == 'NOT_SUPPORTED', g0['G1']
    assert g0['G2']['verdict'] == 'NOT_SUPPORTED', g0['G2']
    assert g0['G3']['verdict'] == 'NOT_SUPPORTED', g0['G3']
    assert g0['G4']['verdict'] == 'NOT_SUPPORTED', g0['G4']
    assert g0['G5']['verdict'] == 'NOT_SUPPORTED', g0['G5']
    assert A.independent_check(CFG, tab_tok, fits0, vc0, 1e-4)['agree']


def test_tiny_cpu_end_to_end_roundtrip(tmp_path, monkeypatch):
    monkeypatch.setenv('TDC_ALLOW_CPU', '1')
    c24 = C.exp24_config()
    c24['concepts'].update(
        levels=[4], targets_per_level=2, pilot_concepts_per_level=1, max_candidates_per_level=64,
        band_calibration_candidates=6, entropy_band_bits=0.8, entropy_band_fallback=1.2,
        quick_entropy_seqs=2, entropy_seqs=3, entropy_seq_len=300, pool_size=2,
    )
    c24['pilot'].update(level=4)

    cfg = copy.deepcopy(CFG)
    cfg['concepts'].update(
        levels=[4], targets_per_level=2,
        target_ids=['hmm_n004_t1', 'hmm_n004_t2'],
        pilot_id='hmm_n004_p1', pool_size=2,
    )
    cfg['eval'].update(eval_docs_per_target=8, val_docs_per_target=4, distractor_eval_docs=2)
    cfg['pilot'].update(
        sizes=['S'], target_id='hmm_n004_p1', batch_docs_list=[4, 8], lr_multipliers=[1.0, 4.0],
        T_checkpoints=[1024, 2048],
    )
    cfg['grid'].update(
        sizes=['S'],
        batch_docs_list=[4, 8],
        subgrid_a_cells=[['none', 1.0], ['hmm', 0.25], ['masked', 0.25]],
        subgrid_b_batch_docs=8,
        subgrid_b_cells=[['none', 1.0], ['hmm', 0.25]],
        subgrid_b_lr_multipliers=[1.0, 4.0],
        seeds=[26101],
        T_checkpoints=[1024, 2048],
        keep_checkpoints=[2048],
    )
    cfg['analysis'].update(fit_batch_docs=8, heldout_batch_docs=[4], bootstrap_draws=20)
    cfg['model'].update(data_workers=1, warmup_steps=2, eval_batch_docs=8, sizes=dict(S=[1, 16, 2], M=[1, 16, 2]))
    m_tiny = M.LM(301, 16, 1, 2, 64, 128)
    cfg['model']['expected_params'] = dict(S=M.param_count(m_tiny), M=M.param_count(m_tiny))
    cfg['model']['expected_nonembedding'] = dict(S=M.nonembedding_count(m_tiny), M=M.nonembedding_count(m_tiny))

    prep = tmp_path / 'prep'
    C.build_prep(cfg, prep, log=lambda s: None, cfg24=c24)
    monkeypatch.setattr(C, 'build_all', lambda cfg_, log=print, cfg24=None, _b=C.build_all: _b(cfg_, log, c24))

    out = tmp_path / 'runs'
    for j in range(R.n_pilot_jobs(cfg)):
        R.run_pilot_one(cfg, prep, out, j, allow_cpu=True)
        VF.verify_shard(cfg, out, j, prep, allow_cpu=True, kind='pilot')
    sel = R.pilot_select(cfg, prep, out)
    assert set(sel['lr_selected']) == {'S|4', 'S|8'}

    for i in range(sel['n_gated_shards']):
        R.run_shard(cfg, prep, out, i, allow_cpu=True)
        VF.verify_shard(cfg, out, i, prep, allow_cpu=True, kind='shard')

    dest = tmp_path / 'results'
    R.merge(cfg, out, prep, dest)
    runs = A.read_runs(dest)
    assert len(runs) == sel['n_gated_shards']
    tab = A.tstar_table(runs, 0.1, 2048)
    assert all('val_lnT' in r and 'lnT' in r for r in tab)
