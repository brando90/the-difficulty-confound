# Experiment 30 · Math to poetry transfer (12-30-2026)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/wave4/results.md>

**Status:** INTERIM · 22/49 complete. **Last updated:** 12-30-2026 23:03 CST.

**Hard math did less damage than easy math, but both hurt poetry prediction.** On the one matched seed, training directly on poetry reduced loss by 0.12631 bits per byte. Hard math raised it by 0.02404 and easy math by 0.02601. Resampling the books cannot tell us how the result varies across training seeds. All nine official decisions remain **NOT_ESTABLISHED**.

## What changed

| Phase | State | Evidence |
|---|---|---|
| Previous archive | DONE | [21/49 verified](../results.md), 1,247 metric rows, unchanged |
| Analysis freeze | DONE | [f81b80f2](../PREREG.md) before new retrieval and analysis. Training had already begun and the previous archive was known. |
| Harvest at 22:47:11 CST | DONE | [22/49 verified](inventory.json), 0 failed, 0 running claims, 1,312 unique rows. Poetry seed 0 adds 65. [Last receipt](cutoff.tar.xz) agrees with the earlier snapshot on every field except time. |
| Interim analysis | DONE | [Numerical results](summary.json) and [independent replay](verify_wave4.py). No final test or new p-value. |
| Independent review | DONE | [Light QA](../qa/qa_wave4.md), 1 model, 1 stage. Zero critical issues. All four reporting fixes checked. |
| Frozen plans | PENDING | g1 14/16, g2 9/13, g3 14/37. Counts overlap. A1, A2, A crossover, A3a, A3b, B1, B2, C1 and C2 require 49/49 and the original verifiers. |

## Matched test set

The same 1,000 passages cover 1,362,924 bytes in 15 Gutenberg books held out of fine-tuning. Pretraining exposure is unknown. The base model is Qwen/Qwen2.5-0.5B at step 0. Each full fine-tune used 610 updates of 32 sequences of 2,048 tokens (39,976,960 tokens), AdamW, 10 warmup steps, learning rate 0.000005, bfloat16 on an NVIDIA H100 80 GB. A pilot used seed 0 and held-out level 1 and 3 math losses to choose the rate. It did not use poetry. We scored saved teacher-forced losses at step 610. No generation or model judge enters this comparison. [Training and evaluation details](../PREREG.md).

Loss is summed negative log probability in bits divided by bytes (zero or higher, lower is better). Gain is base loss minus trained loss on the same data. Positive values improve on the base. Each row is a single measurement, with seed 0 the only common seed across math, poetry and web. The [earlier three-seed math comparisons](../results.md) average over seeds 0, 1 and 2.

| Training | Loss (bits per byte) | Gain (bits per byte) |
|---|---:|---:|
| Base | 1.54454 | 0 |
| Hard math (H) | 1.56857 | −0.02404 |
| Easy math (E) | 1.57055 | −0.02601 |
| Poetry (P) | 1.41823 | +0.12631 |
| Web (N) | 1.53951 | +0.00503 |

## How much of the direct gain transfers?

D is the direct poetry gain in bits per byte. B1 and B2 are signed, unbounded ratios. B1 divides the hard-math gain by D. B2 divides easy loss minus hard loss by D. A positive B2 means hard training beats easy training, even if neither beats the base. A ratio of 1 equals the whole direct gain.

| Quantity | Estimate | Paired passage 95% | Paired book 95% | Paired book 97.5% | Leave one book out, range |
|---|---:|---|---|---|---|
| D | 0.12631 | [0.12315, 0.12952] | [0.08762, 0.15595] | — | [0.10202, 0.13800] |
| B1 | −0.19030 | [−0.19628, −0.18458] | [−0.25415, −0.15935] | [−0.26248, −0.15700] | [−0.22940, −0.17749] |
| B2 | +0.01561 | [0.01106, 0.02023] | [0.00250, 0.04324] | [0.00129, 0.04589] | [0.01221, 0.03382] |

Percentile bootstrap intervals pair the same draws across arms and retain byte weights. The nominal passage analysis used 10,000 draws with seed 20261018. The whole-book analysis used 20,000 with seed 20261230. The latter keeps related passages together and widens both intervals. The 97.5% intervals use Bonferroni correction across the two ratios for a 5% family error budget. D was nonpositive in 0/10,000 and 0/20,000 draws respectively. The last column spans the 15 exclusions. All intervals condition on seed 0. They quantify sampling of text only.

**What could change the conclusion?** Across the three math seeds, easy minus hard loss is 0.00336419 bits per byte. B2 reaches 0.05 at mean D = 0.06728380. Given seed 0, the two missing poetry gains would need to average 0.03777074 to reach equality. A smaller average with positive pooled D puts the point estimate above 0.05. This calculation neither forecasts missing seeds nor tests an interval endpoint.

The [original plan](../../gpu/g2_cross_domain_math_vs_poetry/PLAN.md) requires B1 at most 0.10 with upper 95% endpoint below 0.25 for support, and a lower endpoint above 0.25 for falsification. B2 requires an upper endpoint at most 0.05 for support, and a lower endpoint above 0.05 with all seeds above 0.05 for falsification. Other outcomes are unresolved. These single-seed checks cannot decide either prediction. The [ICML disclosure](../PREREG.md#icml-2027-submission-form) is **Yes**.

## Reproduce and resume

[Compare snapshots](../HOW_TO_READ_RESULTS.md) · [Eight-page paper and appendices](../../../paper_latex_and_notes/icml2027/00_main_icml2027.pdf) · [Technical report](../../../paper_latex_and_notes/mega_tech_report/mega_tech_report.pdf) · [Readiness assessment](../../../paper_latex_and_notes/icml2027/HONEST_WAVE4_12-30-2026.md)

From the Experiment 30 folder run `python3 wave4/verify_wave4.py` and `python3 -m pytest -q test_exp30.py wave4/test_wave4.py`. [Checksums](ARTIFACT_SHA256.json) cover the new code, receipts and outputs.

At the cutoff, Sherlock arrays `57067274_[44-45,47-48%8]` (poetry and web seeds 1–2) and `57067278_[7-8,15-35%8]` (23 mixtures) were pending priority. See [all 27 missing IDs](inventory.json). The next harvest command from the Experiment 30 folder is `python3 wave4/harvest.py "$(mktemp -d)/raw"`. Use a fresh snapshot and retain this one. [Checkpoint](../CKPT_wave4.md). No additional training or paid API calls. Cost $0.00.

**TLDR-end:** [the-difficulty-confound: Wave 4] Hard math worsened poetry prediction on the only matched seed. All nine decisions await the full registry.
