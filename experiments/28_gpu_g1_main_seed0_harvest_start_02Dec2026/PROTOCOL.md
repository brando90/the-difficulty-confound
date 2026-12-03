# Protocol: Experiment 28, g1 Main-Tier Seed-0 First Look (Qwen2.5-0.5B, 40M Tokens), Harvested Read-Only From Sherlock (`28_gpu_g1_main_seed0_harvest_start_02Dec2026`)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/PROTOCOL.md>

**As of:** 12-02-2026, written 22:45 PST, before any g1 main-tier number was opened (the run files were packed on Sherlock but no metric was printed or read).
**Status designation:** **PREVIEW (no gates).** The GPU README (`experiments/gpu/README.md`, tier table) defines the seed-0 first look as "a preview with no gates; every run is reused by main". The frozen g1 gates (`experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/PLAN.md` Section 3) need 3 seeds; with one seed the "all seeds" rule degenerates. Nothing here is a gate verdict.

## 1. What ran (before this protocol)

- Sherlock array `54140287_[0-16%8]` (prep `54140285`), submitted 11-29-2026 21:20 PST from clean detached `main` `a119c5d9d1bb18ec7b1f36d9928a9464486e80fd`, `TIER=main SEEDS=0`, `lr = 5e-6` (pilot-selected), Qwen2.5-0.5B full fine-tuning, 610 steps x 32 x 2,048 = 40.0M tokens, H100 80 GB, venv python 3.12.1 + torch 2.6.0+cu124.
- Intended `PLANS=g1,g2,g3` (17 runs). **Launcher bug:** `sbatch --export=ALL,...,PLANS=g1,g2,g3` splits its value at commas, so tasks saw `PLANS=g1` (6 runs). Tasks 0-5 COMPLETED (E, H, M, N, Hrep, base); tasks 6-16 exited in about 1 s with `index N outside 0..5` (0 GPU work). g2 and g3 never started. Status rows: `$SCRATCH/tdc_gpu/runs/logs/status.tsv`.

## 2. Inputs (read-only)

The six run folders under `$SCRATCH/tdc_gpu/runs/runs/` whose ids contain `T610x32x2048__lr5e-06__s0`, plus `qwen2.5-0.5b__base` (re-evaluated by this array; the October pilot base was moved aside to `runs_pilot_base_kept/`). Packed on Sherlock with `tar -cJ` (metrics, spec, summary, train log, DONE; generations in a second archive), transferred as base64 text over `sherlockctl exec` (no Sherlock compute, no jobs), SHA-256 of both archives checked end to end.

## 3. Readouts fixed before looking (all at the final checkpoint, step 610, 40.0M tokens, seed 0)

The frozen `analyze.py` and `verify.py` (unchanged, from `a119c5d9`) are run through a 20-line shim (`expt_v1/run_frozen28.py`) that only restricts `runs.expand` to `seeds=[0]` (the registry already supports this for a seed-0 first look); without it both scripts would treat seeds 1-2 as missing runs. An independent re-implementation in `expt_v1/recompute28.py` (no shared helpers) recomputes every headline number from `metrics.jsonl` and re-grades GSM8K from the raw generations with its own last-number grader.

| Reading | Quantity | "Visible" if |
|---|---|---|
| R1 (A1 preview) | GSM8K E - H, points | 95% paired item bootstrap (10,000 draws) excludes 0 |
| R2 (A2 preview) | MATH-500 levels 4-5 H - E (262 items) | interval excludes 0 |
| R3 (A3a preview) | GSM8K of H at its best earlier generation checkpoint (step 40 or 160) minus step 610 | interval excludes 0 (biased upward by the pick, as PLAN.md says) |
| R4 (A3b preview) | GSM8K H - Hrep | interval excludes 0 |
| R5 (content vs format) | GSM8K and MATH-500 L4-5: E - N, H - N, and each arm - base | descriptive |
| R6 (pilot -> main) | E - H on GSM8K at 10M (pilot, 5e-6) vs 40M (this) | descriptive |

When an interval includes 0 the result is "too small to say at one seed", never a null. The A1 threshold (+3 points) and A3a/A3b thresholds are quoted beside each reading for orientation only.

## 4. Predictions (written before looking)

- P1: E - H on GSM8K stays below the +3-point A1 threshold at seed 0 (the 10M-token pilot and 3-seed re-grade put it at -2.58 and -0.94 at 5e-6). Interval includes 0.
- P2: H - E on MATH-500 levels 4-5 point estimate > 0, interval includes 0.
- P3: H - N on GSM8K > 0 with the interval excluding 0 (hard maths content buys GSM8K beyond answer format and fine-tuning).
- P4: R3 (H forgetting from its best earlier checkpoint) < 2 points.
- P5: H - Hrep on GSM8K > 0 (repeating a 2.5M-token hard slice about 16 times costs GSM8K), interval may include 0.

## 5. QA before commit

1. `verify.py --plan g1 --tier main` on the harvested runs must print `VERIFY PASS` for the seed-0 runs it can check (DONE SHA-256 vs `metrics.jsonl`, completeness, plain-Python recompute).
2. `recompute28.py` must match `analyze.py`'s `results.json` to 1e-9 on every point estimate, and its independent GSM8K re-grade must agree with the stored per-item grades on >= 98% of items per run (disagreements listed).
3. Leakage/bug checks: run ids and `spec.json` match the frozen registry (`runs.py list --tier main --plans g1 --seeds 0`); every arm has 610 steps and 40.0M tokens; realised mixture shares match the spec; base evaluated once under the same engine as the trained arms.
4. SHA-256 receipts for every committed artifact in `ARTIFACT_SHA256.json`.

## 6. Compute and harness

CPU only on the Grok box (no LLM in the analysis; Python 3.12, NumPy, Matplotlib). Sherlock touched read-only (`sacct`, `tar`, `cat` through `sherlockctl`); no new Sherlock or FarmShare jobs. Every figure calls `ax.grid(True)`.

**TLDR-end:** [the-difficulty-confound: Exp 28 protocol] Preview (no gates) readout of the 6 g1 main-tier seed-0 Qwen2.5-0.5B runs that finished on Sherlock on 11-30-2026, with readings, predictions and QA fixed before any number was opened; g2/g3 never ran because sbatch split `PLANS=g1,g2,g3` at its commas.
