# SmolLM2 batch-size scaling under checkpoint censoring

**As of 01-01-2027 · Experiment 43 · Wave 6 secondary analysis.**

**Checkpoint resolution can account for the apparent negative sign in Experiment 42.** The frozen interpolation gives a batch-size exponent of `+0.719` in Experiment 41 and `−0.076` in Experiment 42. Using native checkpoints and treating first-step hits as left-censored gives ranges of `[+0.450, +0.950]` and `[−∞, +0.250]`, respectively. The native brackets still bound Experiment 42 minus Experiment 41 above by `−0.200`. This decrease survives all ten seed omissions. On the common token grid, both a decrease and no change are compatible with the crossing brackets. The archive supports a decrease under native observation and leaves the negative sign and its cause unresolved.

## Data and estimand

The input is the project-authorized archive at Git commit `00e8adbad36e7e3887d08cdd143d40fb8a65ab7c`. It contains 105 Experiment 41 and 60 Experiment 42 SmolLM2 trajectories (1,815 total checkpoints). The exponent uses 15 all-target runs per experiment, five seeds each at batches of 8, 32 and 128 sequences of 256 tokens. Each archived checkpoint scored 128 packed chunks with 32,640 next-token predictions drawn from the 14,015-item post-deduplication pool of the official Massive Multitask Language Understanding (MMLU) `test` split. Both studies already scored that public split. The runner and preregistration record distinct packing seeds (`41000`, `42000`) and distinct training seeds (`41401–41405`, `42101–42105`). Experiment 42's results summary describes the packing as reused, while its preregistration and runner specify fresh packing. This analysis uses the settings identified in the runner.

The model was `HuggingFaceTB/SmolLM2-360M` (362 million parameters), full fine-tuning in bfloat16 with AdamW (betas 0.9 and 0.95, weight decay 0, gradient clip 1), cap 524,288 training tokens. Experiment 41 used H200 graphics processing units, fixed learning rate `1e-4` and a microbatch limit of 32. Experiment 42 used RTX A4000 graphics processing units, microbatches of 4, gradient checkpointing and learning rates `5e-5 / 1e-4 / 2e-4` for batches `8 / 32 / 128`. The original harness measured aggregate next-token negative log-likelihood, in nats per token, where lower is better. This offline analysis ran on the local central processing unit. [Experiment 41 protocol](../41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/PREREG.md) · [Experiment 42 protocol](../42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/PREREG.md) · [Experiment 42 results](../42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/results.md)

For each run, the locked threshold is a `0.055`-nat-per-token improvement from its own step-zero test loss. We use `(0, first checkpoint]` when the first post-zero checkpoint meets the threshold, `(previous checkpoint, hit checkpoint]` for a later first hit, and `(last checkpoint, ∞)` for a noncrossing. The exponent `e_B` is the dimensionless slope of log training tokens to reach the threshold against log batch size. Zero means the same geometric-mean token cost at the two endpoint batches. One matches a fixed number of updates. Positive values mean higher cost at larger batches. At these equally spaced log batch sizes, the fitted slope is the mean across seed blocks of `[ln(T_128) − ln(T_8)] / ln(16)`. Batch 32 has zero slope weight, and the two endpoint times determine the range. We bound each time independently using its crossing bracket, including unrestricted positive times for left censoring. An infinity is an unbounded limit, and displayed ranges include their infimum and supremum as a closure.

## How much the observation grid changes the result

Each experiment column uses the same 15 test-loss trajectories on every row. Each point estimate uses the frozen interpolation convention (linear in tokens for the first interval, linear in log tokens thereafter). Brackets next to points are descriptive 95% percentile intervals from 20,000 seed-block resamples, with the two experiments resampled independently and all three batch runs kept together within each seed. The Monte Carlo seed is `43001`. The change column subtracts the Experiment 41 exponent from the Experiment 42 exponent. A negative change means a lower exponent in Experiment 42.

| First common post-zero token checkpoint | Exp. 41 interpolated [95%] | Exp. 42 interpolated [95%] | Exp. 42 minus 41 interpolated [95%] | Exp. 41 identified range | Exp. 42 identified range | Exp. 42 minus 41 identified range |
|---|---:|---:|---:|---:|---:|---:|
| Native, batch-specific | +0.719 [0.671, 0.748] | −0.076 [−0.097, −0.044] | −0.795 [−0.839, −0.739] | [0.450, 0.950] | [−∞, 0.250] | [−∞, −0.200] |
| 32,768 | +0.471 [0.461, 0.486] | −0.101 [−0.111, −0.086] | −0.571 [−0.590, −0.553] | [0, +∞] | [−∞, +∞] | [−∞, +∞] |
| 65,536 | +0.317 [0.310, 0.325] | −0.051 [−0.060, −0.042] | −0.368 [−0.380, −0.356] | [−∞, +∞] | [−∞, +∞] | [−∞, +∞] |
| 131,072 | +0.171 [0.167, 0.175] | +0.003 [−0.006, 0.012] | −0.169 [−0.179, −0.159] | [−∞, +∞] | [−∞, +∞] | [−∞, +∞] |

The finest common grid keeps 0, 32,768, 65,536, 98,304, 131,072, 196,608, 262,144, 393,216 and 524,288 tokens. The coarser grids drop only the early positive checkpoints. Relative to the native interpolation, the magnitudes of the three common-grid differences shrink by 28%, 54% and 79%, respectively. The Experiment 42 interpolated sign turns weakly positive on the coarsest grid. Its seed interval there spans zero.

At native resolution, all five Experiment 42 runs at batch 128 in the all-target arm are left-censored in `(0, 32,768]`. All five batch-8 runs crossed in `(16,384, 32,768]`, so assigning the same time to the two batches produces zero, and earlier or later batch-128 times produce either sign. In Experiment 41, the native batch-128 hits were all in `(32,768, 65,536]`. Its batch-8 hits came much earlier, so the native ranges separate across experiments even though the Experiment 42 range spans zero. On the finest common grid, Experiment 41 still has strictly later batch-128 hits than batch-8 hits under the open-lower-endpoint convention. The slope can approach zero arbitrarily closely, so its closed range has no positive margin. In Experiment 42 all 15 runs meet the threshold by the first common checkpoint, leaving both endpoint times free to vary inside the same interval.

| Observation grid | Exp. 41 all 105 runs, left / interval / right | Exp. 42 all 60 runs, left / interval / right | Exp. 41 all-target 15 runs, left / interval / right | Exp. 42 all-target 15 runs, left / interval / right |
|---|---:|---:|---:|---:|
| Native | 0 / 105 / 0 | 17 / 43 / 0 | 0 / 15 / 0 | 5 / 10 / 0 |
| Common 32,768 | 53 / 52 / 0 | 35 / 25 / 0 | 10 / 5 / 0 | 15 / 0 / 0 |
| Common 65,536 | 75 / 30 / 0 | 54 / 6 / 0 | 15 / 0 / 0 | 15 / 0 / 0 |
| Common 131,072 | 95 / 10 / 0 | 60 / 0 / 0 | 15 / 0 / 0 | 15 / 0 / 0 |

At native resolution, 17/20 Experiment 42 batch-128 runs across all arms were left-censored, including the five used for the exponent. No trajectory returned above the loss threshold at a later recorded checkpoint after its first hit (0/165). Each of the 495 thinned brackets contains its native bracket. Rounding the native brackets outward onto each common grid yields the same censor-aware ranges as re-detecting crossings after dropping checkpoints. Undetected excursions between archived checkpoints remain possible. The ranges apply to positive continuous token-equivalent crossing times under the assumption that such an excursion did not precede the first detected hit. The archive directly observes loss only at the recorded updates.

## Seed sensitivity

Taking the 2.5th percentile of the lower limits and the 97.5th percentile of the upper limits over the same 20,000 seed resamples gives native outer envelopes `[0.350, 1.000]` for Experiment 41, `[−∞, 0.250]` for Experiment 42, and `[−∞, −0.100]` for their difference. The common-grid envelopes equal the respective identified ranges above. These envelopes summarize censoring and seed sensitivity conditional on the archived test packings. Five seeds per experiment give limited population precision.

Each omission drops one complete seed block from one experiment (12 runs there and 15 in the other experiment for the difference). Each per-experiment range below spans five interpolated fits. Each difference range spans ten fits. These min–max ranges are sensitivity checks, not confidence intervals.

| Observation grid | Exp. 41 interpolation after one seed omission | Exp. 42 interpolation after one seed omission | Exp. 42 minus 41 interpolation after one seed omission |
|---|---:|---:|---:|
| Native | [0.711, 0.743] | [−0.091, −0.069] | [−0.819, −0.787] |
| Common 32,768 | [0.463, 0.473] | [−0.108, −0.097] | [−0.578, −0.564] |
| Common 65,536 | [0.313, 0.319] | [−0.055, −0.047] | [−0.371, −0.364] |
| Common 131,072 | [0.170, 0.174] | [−0.00029, +0.00640] | [−0.172, −0.165] |

The native interval upper limit on the difference ranges from `−0.250` to `−0.1875` across the ten omissions. Every Exp. 42 native identified range is `[−∞, 0.250]` after dropping a seed. Every common-grid difference remains unbounded in both directions, whether crossings are re-detected or the native brackets are rounded outward. Dropping seed `42105` changes the Exp. 42 interpolation sign on the 131,072-token grid. The full seed-level results are in the [analysis receipt](analysis.json).

## Interpretation and gates

The native archive allows a lower exponent even when the Experiment 42 slope is positive. The shared grid loses the early observations that pin down the decrease. The two regimes also differ in learning rate, seed blocks, packing, and execution settings. The archive contains no matched-seed, matched-packing counterfactual and no measurements inside the first batch-128 optimizer update. Those gaps prevent a causal attribution of the shift to checkpoint resolution or to the learning-rate schedule. The analysis is retrospective.

Experiment 41's SmolLM2 G1 remains `SUPPORTED` under its frozen protocol and G4b remains `NOT_ESTABLISHED`. Experiment 42's G1 (`e_B > 0.20` with the original confidence and seed criteria), G4a and headline G4b remain `NOT_ESTABLISHED`. Its G2 and secondary G3 remain `SUPPORTED`. G4b still requires at least a 15% cut in held-out masked log root mean squared forecast error against the batch-aware two-dimensional power law, with the remaining original criteria. The frozen Exp. 42 cut is `−103.6% [−134.5%, −78.1%]` on the archived extrapolation, with 20,000 seed-block draws. This analysis does not retest forecast gates. Experiment 30 has no role in eligibility for this analysis. The 01-01-2027 Sherlock receipt records 22/49 registry completions, 27 pending GPU tasks and zero failures for Experiment 30.

## Implementation checks

The offline replay verified 165 trajectory CSV hashes and 12 supporting-file hashes, matched both frozen exponent points within `1e-10`, and reproduced the machine-readable receipt. The deterministic suite passed 18 tests, including left, interval and right censoring on known toy trajectories, both interpolation branches, a missed transient hit on a thinned grid, the least-squares endpoint bounds, and receipt integrity. [Reproduction commands](README.md)
