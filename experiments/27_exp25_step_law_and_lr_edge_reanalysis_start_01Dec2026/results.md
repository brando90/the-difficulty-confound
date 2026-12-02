# Exploratory Results: Experiment 27, Censoring-Aware Confidence Intervals, Grid-Edge Sensitivity, and Cross-Validation of Experiment 25's Step-Plus-Token Law

**As of:** 12-01-2026. **Status:** **EXPLORATORY** (post-hoc secondary CPU analysis on Experiment 25's committed outputs; prospective batch-size test is running separately in [Experiment 26](../26_batch_size_critical_batch_elasticity_start_01Dec2026/PROTOCOL.md)).

## Provenance and Measurement Metadata

- **Data & splits:** Experiment 25 committed `tstar.csv` (`n = 2,880` runs across `2` sizes `S`/`M`, `6` targets at $n \in \{8, 32\}$, `16` `(condition, alpha)` settings over $\alpha \in \{0.02, 0.05, 0.10, 0.20, 0.50, 1.00\}$, `5` LR multipliers `[0.5, 1, 2, 4, 8]`, `3` seeds `25101, 25202, 25303`), evaluated on held-out `test` documents (`1,024` docs/target, `eval_seed = 20261020`, zero `train` overlap). In-sample LR tuning is explicitly labeled and compared against **leave-one-seed-out cross-validation** (`2` training seeds select LR, `1` held-out seed evaluated; `n = 216` out-of-fold runs/condition) and held-out $\alpha = 0.02$ extrapolation (`n = 180` fit runs at $\alpha \ge 0.05$, `n = 36` held-out runs at $\alpha = 0.02$).
- **Metrics:** Step-floor share $f_0 = T_0 / (T_0 + T_1) \in (0, 1)$ (unitless fraction of the $\alpha = 1$ data bill $T^\star$ paid as a share-independent cost; higher means more step-limited); fixed bill $T_0$ and target-proportional bill $T_1$ (millions of $2^{20}$ tokens to cross $\varepsilon^\star = 0.10$ bits/token, lower is better); implied step floor $S_0 = T_0 / 16{,}384$ steps; critical batch size $B_{\text{crit}} = 128 \cdot T_1 / T_0$ target documents/step; relative log-bill root-mean-squared error (RMSE) reduction $1 - \text{RMSE}_{\text{two-term}} / \text{RMSE}_{\text{power}}$.
- **Uncertainty:** 95% percentile intervals from two-stage cluster bootstrap (`3` seed blocks x `3` targets/level, `20,000` draws, `0` degenerate, seed `27120126`; LR selection re-executed inside every draw; `p-val=n/a`).
- **Model, harness & compute:** Original trajectories trained on causal transformers `S` (`3,159,552` non-embedding params) and `M` (`25,220,096` non-embedding params) via custom PyTorch launcher on SNAP `skampere2` H200 GPUs; all statistical fits, bootstrap intervals, and audits here produced by **`no LLM, python on skampere1`** (CPU-only, `943.94s`).

## E1: Two-Stage Bootstrap Intervals for $T^\star(\alpha) \approx T_0 + T_1 / \alpha$ (`n = 216` Tuned Runs/Condition)

| Condition | Geo-mean $T_0$ (M tok) [95% CI] | Geo-mean $T_1$ (M tok) [95% CI] | Geo-mean $f_0 = T_0/(T_0+T_1)$ [95% CI] | Indiv. Tobit $f_0$ [95% CI] | Implied $S_0$ steps [95% CI] | Implied $B_{\text{crit}}$ (target docs/step) [95% CI] |
|---|---|---|---|---|---|---|
| `hmm` | 12.54 [10.4, 13.4] | 0.92 [0.783, 0.97] | **93.2%** [91.9%, 94.2%] | **93.2%** [91.9%, 94.2%] | 803 [666, 860] | 9.4 [7.86, 11.2] |
| `iid` | 11.96 [9.97, 13] | 1.38 [1.09, 1.6] | **89.6%** [88.7%, 90.8%] | **89.6%** [88.7%, 90.8%] | 766 [638, 832] | 14.8 [13, 16.4] |
| `masked` | 12.61 [10.7, 13.6] | 1.33 [1.03, 1.5] | **90.5%** [89.6%, 92.4%] | **90.5%** [89.6%, 92.4%] | 807 [687, 872] | 13.5 [10.5, 14.8] |

Every condition and every seed exceeds the `75%` exploratory reference line under both geometric-mean nonlinear least squares and individual-run censoring-aware nonlinear Tobit.

![Experiment 27 reanalysis](exp27_reanalysis_results.png)

## E2: Sensitivity to the `33/64` Learning-Rate Grid-Edge Cells and In-Sample Selection

Subtraction orders: `interior minus full` = $f_0(\text{restricted to } \{1\times, 2\times, 4\times\}) - f_0(\text{full } \{0.5\times..8\times\})$; `LOSO-CV minus in-sample` = $f_0(\text{leave-one-seed-out LR}) - f_0(\text{in-sample LR})$.

| Condition | Interior `{1x,2x,4x}` $f_0$ [95% CI] | Interior minus Full $\Delta f_0$ (pp) [95% CI] | Non-edge cells (`31/64`) Tobit $f_0$ | LOSO-CV Tobit $f_0$ [95% CI] | LOSO-CV minus In-Sample $\Delta f_0$ (pp) [95% CI] | Fixed-LR Tobit $f_0$ range (`0.5x..8x`, incl. `156` censored) |
|---|---|---|---|---|---|---|
| `hmm` | 93.9% [93.1%, 94.9%] | +0.73 [+0.17, +1.79] pp | 89.8% (`n=81`) | 93.0% [91.3%, 94.6%] | -0.16 [-0.93, +0.68] pp | `88.8%`–`93.8%` |
| `iid` | 91.6% [89.8%, 93.1%] | +1.98 [+0.77, +3.24] pp | 88.0% (`n=117`) | 89.0% [88.4%, 90.8%] | -0.65 [-1.57, +0.91] pp | `63.2%`–`91.9%` |
| `masked` | 92.4% [91.1%, 93.9%] | +1.94 [+0.42, +3.17] pp | 91.8% (`n=81`) | 90.1% [88.6%, 91.7%] | -0.36 [-2.20, +0.18] pp | `75.4%`–`92.3%` |

## E3: Extrapolation Backtest to Held-Out $\alpha = 0.02$ (`fit`: $\alpha \in \{0.05..1.0\}$, `n = 180`; `held-out`: $\alpha = 0.02$, `n = 36`/Condition)

Subtraction/ratio order: `1 - RMSE(two-term) / RMSE(power)`, where positive means $\ln(T_0 + T_1/\alpha)$ predicts held-out $\alpha = 0.02$ more accurately than constant-slope $a - e_\alpha \ln \alpha$.

| Condition | Power-law RMSE (ln tokens) | Two-term RMSE (ln tokens) | Relative RMSE reduction [95% CI] |
|---|---|---|---|
| `hmm` | 0.581 | 0.326 | **43.8%** [32.4%, 61.6%] |
| `iid` | 0.551 | 0.383 | **30.6%** [15.4%, 52.7%] |
| `masked` | 0.554 | 0.320 | **42.2%** [26.5%, 77.6%] |

## E4: Audit of Experiment 25 Files and `ARTIFACT_SHA256.json`

- Verified SHA-256 checksums on `6` Experiment 25 artifacts (`PASS`), and independent second-fitter parity across all `96` fitted quantities (`PASS`, max relative difference `8.10e-07`).
- **Documented prose discrepancy 1 (no frozen file edited):** RESULTS_alpha_elasticity.md line 85 (report25.py line 338) states 'count of the 16 (size, n, alpha) cells per arm; alpha = 1 has 4', whereas each non-target condition actually has 20 (size, K, alpha<1) settings (2 sizes x 2 levels x 5 shares < 1; counts listed sum to 20, total 4 + 20*3 = 64).
- **Documented prose discrepancy 2 (no frozen file edited):** RESULTS_alpha_elasticity.md line 80 (report25.py line 321) writes in a sentence about `masked` that 'T0 / 16,384 tokens per step approx 803 steps' using hmm's T0 = 12.54M (93.1%), whereas masked has T0 = 12.61M (90.4%, 807 steps).

**TLDR-end:** [the-difficulty-confound: Exp 27 exploratory reanalysis] Across 20,000 two-stage bootstrap draws on Experiment 25's 2,880 runs (`no LLM, python on skampere1`), the $\alpha=1$ step-floor share $T_0/(T_0+T_1)$ is `93.2% [91.9%, 94.2%]` (`hmm`) and `90.5% [89.6%, 92.4%]` (`masked`), shifts by at most ~2 pp under interior-only `{1x,2x,4x}` or leave-one-seed-out LR selection, and cuts held-out $\alpha=0.02$ extrapolation RMSE by `43.8%`–`42.2%` over a single-slope power law.
