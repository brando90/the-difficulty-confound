# Results: Experiment 26, Batch-Size and Extended-LR Test of Step-Limited Dilution Elasticity

**As of:** 12-01-2026.
**Data & splits:** Held-out `test` split (`n = 1,024` 128-token documents/target, `eval_seed = 20261020`, zero overlap with `train` and `validation`); learning-rate choices use independent `validation` split (`n = 256` documents/target, `val_seed = 20261201`); zero-shot law backtest fits at `B = 128` (`n = 72` runs) and evaluates on held-out batch sizes `B in {16, 64}` (`n = 144` runs). Disclosed pilot (`48` runs on dedicated `seed = 26919`, `hmm_n032_p1`) is excluded from all gated fits.
**Metric:** Data bill $T^\star$ (tokens to reach held-out `test` learning error $\varepsilon_{\text{learn}} \le 0.10$ bits/token, range $[2^{18}, 2^{26}]$, lower is better; reference $0$ bits/token = exact forward-algorithm Bayes limit).
**Uncertainty:** 95% percentile intervals from two-stage cluster bootstrap (`3` gated seeds `26101, 26202, 26303` x `2` targets/level across $n \in \{8, 32\}$, `20,000` draws, `0` degenerate; `p-val=n/a`).
**Models, harness & hardware:** Causal decoder-only transformers `S` (`3,159,552` non-embedding params) and `M` (`25,220,096` non-embedding params), custom PyTorch launcher on `skampere1` GPUs 1, 2, 3, 4 (`NVIDIA A100-SXM4-80GB`; `552` gated runs = `81.17` summed job-slot hours (about 4 jobs time-share each GPU, so physical GPU-card-hours are about a quarter of this; the autopilot caps physical card-hours at 24.0) + `1.9072` pilot GPU-hours; `552/552` replay-verified; statistical analysis: `no LLM, python on skampere1`).

## Pre-Registered Gates (Equal Prominence)

| Gate | Quantity (subtraction order in words) | Estimate | 95% CI | Per seed | Verdict | Predicted |
|---|---|---|---|---|---|---|
| **G1** | e_B(alpha=1): log-token slope on +ln B across B in {16, 64, 128} | 0.619 | [0.576, 0.673] | 0.578, 0.641, 0.638 | **SUPPORTED** | SUPPORTED |
| **G2** | e_alpha(hmm, B=16) minus e_alpha(hmm, B=128) | 0.31 | [0.189, 0.445] | 0.256, 0.385, 0.288 | **SUPPORTED** | SUPPORTED |
| **G3** | 1 - RMSE(step_law) / RMSE(token_law) on held-out B in {16, 64} | 0.299 | [0.0486, 0.439] | 0.198, 0.374, 0.405 | **SUPPORTED** | SUPPORTED |
| **G4** | e_alpha(masked, B=16) minus e_alpha(masked, B=128) | 0.233 | [0.0844, 0.29] | 0.297, 0.154, 0.242 | **SUPPORTED** | SUPPORTED |
| **G5** | B=128: e_alpha(hmm, validation-tuned [0.25x..32x]) minus e_alpha(hmm, fixed 4x) | 0.15 | [0.0841, 0.231] | 0.127, 0.192, 0.0959 | **SUPPORTED** | NOT_ESTABLISHED |

![Experiment 26 results](batch_elasticity_results.png)

## Elasticities Across Batch Sizes (Subgrid A, Held-Out Test, `n = 72` Runs per Fit)

| Condition | B = 16 [95% CI] | B = 64 [95% CI] | B = 128 [95% CI] | B=16 minus B=128 [95% CI] |
|---|---|---|---|---|
| `hmm` | 0.595 [0.478, 0.687] | 0.345 [0.288, 0.406] | 0.285 [0.179, 0.449] | 0.31 [0.189, 0.445] |
| `masked` | 0.726 [0.592, 0.825] | 0.541 [0.417, 0.696] | 0.493 [0.368, 0.554] | 0.233 [0.0844, 0.29] |

- **Out-of-sample critical-batch law (`G3`):** Held-out $B \in \{16, 64\}$ log-bill RMSE falls from `0.808` (`token_law`) to `0.566` (`step_law`), relative reduction `0.299 [0.0486, 0.439]`.
- **Disclosed pilot selections (`seed = 26919`, `hmm_n032_p1`):** `{"S|16": 1.0, "S|64": 8.0, "S|128": 16.0, "M|16": 4.0, "M|64": 8.0, "M|128": 4.0}`.
- **Extended LR grid at `B = 128` (`[0.25x, 4x, 8x, 16x, 32x]`):** validation-tuned `e_alpha(hmm) = 0.292` vs fixed `4x = 0.142`; grid-edge settings (`0.25x` or `32x`): `1/8`.
- **Independent second-fitter check:** `AGREE` (max relative difference `2.23e-05`).

**TLDR-end:** [the-difficulty-confound: Exp 26 results] Verdicts across 552 verified runs on skampere1 GPUs 1–4: G1 SUPPORTED, G2 SUPPORTED, G3 SUPPORTED, G4 SUPPORTED, G5 SUPPORTED.
