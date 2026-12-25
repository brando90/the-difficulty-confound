"""Exact rational (fractions.Fraction) verification & counterexamples for StepPlusTokenLaw.lean."""
from fractions import Fraction
import pytest


def T_step(S0: Fraction, L: Fraction, B: Fraction) -> Fraction:
    return S0 * L * B


def T_tok(T1: Fraction, alpha: Fraction) -> Fraction:
    return T1 / alpha


def T_star(S0: Fraction, L: Fraction, B: Fraction, T1: Fraction, alpha: Fraction) -> Fraction:
    return T_step(S0, L, B) + T_tok(T1, alpha)


def e_alpha(S0: Fraction, L: Fraction, B: Fraction, T1: Fraction, alpha: Fraction) -> Fraction:
    return T_tok(T1, alpha) / T_star(S0, L, B, T1, alpha)


def e_B(S0: Fraction, L: Fraction, B: Fraction, T1: Fraction, alpha: Fraction) -> Fraction:
    return T_step(S0, L, B) / T_star(S0, L, B, T1, alpha)


def alpha_c(S0: Fraction, L: Fraction, B: Fraction, T1: Fraction) -> Fraction:
    return T1 / T_step(S0, L, B)


GRID_S0 = [Fraction(50), Fraction(200), Fraction(1000)]
GRID_L = [Fraction(256), Fraction(1024)]
GRID_B = [Fraction(16), Fraction(64), Fraction(128)]
GRID_T1 = [Fraction(100_000), Fraction(2_000_000)]
GRID_ALPHA = [Fraction(1, 20), Fraction(1, 10), Fraction(1, 5), Fraction(1, 2), Fraction(1)]


def test_T1_and_T2_unit_interval_and_duality():
    for S0 in GRID_S0:
        for L in GRID_L:
            for B in GRID_B:
                for T1 in GRID_T1:
                    for alpha in GRID_ALPHA:
                        ea = e_alpha(S0, L, B, T1, alpha)
                        eb = e_B(S0, L, B, T1, alpha)
                        assert Fraction(0) < ea < Fraction(1)
                        assert Fraction(0) < eb < Fraction(1)
                        assert ea + eb == Fraction(1)


def test_T3_strict_batch_and_share_monotonicity():
    for S0 in GRID_S0:
        for L in GRID_L:
            for T1 in GRID_T1:
                for alpha in GRID_ALPHA:
                    for b1, b2 in zip(GRID_B, GRID_B[1:]):
                        assert e_alpha(S0, L, b2, T1, alpha) < e_alpha(S0, L, b1, T1, alpha)
                for B in GRID_B:
                    for a1, a2 in zip(GRID_ALPHA, GRID_ALPHA[1:]):
                        assert e_alpha(S0, L, B, T1, a2) < e_alpha(S0, L, B, T1, a1)


def test_T4_crossover_regime_and_counterexamples():
    half = Fraction(1, 2)
    for S0 in GRID_S0:
        for L in GRID_L:
            for B in GRID_B:
                for T1 in GRID_T1:
                    ac = alpha_c(S0, L, B, T1)
                    assert e_alpha(S0, L, B, T1, ac) == half
                    # Above crossover -> strictly step-limited (e_alpha < 1/2)
                    assert e_alpha(S0, L, B, T1, ac * Fraction(3, 2)) < half
                    # Below crossover -> strictly token-limited (e_alpha > 1/2)
                    assert e_alpha(S0, L, B, T1, ac * Fraction(2, 3)) > half
                    # Claimed-false counterexample: e_alpha < 1/2 fails when alpha <= alpha_c
                    assert not (e_alpha(S0, L, B, T1, ac) < half)
                    assert not (e_alpha(S0, L, B, T1, ac * Fraction(1, 2)) < half)


def test_T5_universal_master_collapse():
    for S0 in GRID_S0:
        for L in GRID_L:
            for B in GRID_B:
                for T1 in GRID_T1:
                    for alpha in GRID_ALPHA:
                        ac = alpha_c(S0, L, B, T1)
                        u = alpha / ac
                        assert T_star(S0, L, B, T1, alpha) / T_step(S0, L, B) == Fraction(1) + Fraction(1) / u
                        assert e_alpha(S0, L, B, T1, alpha) == Fraction(1) / (Fraction(1) + u)
