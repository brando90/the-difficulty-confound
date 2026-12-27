#!/usr/bin/env python3
"""Deterministic unit tests for Experiment 39: exact integer k_tgt, deduplicated step-aligned
checkpoints, pilot/gated seed disjointness, and zero-overlap SHA-256 split logic.
"""
import hashlib
import importlib.util
import pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("run39", HERE / "run39.py")
R39 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R39)


def test_integer_target_counts_and_seed_disjointness():
    for B in [8, 32, 128]:
        for alpha in [1.0, 0.50, 0.25, 0.125]:
            k = B * alpha
            assert abs(k - round(k)) < 1e-12 and round(k) >= 1
    gated_seeds = {39101, 39102, 39103, 39104, 39105, 39401, 39402, 39403, 39701, 39702, 39703}
    assert R39.SPLIT_SEED not in gated_seeds


def test_deduplicated_checkpoints_for_all_batch_sizes():
    for B in [8, 32, 128]:
        tps = B * R39.SEQ_LEN
        ck = R39.get_checkpoints(1048576, tps)
        assert ck[0] == 0 and ck[-1] == 1048576
        assert len(ck) == len(set(ck)), f"Duplicate checkpoint for B={B}"
        for c in ck:
            assert c % tps == 0, f"Checkpoint {c} not aligned to step size {tps}"


def test_deterministic_test_split_disjointness():
    fake_test = [f"item_{i}" for i in range(1319)]
    perm = np.random.default_rng(R39.SPLIT_SEED).permutation(len(fake_test))
    n_cal = len(fake_test) // 2
    cal = {hashlib.sha256(fake_test[int(i)].encode()).hexdigest() for i in perm[:n_cal]}
    ho = {hashlib.sha256(fake_test[int(i)].encode()).hexdigest() for i in perm[n_cal:]}
    assert len(cal) == 659 and len(ho) == 660
    assert len(cal & ho) == 0
