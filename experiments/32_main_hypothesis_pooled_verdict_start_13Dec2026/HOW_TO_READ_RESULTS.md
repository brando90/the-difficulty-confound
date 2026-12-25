# How to read Experiment 32 results (additive audit note, 12-25-2026)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/HOW_TO_READ_RESULTS.md>

**As of:** 12-25-2026.

## Purpose

The original Experiment 32 verifier ([verify32.py](verify32.py)) and receipts ([ARTIFACT_SHA256.json](ARTIFACT_SHA256.json)) are frozen and left byte-identical. `verify32.py` checked the pooled 10-point reversal gates, the largest-width lower bounds in `bits_reversal32.json`, and the negative width slopes, but did not explicitly assert the per-width positive-mean sign condition (`by_width[w] > 0` for all 5 widths) that is part of the frozen reversal gate rule in Studies 03, 04, 05, and 06.

## Additive verification

[verify32_per_width.py](verify32_per_width.py) checks all 10 committed contrasts in [results/recompute32.json](results/recompute32.json) (`03`: `e_low`, `e_high`; `04`: `e_low`, `e_high`; `05`: `e_low`, `e_high`; `06`: `e_low`, `e_high`, `pure_single_vs_double_low`, `pure_double_vs_single_high`) across all 5 widths (`50/50` width-mean cells). Every contrast has `5/5` strictly positive width means (`min = 0.24 pp` at Study 04 `e_high` width `384`). No frozen verdict or pinned hash changes.
