"""Deterministic exact-Fraction pytest check for Exp 31 G6a Lean 4 identities.

Mirrors the two theorem families in lean/DifficultyInvariance.lean:
  1. Shared exposure non-identifiability (logit_eq_effDiff, matLL_depends_only_on_effDiff,
     exposure_not_identified): exact Fraction arithmetic confirms identical logits/likelihoods
     under the reparameterization c'_j = c_j - gamma*E(t_j)/a_j + gamma'*E(t_j)/a_j, AND
     confirms claimed-false shifts (where effDiff changes or exposure varies across groups
     without reparameterizing c) break invariance.
  2. Rasch M-step score-order monotonicity (scoreFn_strictAnti, difficulty_order_opposite_to_score):
     strict monotonicity of sigmoid and scoreFn, and counterexample failing when tau^2 <= 0 or
     when order is reversed.
"""
from fractions import Fraction
import math
import random


def logit_frac(a: Fraction, theta: Fraction, c: Fraction, gamma: Fraction, x: Fraction) -> Fraction:
    return a * (theta - c) + gamma * x


def eff_diff_frac(a: Fraction, c: Fraction, gamma: Fraction, x: Fraction) -> Fraction:
    return c - (gamma * x) / a


def sig(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-x))


def score_fn(weights, thetas, tau2: float, b: float) -> float:
    return sum(w * sig(th - b) for w, th in zip(weights, thetas)) - b / tau2


def test_logit_eq_effdiff_exact_fraction():
    rng = random.Random(20261211)
    for _ in range(200):
        a = Fraction(rng.choice([-5, -3, -2, -1, 1, 2, 3, 5]), rng.choice([1, 2, 4]))
        theta = Fraction(rng.randint(-10, 10), 4)
        c = Fraction(rng.randint(-10, 10), 4)
        gamma = Fraction(rng.randint(-8, 8), 4)
        x = Fraction(rng.randint(-6, 6), 3)
        lhs = logit_frac(a, theta, c, gamma, x)
        rhs = a * (theta - eff_diff_frac(a, c, gamma, x))
        assert lhs == rhs


def test_exposure_not_identified_exact_reparameterization():
    rng = random.Random(20261225)
    thetas = [Fraction(k, 2) for k in range(-4, 5)]
    a = [Fraction(1, 1), Fraction(3, 2), Fraction(2, 1), Fraction(5, 4)]
    c = [Fraction(-1, 2), Fraction(1, 4), Fraction(3, 4), Fraction(0, 1)]
    types = [0, 0, 1, 1]
    E = {0: Fraction(9, 10), 1: Fraction(1, 10)}
    gamma = Fraction(3, 2)

    for gamma_prime in [Fraction(0, 1), Fraction(-2, 1), Fraction(7, 3)]:
        c_prime = [
            c[j] - gamma * E[types[j]] / a[j] + gamma_prime * E[types[j]] / a[j]
            for j in range(len(a))
        ]
        for j in range(len(a)):
            assert eff_diff_frac(a[j], c[j], gamma, E[types[j]]) == eff_diff_frac(
                a[j], c_prime[j], gamma_prime, E[types[j]]
            )
            for th in thetas:
                assert logit_frac(a[j], th, c[j], gamma, E[types[j]]) == logit_frac(
                    a[j], th, c_prime[j], gamma_prime, E[types[j]]
                )


def test_claimed_false_cross_mixture_invariance_fails():
    """Claimed-false case: when two groups have different exposure E1 != E2 and gamma != 0,
    holding item difficulty c fixed yields DIFFERENT effective difficulties and logits."""
    a = Fraction(1, 1)
    c = Fraction(1, 2)
    gamma = Fraction(2, 1)
    E_group1 = Fraction(1, 10)
    E_group2 = Fraction(9, 10)
    eff1 = eff_diff_frac(a, c, gamma, E_group1)
    eff2 = eff_diff_frac(a, c, gamma, E_group2)
    assert eff1 != eff2
    assert eff1 - eff2 == Fraction(8, 5)
    assert logit_frac(a, Fraction(0, 1), c, gamma, E_group1) != logit_frac(
        a, Fraction(0, 1), c, gamma, E_group2
    )


def test_rasch_score_order_opposite_to_difficulty_and_counterexample():
    weights = [0.1, 0.25, 0.3, 0.25, 0.1]
    thetas = [-2.0, -1.0, 0.0, 1.0, 2.0]
    tau2 = 4.0
    grid = [-3.0, -1.5, -0.5, 0.0, 0.5, 1.5, 3.0]
    vals = [score_fn(weights, thetas, tau2, b) for b in grid]
    # Strictly decreasing in b -> higher score implies strictly smaller difficulty
    for i in range(len(grid) - 1):
        assert vals[i] > vals[i + 1]
    # Claimed-false case: with negative ridge tau2 = -0.5, scoreFn need not be strictly decreasing
    # (b/tau2 becomes +2b, making scoreFn strictly increasing for large |b|)
    assert score_fn(weights, thetas, -0.5, 10.0) > score_fn(weights, thetas, -0.5, 0.0)
