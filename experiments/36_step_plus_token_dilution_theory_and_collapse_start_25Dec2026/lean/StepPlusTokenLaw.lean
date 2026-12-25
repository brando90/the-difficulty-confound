/-!
# Step-Plus-Token Mixture Dilution Law (Machine-Checked in Pure Lean 4)

Constructive formalization over positive rationals `PosRat` (zero external dependencies,
zero `sorry`, zero custom axioms) of the step-plus-token dilution law:

  T*(S0, L, B, T1, alpha) = S0 * L * B + T1 / alpha

with instantaneous log-log share elasticity `e_alpha = (T1 / alpha) / T*` and
batch-size elasticity `e_B = (S0 * L * B) / T*`.
-/

namespace StepPlusTokenLaw

/-- Positive rational numbers `num / den` with `0 < num` and `0 < den`. -/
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
def half : PosRat := ⟨1, 2, Nat.zero_lt_one, by decide⟩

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

private theorem nat_mul_lt_mul_right {a b c : Nat} (hc : 0 < c) :
    a * c < b * c ↔ a < b := by
  constructor
  · intro h
    exact Nat.lt_of_mul_lt_mul_right h
  · intro h
    exact Nat.mul_lt_mul_of_pos_right h hc

private theorem nat_mul_eq_mul_right {a b c : Nat} (hc : 0 < c) :
    a * c = b * c ↔ a = b := by
  constructor
  · exact Nat.eq_of_mul_eq_mul_right hc
  · intro h; rw [h]

/-- Helper: `x / (y + x) < 1` for all positive `x, y`. -/
theorem div_add_lt_one (x y : PosRat) : (x / (y + x)) ≺ one := by
  show (x.num * (y.den * x.den)) * 1 < 1 * (x.den * (y.num * x.den + x.num * y.den))
  rw [Nat.mul_one, Nat.one_mul, Nat.mul_add]
  have hpos : 0 < x.den * (y.num * x.den) :=
    Nat.mul_pos x.hden (Nat.mul_pos y.hnum x.hden)
  have heq : x.num * (y.den * x.den) = x.den * (x.num * y.den) := by
    ac_rfl
  rw [heq]
  exact Nat.lt_add_of_pos_left hpos

/-- Helper: `x / (y + x) + y / (y + x) ≈ 1` for all positive `x, y`. -/
theorem div_add_duality (x y : PosRat) :
    ((x / (y + x)) + (y / (y + x))) ≈ one := by
  show (x.num * (y.den * x.den) * (y.den * (y.num * x.den + x.num * y.den)) +
        y.num * (y.den * x.den) * (x.den * (y.num * x.den + x.num * y.den))) * 1 =
       1 * ((x.den * (y.num * x.den + x.num * y.den)) *
            (y.den * (y.num * x.den + x.num * y.den)))
  rw [Nat.mul_one, Nat.one_mul]
  let S := y.num * x.den + x.num * y.den
  have h1 : x.num * (y.den * x.den) * (y.den * S) = (x.num * y.den) * (x.den * y.den * S) := by
    ac_rfl
  have h2 : y.num * (y.den * x.den) * (x.den * S) = (y.num * x.den) * (x.den * y.den * S) := by
    ac_rfl
  have h3 : (x.den * S) * (y.den * S) = S * (x.den * y.den * S) := by
    ac_rfl
  change x.num * (y.den * x.den) * (y.den * S) + y.num * (y.den * x.den) * (x.den * S) =
         (x.den * S) * (y.den * S)
  rw [h1, h2, h3, ← Nat.add_mul, Nat.add_comm (x.num * y.den) (y.num * x.den)]

/-- Helper: for fixed `x > 0`, `y ↦ x / (y + x)` is strictly decreasing. -/
theorem div_add_strictAnti_denom (x y₁ y₂ : PosRat) (h : y₁ ≺ y₂) :
    (x / (y₂ + x)) ≺ (x / (y₁ + x)) := by
  show (x.num * (y₂.den * x.den)) * (x.den * (y₁.num * x.den + x.num * y₁.den)) <
       (x.num * (y₁.den * x.den)) * (x.den * (y₂.num * x.den + x.num * y₂.den))
  have hl : (x.num * (y₂.den * x.den)) * (x.den * (y₁.num * x.den + x.num * y₁.den)) =
      (y₁.num * y₂.den) * (x.num * x.den * x.den * x.den) +
      (x.num * x.num * x.den * x.den * y₁.den * y₂.den) := by
    rw [Nat.mul_add, Nat.mul_add]
    congr 1 <;> ac_rfl
  have hr : (x.num * (y₁.den * x.den)) * (x.den * (y₂.num * x.den + x.num * y₂.den)) =
      (y₂.num * y₁.den) * (x.num * x.den * x.den * x.den) +
      (x.num * x.num * x.den * x.den * y₁.den * y₂.den) := by
    rw [Nat.mul_add, Nat.mul_add]
    congr 1 <;> ac_rfl
  rw [hl, hr]
  apply Nat.add_lt_add_right
  have hc : 0 < x.num * x.den * x.den * x.den :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos x.hnum x.hden) x.hden) x.hden
  exact Nat.mul_lt_mul_of_pos_right h hc

/-- Helper: for fixed `y > 0`, `x ↦ x / (y + x)` is strictly increasing. -/
theorem div_add_strictMono_num (y x₁ x₂ : PosRat) (h : x₁ ≺ x₂) :
    (x₁ / (y + x₁)) ≺ (x₂ / (y + x₂)) := by
  show (x₁.num * (y.den * x₁.den)) * (x₂.den * (y.num * x₂.den + x₂.num * y.den)) <
       (x₂.num * (y.den * x₂.den)) * (x₁.den * (y.num * x₁.den + x₁.num * y.den))
  have hl : (x₁.num * (y.den * x₁.den)) * (x₂.den * (y.num * x₂.den + x₂.num * y.den)) =
      (x₁.num * x₂.den) * (y.num * y.den * x₁.den * x₂.den) +
      (x₁.num * x₂.num * x₁.den * x₂.den * y.den * y.den) := by
    rw [Nat.mul_add, Nat.mul_add]
    congr 1 <;> ac_rfl
  have hr : (x₂.num * (y.den * x₂.den)) * (x₁.den * (y.num * x₁.den + x₁.num * y.den)) =
      (x₂.num * x₁.den) * (y.num * y.den * x₁.den * x₂.den) +
      (x₁.num * x₂.num * x₁.den * x₂.den * y.den * y.den) := by
    rw [Nat.mul_add, Nat.mul_add]
    congr 1 <;> ac_rfl
  rw [hl, hr]
  apply Nat.add_lt_add_right
  have hc : 0 < y.num * y.den * x₁.den * x₂.den :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos y.hnum y.hden) x₁.hden) x₂.hden
  exact Nat.mul_lt_mul_of_pos_right h hc

/-- Helper: `b₁ < b₂ → c * b₁ < c * b₂`. -/
theorem mul_lt_mul_left (c b₁ b₂ : PosRat) (h : b₁ ≺ b₂) : (c * b₁) ≺ (c * b₂) := by
  show (c.num * b₁.num) * (c.den * b₂.den) < (c.num * b₂.num) * (c.den * b₁.den)
  have hl : (c.num * b₁.num) * (c.den * b₂.den) = (b₁.num * b₂.den) * (c.num * c.den) := by ac_rfl
  have hr : (c.num * b₂.num) * (c.den * b₁.den) = (b₂.num * b₁.den) * (c.num * c.den) := by ac_rfl
  rw [hl, hr]
  exact Nat.mul_lt_mul_of_pos_right h (Nat.mul_pos c.hnum c.hden)

/-- Helper: `a₁ < a₂ → c / a₂ < c / a₁`. -/
theorem div_lt_div_left (c a₁ a₂ : PosRat) (h : a₁ ≺ a₂) : (c / a₂) ≺ (c / a₁) := by
  show (c.num * a₂.den) * (c.den * a₁.num) < (c.num * a₁.den) * (c.den * a₂.num)
  have hl : (c.num * a₂.den) * (c.den * a₁.num) = (a₁.num * a₂.den) * (c.num * c.den) := by ac_rfl
  have hr : (c.num * a₁.den) * (c.den * a₂.num) = (a₂.num * a₁.den) * (c.num * c.den) := by ac_rfl
  rw [hl, hr]
  exact Nat.mul_lt_mul_of_pos_right h (Nat.mul_pos c.hnum c.hden)

/-- Helper: `x / (y + x) < 1/2 ↔ x < y`. -/
theorem div_add_lt_half_iff (x y : PosRat) : (x / (y + x)) ≺ half ↔ x ≺ y := by
  show (x.num * (y.den * x.den)) * 2 < 1 * (x.den * (y.num * x.den + x.num * y.den)) ↔
       x.num * y.den < y.num * x.den
  rw [Nat.one_mul, Nat.mul_add]
  have h2 : (x.num * (y.den * x.den)) * 2 =
      (x.num * y.den) * x.den + (x.num * y.den) * x.den := by
    rw [Nat.mul_two]
    congr 1 <;> ac_rfl
  have hr : x.den * (y.num * x.den) + x.den * (x.num * y.den) =
      (y.num * x.den) * x.den + (x.num * y.den) * x.den := by
    congr 1 <;> ac_rfl
  rw [h2, hr]
  constructor
  · intro h
    exact (nat_mul_lt_mul_right x.hden).mp (Nat.lt_of_add_lt_add_right h)
  · intro h
    exact Nat.add_lt_add_right ((nat_mul_lt_mul_right x.hden).mpr h) _

/-- Helper: `1/2 < x / (y + x) ↔ y < x`. -/
theorem half_lt_div_add_iff (x y : PosRat) : half ≺ (x / (y + x)) ↔ y ≺ x := by
  show 1 * (x.den * (y.num * x.den + x.num * y.den)) < (x.num * (y.den * x.den)) * 2 ↔
       y.num * x.den < x.num * y.den
  rw [Nat.one_mul, Nat.mul_add]
  have h2 : (x.num * (y.den * x.den)) * 2 =
      (x.num * y.den) * x.den + (x.num * y.den) * x.den := by
    rw [Nat.mul_two]
    congr 1 <;> ac_rfl
  have hl : x.den * (y.num * x.den) + x.den * (x.num * y.den) =
      (y.num * x.den) * x.den + (x.num * y.den) * x.den := by
    congr 1 <;> ac_rfl
  rw [h2, hl]
  constructor
  · intro h
    exact (nat_mul_lt_mul_right x.hden).mp (Nat.lt_of_add_lt_add_right h)
  · intro h
    exact Nat.add_lt_add_right ((nat_mul_lt_mul_right x.hden).mpr h) _

/-- Helper: `x / (y + x) ≈ 1/2 ↔ x ≈ y`. -/
theorem div_add_eq_half_iff (x y : PosRat) : (x / (y + x)) ≈ half ↔ x ≈ y := by
  show (x.num * (y.den * x.den)) * 2 = 1 * (x.den * (y.num * x.den + x.num * y.den)) ↔
       x.num * y.den = y.num * x.den
  rw [Nat.one_mul, Nat.mul_add]
  have h2 : (x.num * (y.den * x.den)) * 2 =
      (x.num * y.den) * x.den + (x.num * y.den) * x.den := by
    rw [Nat.mul_two]
    congr 1 <;> ac_rfl
  have hr : x.den * (y.num * x.den) + x.den * (x.num * y.den) =
      (y.num * x.den) * x.den + (x.num * y.den) * x.den := by
    congr 1 <;> ac_rfl
  rw [h2, hr]
  constructor
  · intro h
    exact (nat_mul_eq_mul_right x.hden).mp (Nat.add_right_cancel h)
  · intro h
    rw [h]

end PosRat

open PosRat

/-- Step-floor token bill `S0 * L * B`. -/
def T_step (S0 L B : PosRat) : PosRat := S0 * L * B

/-- Token-limited bill `T1 / alpha`. -/
def T_tok (T1 alpha : PosRat) : PosRat := T1 / alpha

/-- Total tokens-to-threshold `T* = S0 * L * B + T1 / alpha`. -/
def T_star (S0 L B T1 alpha : PosRat) : PosRat := T_step S0 L B + T_tok T1 alpha

/-- Instantaneous log-log share elasticity `e_alpha = (T1 / alpha) / T*`. -/
def e_alpha (S0 L B T1 alpha : PosRat) : PosRat :=
  T_tok T1 alpha / T_star S0 L B T1 alpha

/-- Instantaneous log-log batch-size elasticity `e_B = (S0 * L * B) / T*`. -/
def e_B (S0 L B T1 alpha : PosRat) : PosRat :=
  T_step S0 L B / T_star S0 L B T1 alpha

/-- Step-to-token crossover share `alpha_c = T1 / (S0 * L * B)`. -/
def alpha_c (S0 L B T1 : PosRat) : PosRat := T1 / T_step S0 L B

/-- Dimensionless share ratio `u = alpha / alpha_c`. -/
def u_ratio (S0 L B T1 alpha : PosRat) : PosRat := alpha / alpha_c S0 L B T1

/-- Theorem 1: Share elasticity is strictly inside `(0, 1)` for all positive parameters
(positivity is structural in `PosRat`; strict upper bound `< 1` holds unconditionally). -/
theorem T1_elasticity_strict_unit_interval (S0 L B T1 alpha : PosRat) :
    e_alpha S0 L B T1 alpha ≺ one :=
  div_add_lt_one (T_tok T1 alpha) (T_step S0 L B)

/-- Theorem 2: Exact duality conservation `e_alpha + e_B = 1` at every `(B, alpha)`. -/
theorem T2_duality_conservation (S0 L B T1 alpha : PosRat) :
    (e_alpha S0 L B T1 alpha + e_B S0 L B T1 alpha) ≈ one :=
  div_add_duality (T_tok T1 alpha) (T_step S0 L B)

/-- Theorem 3a: `e_alpha` is strictly decreasing in batch size `B`. -/
theorem T3a_batch_monotonicity (S0 L B₁ B₂ T1 alpha : PosRat) (hB : B₁ ≺ B₂) :
    e_alpha S0 L B₂ T1 alpha ≺ e_alpha S0 L B₁ T1 alpha :=
  div_add_strictAnti_denom (T_tok T1 alpha) (T_step S0 L B₁) (T_step S0 L B₂)
    (mul_lt_mul_left (S0 * L) B₁ B₂ hB)

/-- Theorem 3b: `e_alpha` is strictly decreasing in target share `alpha`. -/
theorem T3b_share_monotonicity (S0 L B T1 alpha₁ alpha₂ : PosRat) (ha : alpha₁ ≺ alpha₂) :
    e_alpha S0 L B T1 alpha₂ ≺ e_alpha S0 L B T1 alpha₁ :=
  div_add_strictMono_num (T_step S0 L B) (T_tok T1 alpha₂) (T_tok T1 alpha₁)
    (div_lt_div_left T1 alpha₁ alpha₂ ha)

/-- Theorem 4a: Step-limited regime `e_alpha < 1/2 ↔ alpha_c < alpha`. -/
theorem T4a_step_limited_regime (S0 L B T1 alpha : PosRat) :
    e_alpha S0 L B T1 alpha ≺ half ↔ alpha_c S0 L B T1 ≺ alpha := by
  rw [e_alpha, T_star, div_add_lt_half_iff]
  show (T1.num * alpha.den) * (T_step S0 L B).den <
       (T_step S0 L B).num * (T1.den * alpha.num) ↔
       (T1.num * (T_step S0 L B).den) * alpha.den <
       alpha.num * (T1.den * (T_step S0 L B).num)
  have hl : (T1.num * alpha.den) * (T_step S0 L B).den =
      (T1.num * (T_step S0 L B).den) * alpha.den := by ac_rfl
  have hr : (T_step S0 L B).num * (T1.den * alpha.num) =
      alpha.num * (T1.den * (T_step S0 L B).num) := by ac_rfl
  rw [hl, hr]

/-- Theorem 4b: Token-limited regime `1/2 < e_alpha ↔ alpha < alpha_c`. -/
theorem T4b_token_limited_regime (S0 L B T1 alpha : PosRat) :
    half ≺ e_alpha S0 L B T1 alpha ↔ alpha ≺ alpha_c S0 L B T1 := by
  rw [e_alpha, T_star, half_lt_div_add_iff]
  show (T_step S0 L B).num * (T1.den * alpha.num) <
       (T1.num * alpha.den) * (T_step S0 L B).den ↔
       alpha.num * (T1.den * (T_step S0 L B).num) <
       (T1.num * (T_step S0 L B).den) * alpha.den
  have hl : (T_step S0 L B).num * (T1.den * alpha.num) =
      alpha.num * (T1.den * (T_step S0 L B).num) := by ac_rfl
  have hr : (T1.num * alpha.den) * (T_step S0 L B).den =
      (T1.num * (T_step S0 L B).den) * alpha.den := by ac_rfl
  rw [hl, hr]

/-- Theorem 4c: Exact crossover `e_alpha = 1/2 ↔ alpha = alpha_c`. -/
theorem T4c_exact_crossover (S0 L B T1 alpha : PosRat) :
    e_alpha S0 L B T1 alpha ≈ half ↔ alpha ≈ alpha_c S0 L B T1 := by
  rw [e_alpha, T_star, div_add_eq_half_iff]
  show (T1.num * alpha.den) * (T_step S0 L B).den =
       (T_step S0 L B).num * (T1.den * alpha.num) ↔
       alpha.num * (T1.den * (T_step S0 L B).num) =
       (T1.num * (T_step S0 L B).den) * alpha.den
  have hl : (T1.num * alpha.den) * (T_step S0 L B).den =
      (T1.num * (T_step S0 L B).den) * alpha.den := by ac_rfl
  have hr : (T_step S0 L B).num * (T1.den * alpha.num) =
      alpha.num * (T1.den * (T_step S0 L B).num) := by ac_rfl
  rw [hl, hr, eq_comm]

/-- Theorem 5a: Universal dimensionless cost collapse `T* / T_step = 1 + 1 / u`. -/
theorem T5a_universal_cost_collapse (S0 L B T1 alpha : PosRat) :
    (T_star S0 L B T1 alpha / T_step S0 L B) ≈ (one + (one / u_ratio S0 L B T1 alpha)) := by
  let Ts := T_step S0 L B
  show ((Ts.num * (T1.den * alpha.num) + (T1.num * alpha.den) * Ts.den) * Ts.den) *
       (1 * (1 * (alpha.num * (T1.den * Ts.num)))) =
       (1 * (1 * (alpha.num * (T1.den * Ts.num))) +
        (1 * (alpha.den * (T1.num * Ts.den))) * 1) *
       ((Ts.den * (T1.den * alpha.num)) * Ts.num)
  simp only [Nat.one_mul, Nat.mul_one, Nat.add_mul, Nat.mul_add]
  ac_rfl

/-- Theorem 5b: Universal dimensionless elasticity collapse `e_alpha = 1 / (1 + u)`. -/
theorem T5b_universal_elasticity_collapse (S0 L B T1 alpha : PosRat) :
    e_alpha S0 L B T1 alpha ≈ (one / (one + u_ratio S0 L B T1 alpha)) := by
  let Ts := T_step S0 L B
  show ((T1.num * alpha.den) * (Ts.den * (T1.den * alpha.num))) *
       (1 * (1 * (alpha.den * (T1.num * Ts.den)) +
             (alpha.num * (T1.den * Ts.num)) * 1)) =
       (1 * (1 * (alpha.den * (T1.num * Ts.den)))) *
       ((T1.den * alpha.num) *
        (Ts.num * (T1.den * alpha.num) + (T1.num * alpha.den) * Ts.den))
  simp only [Nat.one_mul, Nat.mul_one, Nat.add_mul, Nat.mul_add]
  ac_rfl

#print axioms T1_elasticity_strict_unit_interval
#print axioms T2_duality_conservation
#print axioms T3a_batch_monotonicity
#print axioms T3b_share_monotonicity
#print axioms T4a_step_limited_regime
#print axioms T4b_token_limited_regime
#print axioms T4c_exact_crossover
#print axioms T5a_universal_cost_collapse
#print axioms T5b_universal_elasticity_collapse

end StepPlusTokenLaw
