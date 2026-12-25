# Results: Experiment 36 — Step-Plus-Token Dilution Theory (Lean 4) & Empirical Master-Curve Collapse

- **Date:** 12-25-2026
- **Study Type:** Formal machine-checked theory (Lean 4.18.0 + exact rational `pytest`) paired with a secondary (post-hoc) zero-leakage structural collapse on committed Experiment 26 runs (`metrics.csv`, `analysis.json`, covering `S` 3.3M and `M` 25.4M transformers, excluding 85M).
- **Verification:** `lean lean/StepPlusTokenLaw.lean` exit `0` (9/9 theorems, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]` saved in [axioms_output_25Dec2026.txt](lean/axioms_output_25Dec2026.txt)); `pytest tests/test_step_plus_token_law.py` `4/4 PASS`; `verify36.py` `VERIFY36 PASS` (strict axiom whitelist + 4/4 splits & 20,000-draw CIs to `1e-9`).

## 1. Machine-Checked Lean 4 Theorems ([StepPlusTokenLaw.lean](lean/StepPlusTokenLaw.lean))
For the assumed positive-rational law $T^\star(S_0, L, B, T_1, \alpha) = S_0 L B + T_1 / \alpha$ with cost-share elasticities $e_\alpha = (T_1/\alpha)/T^\star$ and $e_B = (S_0 L B)/T^\star$ (corresponding to the continuous log-derivatives on $\mathbb{R}_{>0}$), crossover share $\alpha_c = T_1 / (S_0 L B)$, and $u = \alpha / \alpha_c$, all 9 algebraic theorems compile over constructive positive rationals $\mathbb{Q}_{>0}$ (`PosRat`) with zero custom axioms:
- `T1_elasticity_strict_unit_interval`: $0 < e_\alpha < 1$ strictly.
- `T2_duality_conservation`: $e_\alpha + e_B = 1$ identically.
- `T3a_batch_monotonicity` & `T3b_share_monotonicity`: $e_\alpha$ is strictly decreasing in $B$ and in $\alpha$.
- `T4a_step_limited_regime`, `T4b_token_limited_regime`, `T4c_exact_crossover`: $e_\alpha < 1/2 \iff \alpha > \alpha_c$, $e_\alpha > 1/2 \iff \alpha < \alpha_c$, and $e_\alpha = 1/2 \iff \alpha = \alpha_c$.
- `T5a_universal_cost_collapse` & `T5b_universal_elasticity_collapse`: $T^\star / (S_0 L B) = 1 + 1/u$ and $e_\alpha = 1 / (1 + u)$ identically.

*(Scope note: Lean 4 proves these algebraic consequences of the assumed law; it does not derive Eq. (1) from stochastic gradient descent or establish the empirical mechanism.)*

## 2. Secondary Zero-Leakage Master-Curve Collapse on Experiment 26
Using **only** the frozen $B=128$-fitted parameters (`reported.law_B128_params` from `experiments/26_.../expt_v1/results/analysis.json`) to evaluate held-out $B \in \{16, 64\}$ uncensored runs (`status == 0`) against $\hat{y}(u) = 1 + 1/u$ (95% CIs via 20,000-draw 3-seed block bootstrap **conditional on fixed $B=128$-fitted parameters**):

| Split (Exp 26 Subgrid A, uncensored; `S` 3.3M & `M` 25.4M) | Cells Included | $n$ obs | Log-RMSE [95% CI] | Log-$R^2$ [95% CI] |
|---|---|---:|---:|---:|
| **Held-out $B \in \{16, 64\}$ (interior, $T_1 > 1.0 + 10^{-6}$)** | `M|32`, `S|32`, `S|8` | 168 | `0.4022 [0.3956, 0.4106]` | `0.8191 [0.7948, 0.8299]` |
| **In-sample $B = 128$ (interior)** | `M|32`, `S|32`, `S|8` | 79 | `0.2772 [0.2501, 0.3046]` | `0.7493 [0.7209, 0.7791]` |
| **Held-out $B \in \{16, 64\}$ (all 4 cells)** | `M|32`, `S|32`, `S|8`, `M|8` | 228 | `0.6642 [0.6620, 0.6662]` | `0.4937 [0.4525, 0.5191]` |
| **Held-out $B \in \{16, 64\}$ (boundary cell `M|8` alone)** | `M|8` ($T_1 = 1.0$ floor) | 60 | `1.1061 [1.0919, 1.1171]` | `-1.8221 [-2.0875, -1.6569]` |

*Honest boundary failure disclosure:* Cell `M|8` hit the `T1_tokens = 1.0` lower floor at $B=128$ (`T0_share_alpha1 = 1.0000`, purely step-limited at $B=128$), so its $B=128$ fit under-predicts token cost at smaller batch sizes (`log-R^2 = -1.822`, `log-RMSE = 1.106`, `n=60`), pulling the full 4-cell held-out collapse down to `log-R^2 = 0.494` (`log-RMSE = 0.664`, `n=228`).

## 3. Publication Figures Generated (0 clipped observations)
- [exp36_track_b_master_collapse_and_transfer.png](exp36_track_b_master_collapse_and_transfer.png) / `.pdf` (ICML 2027 Figure 2)
- [exp36_irt_and_llm_boundaries.png](exp36_irt_and_llm_boundaries.png) / `.pdf` (ICML 2027 Figure 3)
