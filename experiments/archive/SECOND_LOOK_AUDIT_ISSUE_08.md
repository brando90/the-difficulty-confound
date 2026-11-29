# Second-Look Audit Record (GitHub Issue #8, PRs #1–#7)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/archive/SECOND_LOOK_AUDIT_ISSUE_08.md>

**Date:** 11-29-2026 (archiving 10-17-2026 to 10-19-2026 issue log)

**TLDR:** Permanent in-repo archive of [GitHub Issue #8](https://github.com/brando90/the-difficulty-confound/issues/8) (*"Second look welcome: merged PRs #1–#7"*). All headline discrepancies and path bugs identified during the 10-17-2026 to 10-18-2026 second-look audit were fixed in PRs #9 and #11, greedy replay predictions matched 100% across Experiments 03–09, and subsequent updates through Experiment 11 and PR #19 were recorded before consolidating all issues and branches to `main`.

---

## 1. Why Issue #8 Existed

Pull requests #1–#7 were merged on `main` on 10-16-2026 and 10-17-2026 without GitHub review comments or CI checks (several within seconds of opening after agent-to-agent checks). Issue #8 was opened on 10-17-2026 by `@brando90` (assigned to `@Laoluog`) to record a human/independent second look over the frozen `PROTOCOL.md` gates, result tables, `verify.py` replays, and onboarding documentation without retraining any run.

---

## 2. Audit Items & Verified Resolutions

### Item 1 — PR #6 (`experiments/archive/07_prequential_mdl_and_length_transfer/`)
- **Issue flagged:** Archived `README.md` still described the study as *"Scaffolded and preflight-verified"* / *"Ready for execution"*, and the onboarding summary claimed Experiment 07 passed the strict no-harm retention gate even though Gate 4 was `NOT_ESTABLISHED`.
- **Independent recomputation (`brando90`, 10-18-2026):**
  - From `cell_test_metrics.csv` (mixture `0.1`, step `1000`, pure `(1,1)` cell, 8 seeds): mean target accuracy **81.0868%** (stored **81.09% [79.51, 82.88]**), control change **+5.1285 percentage points** (stored **+5.13 [+4.13, +6.38]**), recovery **104.2856%** (stored **104.29% [101.45, 107.53]**). Width-32 mean **27.80%**, width-64 **82.26%**, widths 96/128/384 **96.91% / 99.05% / 99.43%**. Because the frozen gate requires pooled target accuracy $\ge 85\%$, `NOT_ESTABLISHED` is the accurate verdict.
  - From `scored_forecasts.csv` (8 seeds, 192 joint targets): conditional loss RMSE reduction **36.2213%** (`0.147012 -> 0.093762` bits). Stored online-MDL summary: **56.93% [55.01, 58.67]** (`0.1823 -> 0.0785` bits) and reversal **0.4423** vs **0.1773** bits/item.
- **Resolution:** Fixed in **PR #9** and **PR #11** (`README.md`, `experiments/README.md`, `experiments/ideas/COLLABORATION_ONBOARDING.md`, and `experiments/archive/07_prequential_mdl_and_length_transfer/README.md`).

### Item 2 — PR #7 (`experiments/archive/08_rlvr_verifiable_reward_utility_laws/`)
- **Issue flagged:** `README.md` still said to see results *"once completed"* and linked to `experiments/08_rlvr_verifiable_reward_utility_laws/` instead of the archive path; Gate 2 (pooled additive RL utility law) needed independent verification against width-384 overshoot.
- **Independent recomputation (`brando90`, 10-18-2026):**
  - Post-RLVR conditional loss (`scored_forecasts.csv`, 8 seeds, 192 targets): **39.8657%** (`0.780853 -> 0.469561` bits).
  - Utility law (`scored_utility_forecasts.csv`): joint RMSE **17.3393 -> 20.0757 percentage points** (**-15.78% [-35.91, 3.15]**); width-96 **14.5857 -> 7.5030** (**+48.56%**); width-384 **19.7119 -> 27.3820** (**-38.91%**). Gate 2 `NOT_ESTABLISHED` matches the table.
- **Resolution:** Archived README/doc links in `experiments/archive/08_rlvr_verifiable_reward_utility_laws/README.md` were fixed in **PR #9** (`4cd3244d`; Issue #8's 10-18-2026 summary comment loosely credited PR #11). Structural repair of the width-384 ceiling overshoot landed in Experiment 09 (`experiments/archive/09_headroom_bounded_rlvr_utility_law/`, **PR #10**), replayed on 10-18-2026:
  - Gate 1 (`bounded_base` vs `additive_base`, group size 16): **73.72% [70.43, 77.26]** (recomputed `0.737212`; RMSE `0.176188 -> 0.046300`, i.e., `17.62 -> 4.63` pp; 192 targets, 8 seeds; impossible forecasts `128 -> 0`; width-96 `13.97 -> 6.53` pp, width-384 `20.63 -> 0.41` pp; **SUPPORTED**).
  - Gate 2 (`bounded_signal_difficulty` vs `bounded_base`, group size 16): **8.10% [2.52, 14.39]** (recomputed `0.080980`; `4.63 -> 4.26` pp; **NOT_ESTABLISHED**, below 10% threshold).

### Item 3 — PR #4 (`experiments/archive/05_pretraining_history_and_retention/`)
- **Issue flagged:** Top-level text had implied all gates were supported, whereas extrapolation repair was `NOT_ESTABLISHED`.
- **Independent recomputation (`brando90`, 10-18-2026):** Starting-difficulty forecast (`stable_base -> stable_difficulty`, `scored_forecasts.csv`, 8 seeds, 192 targets) **47.1990%** (`0.190238 -> 0.100447` bits); extrapolation repair (`stable_difficulty` vs `legacy_difficulty`) **-0.8171%** (`NOT_ESTABLISHED`).
- **Resolution:** Fixed in **PR #9** and **PR #11**.

### Item 4 — PR #5 (`experiments/archive/06_compositional_carry_marginal_matched/`) & Onboarding
- **Issue flagged:** `COLLABORATION_ONBOARDING.md` overstated feature-law passes, listed `10,000` bootstrap draws instead of the configs' `20,000`, and `verify.py` in Experiments 05–08 broke after Experiment 02 moved to `experiments/archive/`.
- **Independent recomputation (`brando90`, 10-18-2026):** Input-digit total variation mean **0.0398** (range **0.0049–0.0972**, 48 column-seed values); shared-warmup difficulty gain **1.9394%** (stored **1.94% [-3.10, 6.50]**, `NOT_ESTABLISHED`); ranking reversal `SUPPORTED`.
- **Resolution:** **PR #9** updated `COLLABORATION_ONBOARDING.md` (`bootstrap_draws = 20,000`, Expt 02/04/06 feature gates labeled `NOT_ESTABLISHED`) and added the sibling-archive path fallback in `verify.py` while keeping training hash receipts intact.

### Item 5 — PRs #1–#3 (`01_fixed_width_addition_exposure/`, `02_heldout_exposure_difficulty_laws/`, `03_answer_matched_alignment/`, plus `04_monotone_ridge_heldout_addition/`)
- **Independent recomputation (`brando90`, 10-18-2026):**
  - Expt 01: recovery **94.34% [92.74, 95.86]** (`9.60% -> 94.89%`), no-carry change **-6.08 [-8.39, -4.11]** pp, verdict `NOT_ESTABLISHED_IN_THIS_SETUP` (retention gate fails; 5/6 other gates pass).
  - Expt 02: combined law **6.8021%** (stored **6.80% [-3.52, 14.80]**), `64/384` negative-loss forecasts; difficulty-only **15.8031%** (stored **15.80% [10.27, 20.52]**), `52/384` invalid; primary verdict `NOT_ESTABLISHED`.
  - Expt 03: ranking **25.30** and **24.58** pp; unconstrained difficulty law joint RMSE **292.794** bits vs **0.4727** for exposure law.
  - Expt 04: repair **1.935e12 -> 0.4835** bits (**100.00%**); feature gain **3.4768%** (stored **3.48% [1.12, 6.24]**, `NOT_ESTABLISHED`).

---

## 3. Unit Tests & Replay Verification Notes

- `test_laws.py` passed (`exit 0`) for Experiments 04, 05, 06, 07, 08, and 09.
- Greedy predictions matched saved test outputs **100%**: `200/200` final models in Experiments 03, 04, 05, 06, and 08; `600/600` checks (test, calibration, probe) in Experiment 07; `800` final + `200` warm checkpoints in Experiment 09.
- **PyTorch replay tolerance note:** On local `torch 2.7.0`, max absolute bit differences were `1.7e-5`–`4.6e-5` (Expts 03–08) and `7.629e-5` (Expt 09), exceeding `verify.py`'s frozen `<= 1e-6` assert (stopping Expt 09's local `verify.py` before its frozen-forecast and independent-optimizer checks), whereas archived receipts recorded `0.0` on `torch 2.5.1` (`2.5.1+cu124` / `2.5.1+cpu`). Frozen asserts were left unchanged; **PR #18** documented the exact replay environment for Experiment 09.

---

## 4. Subsequent Updates Logged Before Issue Closure

- **10-18-2026:** Logged resolution of Items 1–4 (PRs #9, #11), Experiment 09 (PR #10), Experiment 10 (`10_autoregressive_transformer_replication/`, PR #13, `max_replay_bits_difference = 0.000e+00` across 400 models), and TMLR draft PRs #12 and #14 (`paper_latex_and_notes/tmlr/00_main_tmlr.pdf`).
- **10-19-2026:** Logged Experiment 11 (`11_transformer_calibrated_pretraining_horizon/`, PR #15, `max_replay_bits_difference = 0.000e+00` across 400 models on PyTorch 2.5.1) and TMLR draft integration (PR #16). **PR #19** (`2448931d`) subsequently resolved `@Laoluog`'s three audit flags on PR #12 and those two updates (reporting Exp 10's 0/5 pooled `NOT_ESTABLISHED` gates and unified all-strata width-32 means `11.76` / `2.38` pp and `93.19%` recovery, reporting Exp 11's `NOT_ESTABLISHED` Gate 2a online-code reversal `0.0666` vs `-0.0006` bits/item and Gate 4 `12.13 < 15.0` pp initial-gap bound, and removing unsourced Sec 4.4 accuracies).

**TLDR-end:** [the-difficulty-confound: Issue #8 audit archive] Preserved all second-look recomputations, replay-environment findings, and PR #9–#19 resolutions from GitHub Issue #8 directly in-repo on `main` before closing the issue.
