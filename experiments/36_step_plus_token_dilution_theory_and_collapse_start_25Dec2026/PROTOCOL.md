# Protocol: Experiment 36 — Step-Plus-Token Dilution Theory and Empirical Master-Curve Collapse

- **Date:** 12-25-2026
- **Study Type:** Formal machine-checked theory (Lean 4.18.0 + exact rational `pytest`) paired with a **secondary (post-hoc) structural verification** on already-committed raw runs from Experiments 25, 26, and 29 (zero new training runs).

## 1. Formal Machine-Checked Claims (`lean/StepPlusTokenLaw.lean`)
Over positive rationals $\mathbb{Q}_{>0}$ (constructive `PosRat` with positive numerator and denominator, zero external dependencies, zero `sorry`, zero custom axioms), define for $S_0, L, B, T_1, \alpha > 0$:
- Step-floor token bill $T_{\text{step}} := S_0 L B$ and token-limited term $T_{\text{tok}} := T_1 / \alpha$,
- Total tokens-to-threshold $T^\star := T_{\text{step}} + T_{\text{tok}}$,
- Instantaneous log-log share elasticity $e_\alpha := T_{\text{tok}} / T^\star$ and batch elasticity $e_B := T_{\text{step}} / T^\star$,
- Step-to-token crossover share $\alpha_c := T_1 / T_{\text{step}}$ and dimensionless ratio $u := \alpha / \alpha_c$.

Prove five theorems:
1. `T1_elasticity_strict_unit_interval`: $0 < e_\alpha < 1$ strictly.
2. `T2_duality_conservation`: $e_\alpha + e_B = 1$ identically.
3. `T3_batch_and_share_monotonicity`: $e_\alpha$ is strictly decreasing in $B$ (fixed $\alpha$) and strictly decreasing in $\alpha$ (fixed $B$).
4. `T4_crossover_regime`: $e_\alpha < 1/2 \iff \alpha > \alpha_c$, $e_\alpha > 1/2 \iff \alpha < \alpha_c$, and $e_\alpha = 1/2 \iff \alpha = \alpha_c$.
5. `T5_universal_master_collapse`: $T^\star / T_{\text{step}} = 1 + 1/u$ and $e_\alpha = 1 / (1 + u)$ identically.

## 2. Exact Rational Numerical Check (`tests/test_step_plus_token_law.py`)
Verify all five theorems in exact Python `fractions.Fraction` arithmetic across a deterministic grid of $(S_0, L, B, T_1, \alpha)$, plus explicit failing counterexamples (e.g., $e_\alpha \ge 1$ fails, $e_\alpha < 1/2$ fails when $\alpha \le \alpha_c$, non-monotonicity fails).

## 3. Secondary Empirical Master-Curve Collapse (Zero-Leakage Out-of-Sample Check)
- **Source data:** Committed Experiment 26 `metrics.csv` and `analysis.json` (`experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/`), covering `S` (3.3M) and `M` (25.4M) transformers (excluding 85M), using Experiment 26's exact threshold-crossing definition (`analyze26.py`).
- **Zero-leakage coordinates:** Using the frozen $B=128$-fitted parameters `(T0_tokens, T1_tokens)` from `analysis.json` (`reported.law_B128_params`), separate interior cells (`T1_tokens > 1.0 + 1e-6`, above the fitted `1.0` floor) from boundary cells (`T1_tokens <= 1.0 + 1e-6`, i.e., `M|8`). Compute $T_{\text{step}}(B) = T_0(B{=}128)\cdot(B/128)$, $u = \alpha T_{\text{step}}(B) / T_1$, and $y_{\text{obs}} = T^\star_{\text{obs}} / T_{\text{step}}(B)$ on held-out $B \in \{16, 64\}$ and in-sample $B=128$.
- **Metrics & uncertainty:** Log-space RMSE and log-space $R^2$ against $\hat{y}(u) = 1 + 1/u$, reported for (i) held-out interior cells (`n=168`), (ii) in-sample $B=128$ interior cells (`n=79`), (iii) all four held-out cells (`n=228`), and (iv) boundary cell `M|8` alone (`n=60`), with 20,000-draw 3-seed block bootstrap 95% confidence intervals conditional on the fixed $B=128$-fitted parameters.
- **Independent verification:** `verify36.py` enforces the strict Lean axiom whitelist (`propext`, `Classical.choice`, `Quot.sound`) and independently recomputes all point metrics and bootstrap 95% CIs to `1e-9`.
