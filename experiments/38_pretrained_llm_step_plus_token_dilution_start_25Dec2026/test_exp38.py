"""Deterministic unit tests for Experiment 38 threshold crossing & zero-leakage grid contract."""
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import analyze38 as A38  # noqa: E402


def test_crossing_tstar_log_linear_and_censoring():
    # Exact log-linear crossing midway between T=100 (nll=0.80) and T=400 (nll=0.60) -> eps=0.70 -> T*=200
    rows = [
        {"tokens": 0, "test_nll": 1.00},
        {"tokens": 100, "test_nll": 0.80},
        {"tokens": 400, "test_nll": 0.60},
    ]
    t, c = A38.crossing_tstar(rows, eps=0.70, t_cap=1000.0)
    assert c == 0
    assert abs(t - 200.0) < 1e-9

    # Right-censored when never reaching eps
    rows_cens = [
        {"tokens": 0, "test_nll": 1.00},
        {"tokens": 500, "test_nll": 0.75},
    ]
    t2, c2 = A38.crossing_tstar(rows_cens, eps=0.70, t_cap=1000.0)
    assert c2 == 1 and t2 == 1000.0


def test_exact_integer_target_counts_and_seed_disjointness():
    pilot_seed = 38000
    assert pilot_seed not in A38.SEEDS
    for B in A38.BS:
        for alpha in (1.0, 0.50, 0.25, 0.125):
            assert abs(B * alpha - round(B * alpha)) < 1e-12
            assert B % 2 == 0
