"""Exact rational (fractions.Fraction) verification & counterexamples for IdentifiabilityLaw.lean."""
from fractions import Fraction


def T_star(S: Fraction, B: Fraction, T1: Fraction, alpha: Fraction) -> Fraction:
    return S * B + T1 / alpha


def e_alpha(S: Fraction, B: Fraction, T1: Fraction, alpha: Fraction) -> Fraction:
    return (T1 / alpha) / T_star(S, B, T1, alpha)


def e_B(S: Fraction, B: Fraction, T1: Fraction, alpha: Fraction) -> Fraction:
    return (S * B) / T_star(S, B, T1, alpha)


def solve_two_point(B1: Fraction, a1: Fraction, y1: Fraction, B2: Fraction, a2: Fraction, y2: Fraction):
    x1, x2 = a1 * B1, a2 * B2
    assert x1 != x2
    S = (a1 * y1 - a2 * y2) / (x1 - x2)
    T1 = a1 * (y1 - S * B1)
    return S, T1


def test_T6_sensitivity_ratio_and_amplification():
    for S in [Fraction(100_000), Fraction(150_000)]:
        for T1 in [Fraction(500_000), Fraction(2_000_000)]:
            for B in [Fraction(16), Fraction(64), Fraction(128)]:
                for a in [Fraction(1, 10), Fraction(1, 4), Fraction(1)]:
                    u = (a * S * B) / T1
                    ea = e_alpha(S, B, T1, a)
                    eb = e_B(S, B, T1, a)
                    assert eb / ea == u
                    assert Fraction(1) / ea == Fraction(1) + u


def test_T7_two_point_unique_identification_and_degenerate_counterexample():
    S_true = Fraction(148_049)
    T1_true = Fraction(1_190_874)
    # Non-degenerate two-batch anchor (B1=16, a1=1/10) and (B2=128, a2=1)
    y1 = T_star(S_true, Fraction(16), T1_true, Fraction(1, 10))
    y2 = T_star(S_true, Fraction(128), T1_true, Fraction(1))
    S_hat, T1_hat = solve_two_point(Fraction(16), Fraction(1, 10), y1, Fraction(128), Fraction(1), y2)
    assert S_hat == S_true and T1_hat == T1_true

    # Counterexample when a1*B1 == a2*B2 (e.g., B1=16, a1=1 vs B2=64, a2=1/4): non-unique!
    B1, a1 = Fraction(16), Fraction(1)
    B2, a2 = Fraction(64), Fraction(1, 4)
    assert a1 * B1 == a2 * B2
    # Two distinct (S, T1) pairs produce identical bills at (16, 1) and (64, 1/4)
    S_alt = S_true + Fraction(10_000)
    T1_alt = T1_true - Fraction(160_000)
    assert T_star(S_true, B1, T1_true, a1) == T_star(S_alt, B1, T1_alt, a1)
    assert T_star(S_true, B2, T1_true, a2) == T_star(S_alt, B2, T1_alt, a2)
