# Results: Experiment 37 — Step-Saturated Identifiability (Lean 4) & Two-Batch Anchor Calibration

- **Date:** 12-25-2026
- **Study Type:** Formal machine-checked theory (Lean 4.18.0 + exact rational `pytest`) paired with a secondary (post-hoc) zero-leakage batch-split audit on committed Experiment 26 (`552` runs, `S` 3.3M & `M` 25.4M).
- **Verification:** `lean lean/IdentifiabilityLaw.lean` exit `0` (3/3 theorems, zero `sorry`, standard axioms `[propext, Quot.sound]` saved in [axioms_output_25Dec2026.txt](lean/axioms_output_25Dec2026.txt)); `pytest tests/test_identifiability_law.py` `2/2 PASS`; `verify37.py` `VERIFY37 PASS` (strict axiom whitelist + 4/4 batch splits to `1e-9`).

## 1. Machine-Checked Lean 4 Identifiability Theorems ([IdentifiabilityLaw.lean](lean/IdentifiabilityLaw.lean))
For $T^\star(S, B, T_1, \alpha) = S B + T_1 / \alpha$ ($S := S_0 L$) over constructive positive rationals `PosRat`:
- `T6a_sensitivity_ratio`: $e_B / e_\alpha = u$ identically.
- `T6b_inverse_elasticity_amplification`: $1 / e_\alpha = 1 + u$ identically, proving $(1+u)$-fold sensitivity loss for $T_1$ in the step-saturated limit $u \gg 1$ (explaining why single-batch $B=128$ calibration on `M|8` hits the $T_1=1.0$ floor).
- `T7_two_point_unique_identification`: Any two design points $(B_1, \alpha_1), (B_2, \alpha_2)$ with $\alpha_1 B_1 \neq \alpha_2 B_2$ uniquely identify both $S = S_0 L$ and $T_1$ (whereas matching $\alpha_1 B_1 = \alpha_2 B_2$ is non-unique, verified by counterexample in `test_identifiability_law.py`).

## 2. Zero-Leakage Batch-Split Resolution of the `M|8` Boundary Failure (Exp 26, All 4 Cells)
20,000-draw 3-seed block bootstrap 95% CIs conditional on fixed train-split fits:

| Calibration Split (Exp 26 uncensored, all 4 cells) | Held-out $B$ | $n$ (all-4) | All-4 Log-RMSE | All-4 Log-$R^2$ | `M|8` Log-RMSE | `M|8` Log-$R^2$ |
|---|---|---:|---:|---:|---:|---:|
| Frozen Exp 26 $B=128$ Tobit (baseline) | $\{16, 64\}$ | 228 | `0.664` | `0.494` | `1.106` | `-1.822` |
| **Two-batch anchor $B \in \{16, 128\}$** | **$\{64\}$** | **112** | **`0.273`** | **`0.819`** | **`0.278`** | **`+0.404`** |
| Two-batch $B \in \{16, 64\}$ | $\{128\}$ | 109 | `0.310` | `0.616` | `0.383` | `-0.179` |
| Single small-batch $B = 16$ | $\{64, 128\}$ | 221 | `0.438` | `0.354` | `0.430` | `-0.264` |

**Takeaway:** Bracketing both asymptotes via a **two-batch anchor ($B \in \{16, 128\} \to$ held-out $B=64$)** rescues the step-saturated boundary cell `M|8` (`log-R^2`: `-1.822 -> +0.404`, `log-RMSE`: `1.106 -> 0.278`) and achieves **`log-R^2 = 0.819`, `log-RMSE = 0.273` across ALL 4 cells (`n=112`, zero excluded cells)**.
