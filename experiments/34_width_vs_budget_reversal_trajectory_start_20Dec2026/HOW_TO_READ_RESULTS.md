# How to read Experiment 34 results (additive audit errata, 12-25-2026)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/HOW_TO_READ_RESULTS.md>

**As of:** 12-25-2026.

## Purpose

All original Experiment 34 files pinned in [ARTIFACT_SHA256.json](ARTIFACT_SHA256.json) remain byte-identical. This erratum records four audit clarifications without editing frozen files or deleting hash entries:

1. **Reproduction-cell count in `PROTOCOL.md`:** [PROTOCOL.md](PROTOCOL.md) line 8 writes `8 x 5 x 2 = 80 cells`, which is the number of `(seed, width, mixture)` trajectories per checkpoint. Across the three frozen checkpoints (`300, 1000, 3000`), the reproduction check verified all **`80 × 3 = 240` cells** (`0` mismatches, `0.0` bits difference in [repro_check.json](repro_check.json)).
2. **Bootstrap RNG seed in `extra34.py`:** [PROTOCOL.md](PROTOCOL.md) and [analyze34.py](analyze34.py) use `rng = np.random.default_rng(20261220)`, whereas [extra34.py](extra34.py) used `20261221`. [check_seed_diff34.py](check_seed_diff34.py) compares the committed peak-step intervals across all five widths: point estimates match to `0.000e+00` (`<= 1e-9`) and maximum CI bound difference is `0.2804` pp (pure discrete 8-seed Monte Carlo resample noise; zero verdict changes; see [seed_sensitivity34.json](seed_sensitivity34.json)).
3. **External `traj34.log` in `ARTIFACT_SHA256.json`:** `ARTIFACT_SHA256.json` pins `traj34.log` (`4a91e3187c1a80b927c977b8ebfa5eb463a54fbf8d74db2f659205ff00768e22`), which remained on the original x86 analysis box alongside `runs/` rather than being committed to git. The entry is retained transparently rather than silently removed.
4. **Freeze-commit receipt:** `PROTOCOL.md` was written before non-frozen evaluations and committed together with the completed artifacts in `00cfe27e` rather than in a separate prior freeze commit.
