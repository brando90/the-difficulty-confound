# The Difficulty Confound · Submission assessment (12-30-2026, Wave 4)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/paper_latex_and_notes/icml2027/HONEST_WAVE4_12-30-2026.md>

**As of 12-30-2026.** The unified paper is not ready for the International Conference on Machine Learning (ICML) 2027. My scores below measure readiness on a ten-point scale. They are subjective judgments about the evidence, not probabilities.

| Submission | Readiness | What determines my score |
|---|---:|---|
| Controlled addition and difficulty measurement for Transactions on Machine Learning Research (TMLR) | **7.4/10** | The strongest full-paper fit. [Changing which carries occur together](../../experiments/archive/06_compositional_carry_marginal_matched/RESULTS_compositional.md) reverses the accuracy ranking even with matched answers and column-wise carry rates. The two opposite leads are 22.35 [20.60, 24.00] and 17.74 [14.62, 21.12] percentage points after 3,000 updates, with 95% intervals from 20,000 draws over eight paired seeds. Persistence depends on width and budget. |
| Focused transfer and training cost for ICML 2027 | **6.2/10** | In [210 fixed-rate runs](../../experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/results.md), both models beat the batch-blind forecast, but neither establishes a win over a power law using batch size. [60 follow-up runs](../../experiments/42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/results.md) leave the comparison unresolved under the prespecified success rule. The proposed model increased held-out error by 103.6% [78.1%, 134.5%] on SmolLM2. The interval resamples five seed blocks. |
| Unified ICML 2027 | **5.2/10** | The paper spans item difficulty, transfer and token cost. The controlled reversal cannot establish a general law for pretrained models. The [real-model family test](../../experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results.md) clears its Holm screen on 2/26 matrices, below the required 9. Only two model families qualify. |

**Award NO.** The current evidence supports a controlled counterexample. The large-model results do not establish either a general change in rankings or superior cost prediction against the strongest prespecified alternative.

## What the new run settles

On [1,000 passages in 15 held-out books](../../experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/wave4/summary.json), direct poetry training reduced prediction loss by 0.12631 bits per byte. Hard math increased loss by 0.02404. Relative to the direct gain, hard math scored −19.03% [−26.25%, −15.70%] against the base but +1.56% [0.13%, 4.59%] against easy math. These are Bonferroni-adjusted 97.5% intervals over 20,000 paired book resamples for Qwen2.5-0.5B, seed 0, after 39,976,960 tokens per full fine-tune. They cannot show that another seed would behave the same way.

This matters for the interpretation of transfer. A model can beat the one trained on easier material simply by losing less of its starting ability. Neither math model improved poetry prediction here. The three-seed math contrast puts the 5% point boundary at a mean gain of 0.03777 bits per byte for the two missing poetry seeds. The data cannot yet determine the final interval.

## What would change the verdict

**#1 blocker, [Experiment 30](../../experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/wave4/results.md).** Finish the remaining 27 runs on the existing arrays. Require 49/49 valid outputs, three successful frozen plan verifications and all nine decisions reported. The new archive adds poetry seed 0, leaving seeds 1 and 2 unobserved. It does not move my [Wave 3 scores](HONEST_ICML2027_AND_AWARD_ASSESSMENT_12-30-2026.md).

For [the cross-domain plan](../../experiments/gpu/g2_cross_domain_math_vs_poetry/PLAN.md), compare the fall in held-out poetry bits per byte after hard math with the fall after direct poetry training. A transfer ratio at most 0.10 with upper 95% endpoint below 0.25 supports limited transfer. A lower endpoint above 0.25 falsifies that prediction. For the hard-minus-easy advantage, an upper endpoint at most 0.05 supports the second prediction. A lower endpoint above 0.05 with all three seed values above 0.05 falsifies it. Otherwise the corresponding prediction remains unresolved. Even two supportive results would leave the power-law comparison and the family test unchanged.

## Submission disclosure

**Yes** to the [ICML question on analyses of newly collected data](https://blog.icml.cc/2026/12/28/introducing-protections-against-p-hacking-and-llm-based-p-hacking/). The paper uses new experimental outputs and synthetic data. The [Wave 4 plan](../../experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/PREREG.md) predates retrieval and the new analysis. It follows the earlier data collection and knowledge of 21 runs. The original study plans preceded those runs. Leave the optional anonymous registration URL blank. No anonymous registration is asserted or linked here.
