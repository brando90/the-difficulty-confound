# Protocol: Experiment 37 — Step-Saturated Identifiability & Two-Batch Anchor Calibration

- **Date:** 12-25-2026
- **Study Type:** Formal machine-checked theory (Lean 4.18.0 + exact rational `pytest`) paired with a **secondary (post-hoc) zero-leakage calibration audit** on committed Experiments 26 (`552` runs) and 29 (`360` runs).

## 1. Formal Machine-Checked Claims (`lean/IdentifiabilityLaw.lean`)
Over constructive positive rationals `PosRat` (zero external dependencies, zero `sorry`, standard axioms only), for $T^\star(S_0 L, B, T_1, \alpha) = (S_0 L) B + T_1 / \alpha$, $e_\alpha = (T_1/\alpha)/T^\star$, $e_B = (S_0 L B)/T^\star$, and $u = \alpha S_0 L B / T_1$:
1. `T6a_sensitivity_ratio`: $e_B / e_\alpha = u$ identically.
2. `T6b_inverse_elasticity_amplification`: $1 / e_\alpha = 1 + u$ identically (showing $(1+u)$-fold sensitivity loss for $T_1$ in the step-saturated limit $u \gg 1$).
3. `T7_two_point_unique_identification`: Given two pairs $(S, T_1)$ and $(S', T_1')$ and any two distinct design points $(B_1, \alpha_1)$, $(B_2, \alpha_2)$ with $\alpha_1 B_1 \neq \alpha_2 B_2$, equal bills $S B_i + T_1/\alpha_i = S' B_i + T_1'/\alpha_i$ for $i \in \{1, 2\}$ imply $S = S'$ and $T_1 = T_1'$ uniquely.

## 2. Secondary Zero-Leakage Batch-Split Evaluation (Exp 26 & Exp 29)
- **Source data:** Committed Experiment 26 Subgrid A uncensored runs (`status == 0`, all 4 cells `M|8, M|32, S|8, S|32`; `S` 3.3M & `M` 25.4M) and Experiment 29 constant vs. cosine runs (`status == 0`).
- **Four zero-leakage splits on Exp 26** (parameters $(S_0 L, T_1)$ fitted strictly on train batch sizes via log-space nonlinear least squares, evaluated on disjoint held-out batch sizes, reporting both pooled 4-cell and per-cell `M|8` log-RMSE and log-$R^2$ with 20,000-draw 3-seed block bootstrap 95% CIs conditional on fixed train-split fits):
  1. Frozen Exp 26 $B=128$ Tobit baseline -> held-out $B \in \{16, 64\}$ (`n=228`).
  2. Two-batch anchor $B \in \{16, 128\}$ -> held-out $B = 64$ (`n=112`).
  3. Two-batch $B \in \{16, 64\}$ -> held-out $B = 128$ (`n=109`).
  4. Small-batch $B = 16$ -> held-out $B \in \{64, 128\}$ (`n=221`).
- **Exp 29 schedule decomposition:** Fit $(S_0 L, T_1)$ separately on constant vs. cosine LR ($B \in \{16, 128\}$) to report exact multiplicative shift ratios $S_0^{\text{cos}}/S_0^{\text{const}}$ and $T_1^{\text{cos}}/T_1^{\text{const}}$.
- **Independent verification:** `verify37.py` enforces strict Lean axiom whitelist and recomputes all split metrics & CIs to `1e-9`.
