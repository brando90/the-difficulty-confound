# How to read Experiment 42 results

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/HOW_TO_READ_RESULTS.md>

This note clarifies frozen Exp 42 outputs. It does not change `PREREG.md`, `PROTOCOL.md`, `run42.py`, `analyze42.py`, or `verify42.py`.

## Split, metric, and gates

- Data: MMLU next-token NLL on `128` packed `256`-token held-out `test` chunks (`32,640` predictions from `14,015` items; packing seed `42000`). This reuses the Exp 41 MMLU packing.
- Threshold: `Delta_star = 0.055` nats below step-0 `test_nll`.
- Uncertainty: `20,000`-draw 5-seed block bootstrap 95% CIs. Holm-Bonferroni `m=4` on `{G1, G2, G4a, G4b}`.
- RMSE cut = `(RMSE_baseline − RMSE_Eq1) / RMSE_baseline`. Negative means Eq. (1) is worse.

## Checkpoint resolution

The first post-step-0 checkpoint is one optimizer step = `32,768` tokens. In the gated grid, `17/20` held-out `B=128` runs reach `Delta_star` on that first step (`5/5` at `α=1`, `5/5` masked `0.5`, `5/5` masked `0.25`, `2/5` masked `0.125`). Those `T*` values are interpolated inside step 1. Pre-registered verdicts stay as frozen: G2 `SUPPORTED`; G1/G4a/G4b `NOT_ESTABLISHED`. Do not read the negative `e_B` point estimate as a resolution-matched reversal of Exp 41's fixed-LR step floor.

## Figure

`exp42_g4b_batch_scaled_lr.png` / `.pdf` was produced by frozen `analyze42.py`, which draws a y-axis grid only and does not name the `test` split on the axis. Read the plotted masked elasticity as held-out MMLU `test` next-token NLL.

## Post-data test mutation

After gated scores existed, `test_exp42.py` changed the G4b Holm-p mutation from `1.0` to `0.0` because the observed Holm p is already `1.0`. Frozen analysis files were not edited.
