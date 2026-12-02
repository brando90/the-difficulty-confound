# Exploratory Protocol: Experiment 27, Censoring-Aware Confidence Intervals, Grid-Edge Sensitivity, and Cross-Validation of Experiment 25's Step-Plus-Token Law (`27_exp25_step_law_and_lr_edge_reanalysis_start_01Dec2026`)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/27_exp25_step_law_and_lr_edge_reanalysis_start_01Dec2026/PROTOCOL.md>

**As of:** 12-01-2026 (written before any code of Experiment 27).
**Status designation:** **EXPLORATORY (POST-HOC SECONDARY REANALYSIS).** All underlying training runs (`2,880` shards in `experiments/25_alpha_elasticity_diagnosis/expt_v1/results/`) were already executed and inspected prior to this protocol. Results here quantify uncertainty and sensitivity on existing Experiment 25 outputs (`no LLM, python on skampere1`) while [Experiment 26](../26_batch_size_critical_batch_elasticity_start_01Dec2026/PROTOCOL.md) tests batch-size scaling prospectively on fresh seeds.

---

## 1. Exploratory Questions (`E1`–`E4`)

In [Experiment 25](../25_alpha_elasticity_diagnosis/RESULTS_alpha_elasticity.md), Section "An exploratory reading" fitted $T^\star(\alpha) \approx T_0 + T_1 / \alpha$ to point-estimate geometric means at tuned learning rates and reported that $T_0 / (T_0 + T_1)$ was 93% (`hmm`) and 90% (`iid`, `masked`), without confidence intervals, censoring-aware individual-run fits, out-of-sample $\alpha$ forecasts, or sensitivity checks for the `33/64` tuned learning-rate settings that landed on the `0.5x` or `8x` grid boundary (nor for in-sample learning-rate selection on the same 3 seeds).

This CPU-only secondary analysis locks four exploratory checks before writing `analyze27.py`:

| Check | Question | Primary quantity | Exploratory reference threshold (descriptive, not prospective) |
|---|---|---|---|
| **E1** | What are the two-stage cluster-bootstrap 95% confidence intervals (`20,000` draws, re-running LR tuning inside each draw) for $T_0$, $T_1$, the $\alpha = 1$ step-floor share $f_0 = T_0 / (T_0 + T_1)$, implied step floor $S_0 = T_0 / 16{,}384$, and critical batch size $B_{\text{crit}} = 128 \cdot T_1 / T_0$ across `hmm`, `iid`, and `masked` (both geometric-mean NLS and individual-run censoring-aware Tobit)? | $f_0(\text{cond}) = T_0 / (T_0 + T_1)$ on `hmm`, `iid`, `masked` | Does the 95% CI lower bound of $f_0$ exceed `0.75` (`75%`) across all three conditions and all 3 seeds? |
| **E2** | Does the high $T_0$ share ($f_0 \ge 0.75$) survive (a) restricting LR selection strictly to interior multipliers `{1x, 2x, 4x}`, (b) evaluating at each fixed multiplier `0.5x, 1x, 2x, 4x, 8x` via censoring-aware nonlinear Tobit (retaining all `156` right-censored runs), (c) dropping the `33/64` grid-edge settings, and (d) **leave-one-seed-out cross-validated LR selection** (pick LR on 2 seeds, evaluate $\ln T^\star$ on the held-out 3rd seed)? | $f_0(\text{interior } \{1,2,4\}\times) - f_0(\text{tuned } \{0.5..8\}\times)$ and $f_0(\text{LOSO-CV}) - f_0(\text{in-sample})$ | Absolute shift $| \Delta f_0 | \le 0.10$ (`10` percentage points) and $f_0 \ge 0.75$ under every sensitivity check |
| **E3** | Does the two-parameter step-plus-token curve $\ln(T_0 + T_1/\alpha)$ beat the two-parameter constant-elasticity power law $a - e_\alpha \ln \alpha$ when forecasting held-out $\alpha = 0.02$ from $\alpha \in \{0.05, 0.10, 0.20, 0.50, 1.00\}$? | Relative log-bill RMSE reduction $1 - \text{RMSE}_{\text{two-term}} / \text{RMSE}_{\text{power}}$ at held-out $\alpha = 0.02$ (`n = 36` runs/condition) | 95% CI of relative RMSE reduction $> 0$ |
| **E4** | Exact numerical audit of `RESULTS_alpha_elasticity.md` against `analysis.json` and `tstar.csv` (without modifying any frozen Experiment 25 file). | Recompute all reported numbers and document the two minor prose-only discrepancies in `RESULTS_alpha_elasticity.md` lines 80 and 85 | Exact match on all gate values, CIs, and `ARTIFACT_SHA256.json` checksums |

---

## 2. Data, Splits, Estimators, and Uncertainty

- **Input data (read-only):** `experiments/25_alpha_elasticity_diagnosis/expt_v1/results/tstar.csv`, `runs.csv`, `analysis.json`, `gates.json`, and `ARTIFACT_SHA256.json` (`n = 2,880` runs across `S` `3.16M` and `M` `25.22M` causal transformers, `6` targets across $n \in \{8, 32\}$, `3` seeds `25101, 25202, 25303`, `16` `(condition, alpha)` combinations, `5` LR multipliers `[0.5, 1, 2, 4, 8]`, evaluated on `1,024` held-out `test` documents/target at `eval_seed = 20261020`).
- **Splits in E2 & E3:**
  - In **E2(d)**, leave-one-seed-out cross-validation uses `2` seeds as the hyperparameter `validation` fold and the remaining `1` seed as the out-of-fold `test` evaluation, cycling across all `3` seeds (`n = 216` out-of-fold runs per condition).
  - In **E3**, `fit` shares are $\alpha \in \{0.05, 0.10, 0.20, 0.50, 1.00\}$ (`180` runs/condition) and the extrapolated `held-out` share is $\alpha = 0.02$ (`36` runs/condition).
- **Censoring-aware individual-run nonlinear Tobit estimator:**
  For a set of runs $r$ (retaining all right-censored `status = +1` runs at $\ln 2^{28}$ via `scipy.special.log_ndtr`), maximize weighted censored-normal log-likelihood:
  $$\ln T^\star_r = \mu_{\text{size}_r} + e_K \ln K_r + \ln\!\left(1 + \frac{\tau}{\alpha_r}\right) + \sigma \epsilon_r, \quad \tau = e^{\eta} > 0,$$
  where $\tau = T_1 / T_0$ is the turnover share ($B_{\text{crit}} = 128 \tau$) and $f_0 = 1 / (1 + \tau) = T_0 / (T_0 + T_1)$ is the $\alpha = 1$ step-floor fraction!
- **Independent second-fitter check:** Every nonlinear least-squares and nonlinear Tobit fit is refit from an independent starting point with a second optimizer (`L-BFGS-B` vs `BFGS` / `Nelder-Mead` vs `least_squares`), requiring relative agreement $\le 10^{-4}$.
- **Uncertainty:** `20,000` two-stage cluster bootstrap draws (`analysis_seed = 27120126`), resampling the `3` seeds (`25101, 25202, 25303`) with replacement and the `3` targets within each complexity level ($n \in \{8, 32\}$) with replacement. All LR choices are re-executed inside every draw.
- **Compute & harness:** CPU-only (`no LLM, python on skampere1`, `< 5` CPU-minutes, `0` GPU-hours). Every subplot in `exp27_reanalysis_results.png/.pdf` calls `ax.grid(True)`.

**TLDR-end:** [the-difficulty-confound: Exp 27 exploratory protocol] Exploratory CPU reanalysis protocol locked before coding: `20,000`-draw two-stage bootstrap CIs, censoring-aware nonlinear Tobit, interior-LR / grid-edge / leave-one-seed-out sensitivity checks, and $\alpha = 0.02$ extrapolation backtests on Experiment 25's 2,880 runs.
