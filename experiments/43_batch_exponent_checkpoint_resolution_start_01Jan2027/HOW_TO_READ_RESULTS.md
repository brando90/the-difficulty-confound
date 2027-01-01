# Experiment 43 correction and exact replay

**01-01-2027 · Codex for Brando Miranda.** The 165 archived SmolLM2 trajectories give the same results under exact decimal threshold comparisons. The [original analysis](analysis.json) still shows a decrease in the batch-size exponent on the native grids. The sign in Experiment 42 and the change on the shared grids remain unresolved. Two details in the [frozen release](results.md) need correction.

## Use the exact replay

Run from the repository root with Python 3.11 or newer and the source Git objects available locally.

```bash
exp=experiments/43_batch_exponent_checkpoint_resolution_start_01Jan2027
python3 -B "$exp/analyze_exact.py" --check
python3 -B -m unittest discover -s "$exp" -p 'test_*.py'
```

[analyze_exact.py](analyze_exact.py) reads each recorded decimal loss as an exact fraction. It reuses the original metadata checks, observation grids, interpolation rule and seed resampling. Use the command without `--check` to print the receipt to standard output. The [original six files](ARTIFACT_SHA256.json) remain pinned for reproduction. The [correction checksums](CORRECTION_SHA256.json) cover this note, the new entry point and its [regression tests](test_analyze_exact.py).

## Threshold equality counts as a hit

The [protocol](PROTOCOL.md) requires a drop of at least 0.055 nats per token from the step-zero test loss. For example, a fall from 2.376190 to 2.321190 by the first checkpoint at 32,768 tokens meets this threshold exactly. Binary floating-point subtraction gave 0.054999999999999716, so the [original code](analyze.py#L73-L85) incorrectly recorded a right-censored run. The correct bracket is (0, 32,768], left-censored. A later improvement of exactly 0.055 is still a hit. A smaller improvement counts as a rebound.

Across all 1,815 archived checkpoints the closest drop was 0.000048 nats per token away from the cutoff. The corrected replay matches `analysis.json` byte for byte at its published precision, including all seven interval views, summaries of 20,000 seed-block resamples per view and the 11 frozen gate decisions. The native interpolated exponents remain +0.719234 for Experiment 41 and −0.075654 for Experiment 42. The [original uncertainty analysis](results.md) still applies.

## The two studies used different test packings

The [Experiment 43 data description](results.md#data-and-estimand) incorrectly attributes the reuse claim to the Experiment 42 results summary. It appears in [Experiment 42’s reading guide, line 9](../42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/HOW_TO_READ_RESULTS.md#L9). The [Experiment 42 results, line 18](../42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/results.md#L18) give seed 42000. Both summaries agree with the corresponding original metadata files at source commit `00e8adbad36e7e3887d08cdd143d40fb8a65ab7c`.

| Experiment and source records | Packing seed | Held-out SHA-256 |
| --- | ---: | --- |
| 41 · [metadata](../41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/raw/data_meta_smollm2_360m.json#L8-L18) · [summary](../41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/summary41.json#L1732-L1749) | 41000 | `4ef13f37f2b4b8d57948373a1350b6088f871373590fc72f65207cf8693fdda8` |
| 42 · [metadata](../42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/raw/data_meta_smollm2_360m.json#L8-L18) · [summary](../42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/summary42.json#L57-L67) | 42000 | `6090b3d5bd018a87a33f4bcc3065954bc78d71a4b025a694d9578045bfd4f796` |

Both used the official Massive Multitask Language Understanding (MMLU) test split. Different packed samples and training seeds limit what the comparison can attribute to checkpoint spacing alone.
