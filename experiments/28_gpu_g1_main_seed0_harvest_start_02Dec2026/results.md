# Experiment 28 results: g1 main-tier seed-0 first look (Qwen2.5-0.5B, 40M tokens): no visible easy-vs-hard difference on GSM8K; a repeated small hard slice scores 10.6 points lower

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/results.md>

**As of:** 12-02-2026 22:45 PST. **Status:** PREVIEW, no gates (one seed; the frozen g1 gates need three). Harness: PyTorch/Hugging Face `experiments/gpu/common/train.py` at `a119c5d9`, model Qwen2.5-0.5B (full fine-tuning), lr 5e-6, 610 steps x 32 x 2,048 = 40.0M tokens, one H100 80 GB per run on Sherlock (array `54140287`, tasks 0-5, finished 11-30-2026 01:04-02:27 PST). Grading: Math-Verify (primary, frozen), checked by an independent simple grader written here. Analysis: CPU only, no LLM.

**Bottom line.** At seed 0 and 40M tokens, the hard-only arm (olympiad-style, "Putnam-style" maths) scored 1.29 GSM8K points above the easy-only arm, with an interval spanning zero: E - H = **-1.29 points [-4.25, +1.59]** (frozen bootstrap; A1 would need >= +3, and the interval is too wide to show equivalence under the frozen +1-point bar). Hard-only data is slightly ahead on MATH-500 levels 4-5, but too little to say: H - E = **+2.29 [-2.29, +6.87]**. Both maths arms gain about 15 GSM8K points over the base model (28.7%), while the web-text control *loses* 4.8. The one large observed effect: the arm trained on a 2.5M-token hard slice repeated 15 times (Hrep) scores **10.61 points [7.66, 13.50]** lower on GSM8K than fresh hard data (repetition and lower data diversity are confounded here), and Hrep is the only maths arm whose GSM8K falls sharply during training (45.3% at 10.5M tokens to 33.8% at 40M). All five seed-0 preview predictions (PROTOCOL.md Section 4; not the original g1 plan's prediction of E - H >= +3) held. The sign agrees with the 10M-token pilot and 3-seed re-grade (E - H = -2.58 and -0.94 at 5e-6). One seed cannot say how skills are organised; the 3-seed main tier is needed.

## Readings (step 610, 40.0M tokens, seed 0; 95% paired item bootstrap, 10,000 draws)

| Reading (PROTOCOL.md Section 3) | Estimate (points) | Frozen interval | Independent interval (this exp) | Visible? | Frozen threshold, for orientation | Prediction |
|---|---:|---|---|---|---|---|
| R1 (A1): GSM8K E - H | **-1.29** | [-4.25, +1.59] | [-4.17, +1.59] | no | >= +3 | P1 (< +3, includes 0): held |
| R2 (A2): MATH-500 L4-5 H - E (262 items) | **+2.29** | [-2.29, +6.87] | [-2.29, +6.87] | no | lower bound > 0 | P2 (> 0, includes 0): held |
| R3 (A3a): GSM8K H at best earlier checkpoint (step 40, 2.6M) minus step 610 (biased upward: the checkpoint is picked on the same test items) | **-0.76** | [-3.41, +1.82] | [-3.41, +1.90] | no | >= +2 | P4 (< 2): held |
| R4 (A3b): GSM8K H - Hrep | **+10.61** | [+7.66, +13.50] | [+7.73, +13.50] | **yes** | >= +3 | P5 (> 0): held |
| R5: GSM8K H - N | **+20.47** | [+17.51, +23.50] | | **yes** | descriptive | P3 (> 0, visible): held |

The frozen code prints "SUPPORTED" for A3b and "UNRESOLVED" for A1, A2 and A3a; with one seed the all-seeds rule is vacuous, so none of these is a gate verdict.

## Accuracy by arm (seed 0, Math-Verify)

| Arm | Training data | GSM8K % (2.6M / 10.5M / 40M tokens) | MATH-500 L4-5 % at 40M | MATH-500 all % at 40M | bits/byte L1 / L3 held-out at 40M |
|---|---|---|---:|---:|---|
| base | none | 28.7 | 8.4 | 20.0 | |
| E | grade-school (GSM8K train + Orca-Math) | 40.9 / 44.0 / **43.1** | 9.5 | 24.0 | 0.129 / 0.390 |
| H | olympiad + AoPS + AMC/AIME | 43.7 / 43.6 / **44.4** | 11.8 | 25.4 | 0.222 / 0.342 |
| M | 50/50 E + H | 42.3 / 44.7 / **44.7** | 11.8 | 24.6 | 0.132 / 0.346 |
| N | FineWeb-Edu web text | 28.4 / 25.9 / **24.0** | 6.1 | 14.8 | 0.225 / 0.383 |
| Hrep | 2,850 hard documents (2.5M tokens), 15 full passes | 44.9 / 45.3 / **33.8** | 8.0 | 16.8 | 0.394 / 0.539 |

Descriptive contrasts at 40M (points, independent item interval from `expt_v1/results/recompute28.json` `descriptive`, which lists every R5 contrast): E - N +19.18 [16.15, 22.14]; M - E +1.52 [-0.99, 4.02]; M - H +0.23 [-2.65, 3.18]; H - N on MATH L4-5 +5.73 [1.53, 10.31]; N - base -4.78 [-7.51, -2.12]; Hrep - base +5.08 [2.05, 7.96]. E - H on GSM8K by checkpoint: -2.73 (2.6M), +0.38 (10.5M), -1.29 (40M). HellaSwag stays at 0.48-0.49 for every arm (base 0.487).

![Exp 28 figure](exp28_g1_seed0_first_look.png)

## QA (all passed)

- Frozen `verify.py` (via the seeds=[0] shim): DONE SHA-256 = `metrics.jsonl` for all 6 runs, every checkpoint complete, A1/A2/A3b recomputed in plain Python to 1e-9: **VERIFY PASS**. Log: `expt_v1/results_frozen/verify_stdout.txt`.
- Independent `recompute28.py` (no shared code): every gate, descriptive contrast and table cell matches `analyze.py` to 1e-9; its own bootstrap intervals agree with the frozen ones within 0.08 points on the four gate contrasts (up to 0.38 on descriptive ones, e.g. M - H MATH L4-5 upper bound 4.20 vs 3.82); spec checks pass (610 steps, 39,976,960 tokens, lr 5e-6, seed 0, one data manifest `168634…d997`, realised shares within 0.01 of the mixture, M = 0.499998 / 0.500002); per-item grades in `generations/` equal those in `metrics.jsonl`; simple-grader GSM8K agreement >= 98% asserted for every run (68 disagreements listed in `expt_v1/results/gsm8k_grader_disagreements.jsonl`): **RECOMPUTE PASS** (exit 0). `test_exp28.py`: 3/3 pass.
- Independent re-grade from the raw generations: the simple last-boxed grader agrees with Math-Verify on 99.8-100% of GSM8K items for every math-trained arm (98.5-99.4% for N and base) and gives the same story (E - H -0.91 [-3.79, +1.97], H - Hrep +10.54 [7.66, 13.42]).
- Archive receipts: `metrics.tar.xz` SHA-256 `46946e9f…692d`, `gens.tar.xz` `2b6cd7c5…eaef`, identical on Sherlock and after the base64 transfer; all committed files in `ARTIFACT_SHA256.json`.

## Caveats and deviations

- **One seed, no gates.** The seed-0 first look is a preview by design (`experiments/gpu/README.md`). The 3-seed main tier (10 more g1 runs) is what can settle A1-A3b.
- **The frozen fallback grader is biased against easy-trained arms; do not read its numbers.** It misses boxed answers with currency, percent or unit text (`\boxed{\$18}`, `\boxed{60\%}`, `\boxed{35 \text{ hours}}`), which grade-school training teaches. Under it E - H looks like -10.54 [-13.57, -7.51] and E's GSM8K drops from 43.1% to 30.0% (agreement with Math-Verify only 0.867 for E, against 0.998 for this experiment's grader). Math-Verify, the frozen primary grader, is unaffected. The `grader_agreement` column in earlier g1 reports may carry the same bias (not re-checked here). In E at step 610, 174 items are correct under Math-Verify and wrong under the fallback, and 1 the other way.
- **g2 and g3 never ran.** The submit line `sbatch --export=ALL,...,TIER=main,PLANS=g1,g2,g3,SEEDS=0` let Slurm split `PLANS` at its commas, so every task saw `PLANS=g1`; tasks 6-16 exited with `index N outside 0..5` (15-21 s scheduler elapsed; 1-2 s inside `train.py` per `status.tsv`). The same pattern is in `experiments/gpu/README.md` step 5; this commit changes that dispatch block to `export PLANS` and leave it out of `--export`. Relaunch steps are in `CKPT_exp28.md`.
- **Base model re-evaluated by this array** (the October pilot base was moved aside, not deleted), so every arm and the base share engine, torch 2.6.0+cu124 and H100. The base row is new: GSM8K 28.7%, MATH-500 20.0%.
- **Hardware and cost:** 6 runs, 3.72 H100-hours (sacct: 42:12, 42:00, 43:27, 43:21, 44:31, base 7:58), training 34.3k-35.3k tokens/s, 34.9k pooled (1,133-1,165 s of training in 2,476-2,647 s of wall time per run; the rest is evaluation and loading). No compute was used tonight beyond CPU analysis; Sherlock was read only (`sacct`, `tar`, `cat` through `sherlockctl`).
- **Hrep** realised 15 complete passes over its 2,850-document slice (PLAN.md said "about 16").
- Synthetic-to-real scope: one model (0.5B), one learning rate (5e-6, pilot-selected; the pilot showed the E - H sign depends on the rate), GSM8K and MATH-500 only.

**TLDR-end:** [the-difficulty-confound: Exp 28 results] Seed-0 preview of g1 at 40M tokens on Qwen2.5-0.5B: E - H on GSM8K -1.29 [-4.25, +1.59] (no visible difference), H - E on MATH-500 L4-5 +2.29 [-2.29, +6.87], and a 15x-repeated 2.5M-token hard slice scores 10.61 [7.66, 13.50] GSM8K points below fresh hard data; VERIFY PASS and an independent recompute pass; the frozen fallback grader is biased against easy-trained arms; g2/g3 never ran because sbatch split `PLANS` at its commas.
