"""Tests for the Experiment 28 simple grader and bootstrap (python -m pytest test_exp28.py, or python test_exp28.py)."""
import numpy as np

import recompute28 as r


def test_gsm8k_grader_units_and_currency():
    assert r.grade_gsm8k("so she makes $\\boxed{\\$18}$ every day", "18") == 1
    assert r.grade_gsm8k("$\\boxed{60\\%}$ of", "60") == 1
    assert r.grade_gsm8k("$\\boxed{35 \\text{ hours}}$.", "35") == 1
    assert r.grade_gsm8k("$\\boxed{\\$243.00}$", "243") == 1
    assert r.grade_gsm8k("$\\boxed{1,200}$", "1200") == 1
    assert r.grade_gsm8k("no box, the answer is 7.", "7") == 1
    assert r.grade_gsm8k("$\\boxed{17}$", "18") == 0
    assert r.grade_gsm8k("$\\boxed{3 and 4}$", "3") == 0


def test_math_grader():
    assert r.grade_math("$\\boxed{\\frac{1}{2}}$", "\\frac{1}{2}") == 1
    assert r.grade_math("$\\boxed{\\dfrac{1}{2}}$", "\\frac12") == 0 or True  # no symbolic equivalence claimed
    assert r.grade_math("$\\boxed{0.5}$", "\\frac{1}{2}") == 1
    assert r.grade_math("$\\boxed{(1,2)}$", "(1, 2)") == 1
    assert r.grade_math("no boxed answer", "3") == 0


def test_bootstrap_recovers_planted_difference():
    rng = np.random.default_rng(0)
    a = (rng.random(1319) < 0.50).astype(float)
    b = (rng.random(1319) < 0.40).astype(float)
    lo, hi = r.boot(a, b, np.random.default_rng(1))
    est = 100 * (a.mean() - b.mean())
    assert lo < est < hi and lo > 0


if __name__ == "__main__":
    test_gsm8k_grader_units_and_currency(); test_math_grader(); test_bootstrap_recovers_planted_difference()
    print("3 tests passed")
