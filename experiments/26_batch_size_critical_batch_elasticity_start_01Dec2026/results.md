# Results: Experiment 26, Batch-Size and Extended-LR Test of Step-Limited Dilution Elasticity

**Bottom line (12-01-2026):** all five pre-registered gates came out SUPPORTED on 552 of 552 replay-verified gated runs (G1 to G5). G1 to G4 match the frozen gate-verdict predictions (though G3's 0.299 [0.0486, 0.439] fell below its predicted range; see Caveats). **G5 was predicted NOT_ESTABLISHED and came out SUPPORTED, a prediction miss.** In words: the all-target data bill grows with batch size (G1, slope 0.619 [0.576, 0.673] on ln B), the target-share elasticity is larger at B=16 than at B=128 for both the disjoint-HMM and the masked conditions (G2 0.31 [0.189, 0.445]; G4 0.233 [0.0844, 0.29]), the zero-shot step law cuts log-bill RMSE by 29.9% [4.9%, 43.9%] on held-out batch sizes (G3), and validation-tuned LR over 0.25x to 32x at B=128 raises the hmm elasticity by 0.15 [0.0841, 0.231] over a fixed 4x (G5). Scope: synthetic HMM and masked target tasks, two small transformers (S 3.16M, M 25.22M), 3 gated seeds, 2 targets per level; nothing here is about real LLMs. The G3 lower bound is close to zero (0.0486).

**Models, harness and who produced what:** training and evaluation used no LLM: a custom PyTorch launcher on skampere1 A100-80GB GPUs 1 to 4, statistical analysis in python on skampere1 (no LLM). The experiment was designed and launched by the agy CLI (Gemini 4 Carbon, `--effort high`, orchestrator, Brando's Google plan); the mid-Stage-3 QA (post-launch, pre-Stage-4 analysis) was agy CLI Gemini 4 Carbon `--effort medium`; the results below were independently re-checked by ub9sc (details in Caveats).

---

**As of:** 12-01-2026.
**Data & splits:** Held-out `test` split (`n = 1,024` 128-token documents/target, `eval_seed = 20261020`, zero overlap with `train` and `validation`); learning-rate choices use independent `validation` split (`n = 256` documents/target, `val_seed = 20261201`); zero-shot law backtest fits at `B = 128` (`n = 72` runs) and evaluates on held-out batch sizes `B in {16, 64}` (`n = 144` runs). Disclosed pilot (`48` runs on dedicated `seed = 26919`, `hmm_n032_p1`) is excluded from all gated fits.
**Metric:** Data bill $T^\star$ (tokens to reach held-out `test` learning error $\varepsilon_{\text{learn}} \le 0.10$ bits/token, range $[2^{18}, 2^{26}]$, lower is better; reference $0$ bits/token = exact forward-algorithm Bayes limit).
**Uncertainty:** 95% percentile intervals from two-stage cluster bootstrap (`3` gated seeds `26101, 26202, 26303` x `2` targets/level across $n \in \{8, 32\}$, `20,000` draws, `0` degenerate; `p-val=n/a`).
**Models, harness & hardware:** Causal decoder-only transformers (HMM = hidden Markov model; LR = learning rate; RMSE = root-mean-squared error) `S` (`3,159,552` non-embedding params) and `M` (`25,220,096` non-embedding params), custom PyTorch launcher on `skampere1` GPUs 1, 2, 3, 4 (`NVIDIA A100-SXM4-80GB`; `552` gated runs: `81.17` job-slot training hours plus `1.9072` pilot job-slot training hours (4 jobs time-share each GPU, so these are not physical card-hours); physical GPU-card time from 13:26:02 to 19:47:57 was about `25.46` GPU-card-hours (4 cards x 22,915 s, covering smoke, pilot, 552 gated runs and GPU replay verification, `98.80` total job-slot hours); the protocol's 24.0 card-hour cap was raised to 40.0 during the run, see Caveats; `552/552` replay-verified; statistical analysis: `no LLM, python on skampere1`).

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


## Caveats and Deviations (read before citing)

- **Prediction misses.** G3's estimate 0.299 [0.0486, 0.439] fell below its frozen range [+0.45, +0.82]; G4's point 0.233 was below its frozen range [+0.25, +0.55]; Subgrid A right-censoring was 23/360 = 6.4% against the predicted < 5%. Verdicts for G1 to G4 still matched. **G5:** PREDICTIONS.md froze G5 as NOT_ESTABLISHED (point +0.03 [-0.03, +0.09]); the data gave SUPPORTED (estimate 0.15, CI [0.084, 0.231], all 3 seeds positive: 0.127, 0.192, 0.096). The fixed-4x baseline is itself a weak comparator at B=128 (the disclosed pilot chose 16x for S and 4x for M), and 1 of 8 validation-tuned settings sits on a grid edge (0.25x or 32x).
- **G3 is the weakest supported gate:** point estimate 0.299, lower bound 0.0486, per seed 0.198, 0.374, 0.405; 3 seeds only.
- **Unbounded ratio / zero-spanning complexity-elasticity interval:** the masked B=128 `E` interval is [2.08, 1e300] and its e_K interval spans 0; only the elasticities are interpreted, not `E` or e_K at that cell.
- **Compute-cap deviation:** PROTOCOL.md section 7 set a 24.0 GPU-hour cap and estimated 17.5 job-hours. Actual: 81.17 job-slot training hours for the gated runs plus 1.9072 pilot job-slot training hours (4 jobs share each card, so not card-hours); physical card time from start (13:26:02) to the last verified shard (19:47:57) was about 25.46 GPU-hours (4 cards x 22,915 s; 98.80 total job-slot hours including smoke, pilot and GPU replay verification). The launch knobs were also overridden from the protocol's JOBS_PER_GPU 2, MAX_JOBS 8, MIN_FREE_MB 24000 to 4, 16, 16000. At 18:55 ub9sc raised the runtime knob `state/BUDGET_CAP_SECONDS` from 86,400 to 144,000 card-seconds (40 GPU-hours) so the grid could finish; the projection at 18:53 was about 420 of 552 shards at the old cap (the 86,400 card-second mark would have been crossed at 19:26:02 with 472 of 552 launched). PROTOCOL.md and PREDICTIONS.md were not edited (their SHA-256 pins still match). The sentence in RESULTS_batch_elasticity.md that says the autopilot caps physical card-hours at 24.0 is superseded by this section; that generated file is left unchanged because ARTIFACT_SHA256.json pins it.
- **Autopilot stall:** after the last shard verified (19:47:57) the autopilot kept waiting on stale process ids (wait_slot reaped finished PIDs inside a command-substitution subshell, leaving historical PIDs in the parent's PID_GPU where a recycled PID kept wait_all alive; no GPU compute ran 19:48 to 21:49), so Stage 4 did not start until ub9sc killed it and re-ran the same script at 21:49 (it skipped all 552 verified shards). The `card_s` figures printed after 19:47 therefore include about two idle hours. Shard outputs were not touched.
- **Analysis code changed after launch, before any gated result was read:** four fixes found by the mid-Stage-3 agy QA (post-launch, pre-Stage-4 analysis): (1) Subgrid B fixed-LR full-rank Tobit guard, (2) [0, 30] bounds on ln T0 and ln T1 in fit_two_term_stratum and its Nelder-Mead second fitter, (3) G5 NOT_SUPPORTED point-estimate < 0.05 guard, (4) report26.py job-slot vs physical card-hour note; listed in CKPT_exp26.md.
- **Independent check (ub9sc):** G1 recomputed from `tstar.csv` by ordinary least squares on the pilot-selected-LR alpha=1 rows (no censored runs among them): per seed 0.578, 0.641, 0.638, mean 0.619, equal to the Tobit result; `verify26.py` on the merged results: PASS; second fitter: AGREE (max relative difference 2.23e-05).
- **Diagnostic scope:** the pilot (48 runs, seed 26919) is excluded from all gated fits; the validation split chooses LRs; the test split reports.
- **Fixed-LR panel (d) of the figure:** at B=128 the hmm runs at 0.25x are 12 of 24 right-censored, at 16x 11 of 36, and at 32x all 24 (no elasticity is estimable, so no point is plotted); 4x and 8x have none censored (from `tstar.csv`). The fixed-LR elasticities are 0.143 (4x), 0.23 (8x), about 0.43 (0.25x) and about 0.48 (16x, read from the plot), so some fixed LRs give a larger elasticity than the validation-tuned 0.292, and the G5 gain is a gain over the 4x baseline only, not evidence that LR tuning raises elasticity in general. The x-axis label of panel (d) says "13-GPU base rate" (a stale label; the multipliers are relative to the S 0.001 and M 0.0006 base rates, as the pilot LRs in `pilot_selection.json` show).

**TLDR-end:** [the-difficulty-confound: Exp 26 results] Verdicts across 552 verified runs on skampere1 GPUs 1–4: G1 SUPPORTED, G2 SUPPORTED, G3 SUPPORTED, G4 SUPPORTED, G5 SUPPORTED.
