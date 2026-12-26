# CKPT: Experiment 30 (Real-LLM Main Tier: `g1` seeds 1–2, `g2`, and `g3` on Sherlock)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/CKPT_exp30.md>

**As of:** 12-26-2026 00:00 CST (06:00 UTC).

## Live Progress Update (12-26-2026)
- **Completed:** `9/49` runs `DONE` (`6` prior `g1` seed-0 runs + `3` newly completed Sherlock runs: `57067274_10` and `57067278_{0,1}`), `0` failures.
- **Running:** `57067274_11` (`tdc_g1g2`, `qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5__T610x32x2048__lr5e-06__s2`) running on `sh04-01n01` (`34:02` elapsed).
- **Queued (`PD`):** `57067274_[13..]` and `57067278_[2..]`.

## Launch Receipt (12-25-2026)
- **Frozen commit:** `a119c5d9d1bb18ec7b1f36d9928a9464486e80fd` (clean detached checkout at `$SCRATCH/tdc_gpu/the-difficulty-confound`).
- **Data manifest:** `$SCRATCH/tdc_gpu/data/v1/manifest.json`, SHA-256 `168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997` (all 5 pools verified: `L1_gradeschool.jsonl`, `L2_competition.jsonl`, `L3_olympiad.jsonl`, `poetry.jsonl`, `web.jsonl`).
- **Environment:** `$SCRATCH/tdc_gpu/venv_py312_torch260` (Python 3.12.1, PyTorch `2.6.0+cu124`, `transformers 4.57.6`), matching seed 0 (`54140287`).
- **Pre-launch status:** `6/49` runs `DONE` (`g1` seed-0: `base`, `E`, `H`, `M`, `N`, `Hrep`), `0` stale claims.
- **Disjoint Slurm arrays submitted via `sherlockctl` (with `PLANS=g1,g2,g3` exported outside `--export=ALL` to avoid Slurm comma splitting; `--mail-type=BEGIN,END,FAIL --mail-user=brando.science@gmail.com`):**
  - **Array 1 (`tdc_g1g2`):** Slurm ID **`57067274`**, indices `10,11,13,14,37,38,40,41,43,44,45,47,48%8` (13 runs: `g1` seeds 1–2 + `g2` `P` seeds 0–2; ~9.4 H100-hours).
  - **Array 2 (`tdc_g3`):** Slurm ID **`57067278`**, indices `0-8,15-35%8` (30 runs: `g3` non-shared cells; ~11.5 H100-hours).
- **Rule 70 `[RUN START]` email:** Sent `12-25-2026` to `brando.science@gmail.com` (CC all 4 Brando accounts).
- **Queue check (15:01 CST):** Both arrays queued (`PD`) behind active `gpu` partition jobs; `6/49` DONE, `0` failures.

## Harvest, Analysis, and Verification Commands (Run Once `49/49` DONE)
```bash
sherlockctl exec '
PY=$SCRATCH/tdc_gpu/venv_py312_torch260/bin/python
G=$SCRATCH/tdc_gpu/the-difficulty-confound/experiments/gpu
OUT=$SCRATCH/tdc_gpu/runs
DATA=$SCRATCH/tdc_gpu/data
$PY $G/common/runs.py status --tier main --plans g1,g2,g3 --out-root $OUT
$PY $G/g1_hard_to_easy_putnam_style_vs_gsm8k/analyze.py --out-root $OUT --tier main
$PY $G/common/verify.py --plan g1 --tier main --out-root $OUT --report-dir $G/g1_hard_to_easy_putnam_style_vs_gsm8k/results_main
$PY $G/g2_cross_domain_math_vs_poetry/analyze.py --out-root $OUT --tier main
$PY $G/common/verify.py --plan g2 --tier main --out-root $OUT --report-dir $G/g2_cross_domain_math_vs_poetry/results_main
$PY $G/g3_llm_complexity_vs_alignment_elasticity/analyze.py --out-root $OUT --data-root $DATA --tier main
$PY $G/common/verify.py --plan g3 --tier main --out-root $OUT --data-root $DATA --report-dir $G/g3_llm_complexity_vs_alignment_elasticity/results_main
'
```
Assert `VERIFY PASS` for all three plans (`g1`, `g2`, `g3`), harvest `results_main/` into `experiments/gpu/g*_*/results_main/` and this folder, record `ARTIFACT_SHA256.json`, and send Rule 70 `[RUN DONE]` email.
