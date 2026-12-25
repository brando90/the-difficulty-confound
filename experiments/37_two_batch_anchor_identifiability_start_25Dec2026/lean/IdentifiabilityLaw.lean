/-!
# Step-Saturated Identifiability & Two-Point Algebraic Identification (Pure Lean 4)

Constructive formalization over positive rationals `PosRat` (zero external dependencies,
zero `sorry`, standard axioms only) proving:
  - T6a: e_B / e_alpha = u
  - T6b: 1 / e_alpha = 1 + u  (step-saturated (1+u)-fold error amplification for T1)
  - T7:  Two-point unique identification of (S, T1) whenever alpha1 * B1 != alpha2 * B2.
-/

namespace IdentifiabilityLaw

structure PosRat where
  num : Nat
  den : Nat
  hnum : 0 < num
  hden : 0 < den

namespace PosRat

def equiv (a b : PosRat) : Prop := a.num * b.den = b.num * a.den
def lt (a b : PosRat) : Prop := a.num * b.den < b.num * a.den

infix:50 " ≈ " => PosRat.equiv
infix:50 " ≺ " => PosRat.lt

def one : PosRat := ⟨1, 1, Nat.zero_lt_one, Nat.zero_lt_one⟩

def add (a b : PosRat) : PosRat :=
  ⟨a.num * b.den + b.num * a.den, a.den * b.den,
    Nat.add_pos_left (Nat.mul_pos a.hnum b.hden) _,
    Nat.mul_pos a.hden b.hden⟩

def mul (a b : PosRat) : PosRat :=
  ⟨a.num * b.num, a.den * b.den,
    Nat.mul_pos a.hnum b.hnum,
    Nat.mul_pos a.hden b.hden⟩

def div (a b : PosRat) : PosRat :=
  ⟨a.num * b.den, a.den * b.num,
    Nat.mul_pos a.hnum b.hden,
    Nat.mul_pos a.hden b.hnum⟩

instance : Add PosRat := ⟨PosRat.add⟩
instance : Mul PosRat := ⟨PosRat.mul⟩
instance : Div PosRat := ⟨PosRat.div⟩

private theorem equiv_symm {a b : PosRat} (h : a ≈ b) : b ≈ a := h.symm

private theorem mul_right_cancel_equiv {a b c : PosRat} (h : a * c ≈ b * c) : a ≈ b := by
  show a.num * b.den = b.num * a.den
  have h0 : (a.num * c.num) * (b.den * c.den) = (b.num * c.num) * (a.den * c.den) := h
  have h1 : (a.num * b.den) * (c.num * c.den) = (b.num * a.den) * (c.num * c.den) := by
    have hl : (a.num * c.num) * (b.den * c.den) = (a.num * b.den) * (c.num * c.den) := by ac_rfl
    have hr : (b.num * c.num) * (a.den * c.den) = (b.num * a.den) * (c.num * c.den) := by ac_rfl
    rw [← hl, ← hr, h0]
  exact Nat.eq_of_mul_eq_mul_right (Nat.mul_pos c.hnum c.hden) h1

/-- Core algebraic cancellation on natural numbers:
    if `s1 * x1 + s2 * x2 = s2 * x1 + s1 * x2` and `x1 ≠ x2`, then `s1 = s2`. -/
private theorem nat_two_point_slope {s1 s2 x1 x2 : Nat}
    (h : s1 * x1 + s2 * x2 = s2 * x1 + s1 * x2) (hne : x1 ≠ x2) : s1 = s2 := by
  cases Nat.lt_or_gt_of_ne hne with
  | inl hlt =>
    have hd : 0 < x2 - x1 := Nat.sub_pos_of_lt hlt
    have hx : x1 + (x2 - x1) = x2 := Nat.add_sub_of_le (Nat.le_of_lt hlt)
    rw [← hx, Nat.mul_add, Nat.mul_add] at h
    have h1 : (s1 * x1 + s2 * x1) + s2 * (x2 - x1) = (s1 * x1 + s2 * x1) + s1 * (x2 - x1) := by
      have hl : s1 * x1 + (s2 * x1 + s2 * (x2 - x1)) = (s1 * x1 + s2 * x1) + s2 * (x2 - x1) := by ac_rfl
      have hr : s2 * x1 + (s1 * x1 + s1 * (x2 - x1)) = (s1 * x1 + s2 * x1) + s1 * (x2 - x1) := by ac_rfl
      rw [← hl, ← hr, h]
    have h2 : s2 * (x2 - x1) = s1 * (x2 - x1) := Nat.add_left_cancel h1
    exact (Nat.eq_of_mul_eq_mul_right hd h2).symm
  | inr hgt =>
    have hd : 0 < x1 - x2 := Nat.sub_pos_of_lt hgt
    have hx : x2 + (x1 - x2) = x1 := Nat.add_sub_of_le (Nat.le_of_lt hgt)
    rw [← hx, Nat.mul_add, Nat.mul_add] at h
    have h1 : (s1 * x2 + s2 * x2) + s1 * (x1 - x2) = (s1 * x2 + s2 * x2) + s2 * (x1 - x2) := by
      have hl : (s1 * x2 + s1 * (x1 - x2)) + s2 * x2 = (s1 * x2 + s2 * x2) + s1 * (x1 - x2) := by ac_rfl
      have hr : (s2 * x2 + s2 * (x1 - x2)) + s1 * x2 = (s1 * x2 + s2 * x2) + s2 * (x1 - x2) := by ac_rfl
      rw [← hl, ← hr, h]
    have h2 : s1 * (x1 - x2) = s2 * (x1 - x2) := Nat.add_left_cancel h1
    exact Nat.eq_of_mul_eq_mul_right hd h2

/-- Helper: `S1 * x1 + T1 ≈ S2 * x1 + T2` and `S1 * x2 + T1 ≈ S2 * x2 + T2` with `¬ (x1 ≈ x2)`
    implies `S1 ≈ S2` and `T1 ≈ T2`. -/
theorem linear_two_point_unique (S1 S2 T1 T2 x1 x2 : PosRat)
    (h1 : (S1 * x1 + T1) ≈ (S2 * x1 + T2))
    (h2 : (S1 * x2 + T1) ≈ (S2 * x2 + T2))
    (hne : ¬ (x1 ≈ x2)) :
    (S1 ≈ S2) ∧ (T1 ≈ T2) := by
  -- Clear all denominators into a single common Nat scale
  have heq1 : (S1.num * S2.den) * (x1.num * x2.den) * (T1.den * T2.den) +
              (T1.num * T2.den) * (S1.den * S2.den * x1.den * x2.den) =
              (S2.num * S1.den) * (x1.num * x2.den) * (T1.den * T2.den) +
              (T2.num * T1.den) * (S1.den * S2.den * x1.den * x2.den) := by
    have h1' : (S1.num * x1.num * T1.den + T1.num * (S1.den * x1.den)) * (S2.den * x1.den * T2.den) =
               (S2.num * x1.num * T2.den + T2.num * (S2.den * x1.den)) * (S1.den * x1.den * T1.den) := h1
    have h1m := congrArg (· * x2.den) h1'
    simp only [Nat.add_mul] at h1m
    have hl : (S1.num * x1.num * T1.den * (S2.den * x1.den * T2.den) * x2.den) +
              (T1.num * (S1.den * x1.den) * (S2.den * x1.den * T2.den) * x2.den) =
              ((S1.num * S2.den) * (x1.num * x2.den) * (T1.den * T2.den) +
               (T1.num * T2.den) * (S1.den * S2.den * x1.den * x2.den)) * x1.den := by
      rw [Nat.add_mul]; congr 1 <;> ac_rfl
    have hr : (S2.num * x1.num * T2.den * (S1.den * x1.den * T1.den) * x2.den) +
              (T2.num * (S2.den * x1.den) * (S1.den * x1.den * T1.den) * x2.den) =
              ((S2.num * S1.den) * (x1.num * x2.den) * (T1.den * T2.den) +
               (T2.num * T1.den) * (S1.den * S2.den * x1.den * x2.den)) * x1.den := by
      rw [Nat.add_mul]; congr 1 <;> ac_rfl
    rw [hl, hr] at h1m
    exact Nat.eq_of_mul_eq_mul_right x1.hden h1m
  have heq2 : (S1.num * S2.den) * (x2.num * x1.den) * (T1.den * T2.den) +
              (T1.num * T2.den) * (S1.den * S2.den * x1.den * x2.den) =
              (S2.num * S1.den) * (x2.num * x1.den) * (T1.den * T2.den) +
              (T2.num * T1.den) * (S1.den * S2.den * x1.den * x2.den) := by
    have h2' : (S1.num * x2.num * T1.den + T1.num * (S1.den * x2.den)) * (S2.den * x2.den * T2.den) =
               (S2.num * x2.num * T2.den + T2.num * (S2.den * x2.den)) * (S1.den * x2.den * T1.den) := h2
    have h2m := congrArg (· * x1.den) h2'
    simp only [Nat.add_mul] at h2m
    have hl : (S1.num * x2.num * T1.den * (S2.den * x2.den * T2.den) * x1.den) +
              (T1.num * (S1.den * x2.den) * (S2.den * x2.den * T2.den) * x1.den) =
              ((S1.num * S2.den) * (x2.num * x1.den) * (T1.den * T2.den) +
               (T1.num * T2.den) * (S1.den * S2.den * x1.den * x2.den)) * x2.den := by
      rw [Nat.add_mul]; congr 1 <;> ac_rfl
    have hr : (S2.num * x2.num * T2.den * (S1.den * x2.den * T1.den) * x1.den) +
              (T2.num * (S2.den * x2.den) * (S1.den * x2.den * T1.den) * x1.den) =
              ((S2.num * S1.den) * (x2.num * x1.den) * (T1.den * T2.den) +
               (T2.num * T1.den) * (S1.den * S2.den * x1.den * x2.den)) * x2.den := by
      rw [Nat.add_mul]; congr 1 <;> ac_rfl
    rw [hl, hr] at h2m
    exact Nat.eq_of_mul_eq_mul_right x2.hden h2m
  let A1 := (S1.num * S2.den) * (T1.den * T2.den)
  let A2 := (S2.num * S1.den) * (T1.den * T2.den)
  let X1 := x1.num * x2.den
  let X2 := x2.num * x1.den
  let C1 := (T1.num * T2.den) * (S1.den * S2.den * x1.den * x2.den)
  let C2 := (T2.num * T1.den) * (S1.den * S2.den * x1.den * x2.den)
  have e1 : A1 * X1 + C1 = A2 * X1 + C2 := by
    have hl : (S1.num * S2.den) * (x1.num * x2.den) * (T1.den * T2.den) = A1 * X1 := by dsimp [A1, X1]; ac_rfl
    have hr : (S2.num * S1.den) * (x1.num * x2.den) * (T1.den * T2.den) = A2 * X1 := by dsimp [A2, X1]; ac_rfl
    rw [← hl, ← hr]; exact heq1
  have e2 : A1 * X2 + C1 = A2 * X2 + C2 := by
    have hl : (S1.num * S2.den) * (x2.num * x1.den) * (T1.den * T2.den) = A1 * X2 := by dsimp [A1, X2]; ac_rfl
    have hr : (S2.num * S1.den) * (x2.num * x1.den) * (T1.den * T2.den) = A2 * X2 := by dsimp [A2, X2]; ac_rfl
    rw [← hl, ← hr]; exact heq2
  have hsum : (A1 * X1 + C1) + (A2 * X2 + C2) = (A2 * X1 + C2) + (A1 * X2 + C1) := by
    rw [e1, ← e2]
  have hcancel : (A1 * X1 + A2 * X2) + (C1 + C2) = (A2 * X1 + A1 * X2) + (C1 + C2) := by
    have hl : (A1 * X1 + C1) + (A2 * X2 + C2) = (A1 * X1 + A2 * X2) + (C1 + C2) := by ac_rfl
    have hr : (A2 * X1 + C2) + (A1 * X2 + C1) = (A2 * X1 + A1 * X2) + (C1 + C2) := by ac_rfl
    rw [← hl, ← hr, hsum]
  have hslope : A1 * X1 + A2 * X2 = A2 * X1 + A1 * X2 := Nat.add_right_cancel hcancel
  have hA : A1 = A2 := nat_two_point_slope hslope hne
  have hS : S1 ≈ S2 := Nat.eq_of_mul_eq_mul_right (Nat.mul_pos T1.hden T2.hden) hA
  rw [hA] at e1
  have hC : C1 = C2 := Nat.add_left_cancel e1
  have hT : T1 ≈ T2 :=
    Nat.eq_of_mul_eq_mul_right
      (Nat.mul_pos (Nat.mul_pos (Nat.mul_pos S1.hden S2.hden) x1.hden) x2.hden) hC
  exact ⟨hS, hT⟩

end PosRat

open PosRat

def T_step (S B : PosRat) : PosRat := S * B
def T_tok (T1 alpha : PosRat) : PosRat := T1 / alpha
def T_star (S B T1 alpha : PosRat) : PosRat := T_step S B + T_tok T1 alpha
def e_alpha (S B T1 alpha : PosRat) : PosRat := T_tok T1 alpha / T_star S B T1 alpha
def e_B (S B T1 alpha : PosRat) : PosRat := T_step S B / T_star S B T1 alpha
def u_ratio (S B T1 alpha : PosRat) : PosRat := (alpha * T_step S B) / T1

/-- Theorem 6a: Sensitivity ratio `e_B / e_alpha = u`. -/
theorem T6a_sensitivity_ratio (S B T1 alpha : PosRat) :
    (e_B S B T1 alpha / e_alpha S B T1 alpha) ≈ u_ratio S B T1 alpha := by
  let Ts := T_step S B
  let Den := Ts + T_tok T1 alpha
  show ((Ts.num * Den.den) * ((T1.den * alpha.num) * Den.num)) * ((alpha.den * Ts.den) * T1.num) =
       ((alpha.num * Ts.num) * T1.den) * ((Ts.den * Den.num) * ((T1.num * alpha.den) * Den.den))
  ac_rfl

/-- Theorem 6b: Inverse share elasticity `1 / e_alpha = 1 + u`, proving exact
    `(1 + u)`-fold sensitivity loss for `T1` in the step-saturated limit `u >> 1`. -/
theorem T6b_inverse_elasticity_amplification (S B T1 alpha : PosRat) :
    (one / e_alpha S B T1 alpha) ≈ (one + u_ratio S B T1 alpha) := by
  let Ts := T_step S B
  show (1 * ((T1.den * alpha.num) * (Ts.num * (T1.den * alpha.num) + (T1.num * alpha.den) * Ts.den))) *
       (1 * ((alpha.den * Ts.den) * T1.num)) =
       (1 * ((alpha.den * Ts.den) * T1.num) + ((alpha.num * Ts.num) * T1.den) * 1) *
       (1 * ((T1.num * alpha.den) * (Ts.den * (T1.den * alpha.num))))
  simp only [Nat.one_mul, Nat.mul_one, Nat.add_mul, Nat.mul_add]
  ac_rfl

/-- Theorem 7: Exact two-point algebraic identification. Any two measurements at
    `(B1, alpha1)` and `(B2, alpha2)` with `alpha1 * B1 != alpha2 * B2` uniquely
    determine both `S = S0 * L` and `T1`. -/
theorem T7_two_point_unique_identification (S S' T1 T1' B1 B2 alpha1 alpha2 : PosRat)
    (h1 : T_star S B1 T1 alpha1 ≈ T_star S' B1 T1' alpha1)
    (h2 : T_star S B2 T1 alpha2 ≈ T_star S' B2 T1' alpha2)
    (hne : ¬ ((alpha1 * B1) ≈ (alpha2 * B2))) :
    (S ≈ S') ∧ (T1 ≈ T1') := by
  have mul_alpha : ∀ (B a : PosRat),
      T_star S B T1 a ≈ T_star S' B T1' a →
      (S * (a * B) + T1) ≈ (S' * (a * B) + T1') := by
    intro B a h
    have h0 : ((S.num * B.num) * (T1.den * a.num) + (T1.num * a.den) * (S.den * B.den)) *
              ((S'.den * B.den) * (T1'.den * a.num)) =
              ((S'.num * B.num) * (T1'.den * a.num) + (T1'.num * a.den) * (S'.den * B.den)) *
              ((S.den * B.den) * (T1.den * a.num)) := h
    show ((S.num * (a.num * B.num)) * T1.den + T1.num * (S.den * (a.den * B.den))) *
         ((S'.den * (a.den * B.den)) * T1'.den) =
         ((S'.num * (a.num * B.num)) * T1'.den + T1'.num * (S'.den * (a.den * B.den))) *
         ((S.den * (a.den * B.den)) * T1.den)
    have hmul := congrArg (· * a.den) h0
    simp only [Nat.add_mul] at hmul
    have hl : ((S.num * B.num * (T1.den * a.num) * (S'.den * B.den * (T1'.den * a.num)) * a.den) +
               (T1.num * a.den * (S.den * B.den) * (S'.den * B.den * (T1'.den * a.num)) * a.den)) =
              (((S.num * (a.num * B.num)) * T1.den + T1.num * (S.den * (a.den * B.den))) *
               ((S'.den * (a.den * B.den)) * T1'.den)) * a.num := by
      rw [Nat.add_mul, Nat.add_mul]; congr 1 <;> ac_rfl
    have hr : ((S'.num * B.num * (T1'.den * a.num) * (S.den * B.den * (T1.den * a.num)) * a.den) +
               (T1'.num * a.den * (S'.den * B.den) * (S.den * B.den * (T1.den * a.num)) * a.den)) =
              (((S'.num * (a.num * B.num)) * T1'.den + T1'.num * (S'.den * (a.den * B.den))) *
               ((S.den * (a.den * B.den)) * T1.den)) * a.num := by
      rw [Nat.add_mul, Nat.add_mul]; congr 1 <;> ac_rfl
    rw [hl, hr] at hmul
    exact Nat.eq_of_mul_eq_mul_right a.hnum hmul
  exact linear_two_point_unique S S' T1 T1' (alpha1 * B1) (alpha2 * B2)
    (mul_alpha B1 alpha1 h1) (mul_alpha B2 alpha2 h2) hne

#print axioms T6a_sensitivity_ratio
#print axioms T6b_inverse_elasticity_amplification
#print axioms T7_two_point_unique_identification

end IdentifiabilityLaw
