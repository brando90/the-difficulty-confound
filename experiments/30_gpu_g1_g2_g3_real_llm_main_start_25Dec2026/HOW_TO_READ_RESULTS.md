# Experiment 30 · Which snapshot should I use? (12-30-2026)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/HOW_TO_READ_RESULTS.md>

**As of 12-30-2026.** Start with the [Wave 4 results](wave4/results.md) and [current checkpoint](CKPT_wave4.md).
The first direct poetry run is now available. It adds 65 rows and completes one matched training seed.
All nine official comparisons remain **NOT_ESTABLISHED** until the complete suite passes verification.

| Snapshot (Central time) | Unique runs | Rows | Math | Math to poetry | Mixtures | Pending |
|---|---:|---:|---:|---:|---:|---:|
| [12-29-2026 archive](results.md) | 21/49 | 1,247 | 14/16 | 8/13 | 14/37 | 28 |
| [12-30-2026, 22:47](wave4/summary.json) | 22/49 | 1,312 | 14/16 | 9/13 | 14/37 | 27 |

Plans share runs. Adding columns would double count them. The project index and report use the newer snapshot for current coverage.
[README.md](README.md), [results.md](results.md) and [CKPT_exp30.md](CKPT_exp30.md) describe the earlier snapshot and remain byte-identical to the [original manifest](ARTIFACT_SHA256.json).
The [Wave 4 manifest](wave4/ARTIFACT_SHA256.json) covers the additional data and replay code.

Run `python3 verify30.py` from this directory to verify the original snapshot. Run `python3 wave4/verify_wave4.py` to check the matched losses, signed ratios, bootstrap intervals and sensitivity against the combined archive.
The [analysis freeze](PREREG.md) predates the new retrieval. It follows the original 21 runs.

**TLDR-end:** [the-difficulty-confound: Experiment 30] Use the 22/49 snapshot for current coverage. The earlier 21/49 archive remains reproducible.
