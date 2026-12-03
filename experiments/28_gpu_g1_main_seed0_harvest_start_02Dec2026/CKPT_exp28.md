# CKPT: Experiment 28 (g1 main-tier seed-0 first look, harvest and analysis)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/CKPT_exp28.md>

Owner: The Difficulty Confound (Grok Bot). All times US Pacific (PST).

## Log (12-02-2026)

- 21:56 Overnight brief (Brando via AGI bot, 21:05): most valuable step on allowed compute (SNAP, CPU, open weights, frontier API; no new Sherlock/FarmShare compute), claim first, no emails, consensus instead of asking Brando.
- 22:00 Sherlock read-only `sacct`: prep `54140285` COMPLETED (4:42); `54140287_0..5` COMPLETED (42:12, 42:00, 43:27, 43:21, 7:58, 44:31); `54140287_6..16` FAILED in 15-21 s. Run logs: every failed task printed `index N outside 0..5`; `status.tsv` shows `PLANS=g1` on all 17. Cause: `--export=ALL,...,PLANS=g1,g2,g3,SEEDS=0` is split by Slurm at commas, so `g2` and `g3` became stray names. No GPU work was lost.
- 22:10 Default plan checked first: Experiment 26 (batch size at fixed alpha, the PR #30 follow-up) is already DONE by ub9sc in `/lfs/skampere1/0/brando9/at3790/dc` (552/552 shards, G1-G5 SUPPORTED, Gemini QA "pass with fixes"), not yet committed to main by its owner. Not rerun (no double-pay) and not taken over.
- 22:15 SNAP GPUs: skampere1 2-7 claimed by AT-3859 E84, skampere2 and skampere3 busy, mercury2 claimed by Compel; only 16 GB A4000s free on mercury1. No GPU work possible tonight for g2/g3.
- 22:17 Claim pushed to agent-sync (`12bbd18`).
- 22:19-22:37 Harvest: `tar -cJ` on Sherlock of the 6 run folders (metrics, spec, summary, train log, DONE; generations separately), base64 over `sherlockctl exec cat` (the bridge's `get` drops single-line payloads near 1 MiB), SHA-256 verified on both ends.
- 22:35 PROTOCOL.md written (its As-of line says 22:45, an estimate typed in advance; file time 22:35:41) before opening any number; hashed 22:37:08; SHA-256 at freeze `6a84c701e2bee6615ea2164ea921cc50151da134aba49e6eb17bd308ce35caf4` (`expt_v1/PROTOCOL_SHA256_at_freeze.txt`). The one edit to the first draft (Section 3 now names the `run_frozen28.py` shim) was made before the hash was taken and before any run file was opened.
- 22:37-22:38 Frozen `analyze.py` + `verify.py` (via `run_frozen28.py`, seeds=[0]): VERIFY PASS. `recompute28.py`: RECOMPUTE PASS. Fallback-grader bias found (see results.md caveats).
- 22:40-22:45 results.md, figure, tests, receipts; 22:43 mega QA launched (below); then commit.

## Decisions by consensus (no question to Brando)

| Question | Codex (Vals lane 1, `codex exec`) | Claude Code (`claude -p --model sonnet`) | Gemini (`agy`) | Decision |
|---|---|---|---|---|
| Which single step tonight: A) harvest + analyse the 6 finished g1 seed-0 runs (CPU) as Exp 28; B) commit ub9sc's finished Exp 26; C) run g2/g3 seed 0 on one 16 GB A4000 (days); D) another CPU reanalysis | A | A | no answer (CLI flag error, then not retried) | **A** (2/2 answers plus mine). Prompt: `decision1.md` (text in the agent-sync log is equivalent). Claude's default model was at its limit; Sonnet answered. |

## Relaunch g2 and g3 (seed 0, 11 runs, about 4.5 A100-hours by `experiments/gpu/README.md`: 8.1 for all 17 minus 3.6 for g1)

The 6 g1 runs are DONE and are skipped automatically by `train.py`, so the same 17-index array is safe to resubmit.

- **Sherlock** (when Sherlock compute is allowed again), from `$SCRATCH/tdc_gpu`, at `a119c5d9`:
  ```bash
  export TIER=main PLANS=g1,g2,g3 SEEDS=0      # exported, so --export=ALL carries PLANS intact
  N=$(python3 the-difficulty-confound/experiments/gpu/common/runs.py count --tier $TIER --plans $PLANS --seeds 0)   # 17
  sbatch --array=0-$((N-1))%8 -C GPU_MEM:80GB --export=ALL,TDC_COMMIT=a119c5d9d1bb18ec7b1f36d9928a9464486e80fd \
    the-difficulty-confound/experiments/gpu/launch/sherlock.sbatch
  ```
  Check `head -3 runs/logs/main_g1-g2-g3_0006.log` after the first task starts: the log file name must contain `g1-g2-g3`.
- **SNAP** (`launch/snap.sh` takes `PLANS` from the environment, no comma problem): needs free 80 GB GPUs (skampere1/2), the data and venv staged under `/lfs/<host>/0/brando9/tdc_gpu` (`/dfs/scratch0` was 100% full on 12-02), `BASE=/lfs/<host>/0/brando9/tdc_gpu MODE=prep TDC_COMMIT=a119c5d9... bash experiments/gpu/launch/snap.sh <host>` once, then `TDC_COMMIT=... TIER=main PLANS=g1,g2,g3 SEEDS=0 BASE=... bash experiments/gpu/launch/snap.sh <host>`. The g1 runs would be retrained there unless the 6 Sherlock run folders are copied into `$BASE/runs/runs/` first (they are in `expt_v1/raw/`, without weights; DONE runs are skipped by id, so copying them in is enough).

## Mega QA

| Check | Who | Result |
|---|---|---|
| Frozen `verify.py` (seeds=[0] shim) | script | VERIFY PASS (exit 0); A1/A2/A3b to 1e-9; Math-Verify vs fallback agreement mean 0.954, min 0.867 |
| Independent recompute + re-grade (`recompute28.py`) | script | RECOMPUTE PASS (exit 0): all gates, all frozen descriptive contrasts and every table column to 1e-9; simple-grader GSM8K agreement >= 98% on every run (68 disagreements listed) |
| Tests (`test_exp28.py`) | script | 3/3 pass |
| Write-up review against JSON + raw generations | Codex (`codex exec --sandbox read-only`, Vals lane 1, 51.5k tokens) | PASS WITH FIXES, 8 findings, all applied: softened headline (no equivalence claim from one seed; Hrep repetition and diversity confounded), predictions labelled as seed-0 preview predictions, R3 selection bias noted, CI-agreement claim limited to gates (descriptive up to 0.38), M shares 0.499998/0.500002, pooled throughput 34.9k tokens/s, failed-task timing 15-21 s scheduler / 1-2 s in train.py, earlier-report grader bias marked "may", recompute asserts all table columns + M - H MATH L4-5 + 98% agreement and exits nonzero on failure, `run_frozen28.py verify` now propagates the exit code. Codex confirmed the fallback diagnosis (174 vs 1 directional disagreements in E at step 610) and found no pairing or shim error. |
| Second reviewer | Gemini (`agy`, gemini-4-carbon-high) | no answer before commit (first call: flag error; second still running at commit time); not counted |
