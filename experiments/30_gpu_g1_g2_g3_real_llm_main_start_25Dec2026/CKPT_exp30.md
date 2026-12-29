# CKPT: Experiment 30 (Real-LLM Main Tier: `g1` seeds 1–2, `g2`, and `g3` on Sherlock)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/CKPT_exp30.md>

**As of:** 12-28-2026 18:55 CST (12-29-2026 00:55 UTC).

## Live Progress & Wave-5 Interim Harvest (12-28-2026)
- **Completed & harvested bit-exactly:** **`18/49` unique registry runs `DONE`** (`g1`: `12/16`, `g2`: `6/13`, `g3`: `11/37`), **`0` failures**, **`0` stale claims**, all on identical Stanford Sherlock `NVIDIA H100 80GB HBM3` (`peak_gpu_gb = 39.72` GB, PyTorch `2.6.0+cu124`).
  - Newly completed since 12-27-2026 (`13/49 -> 18/49`): `57067274_37` (`Hrep s1`), `57067274_38` (`Hrep s2`), `57067278_3` (`L1_a0.1 s0`), `57067278_4` (`L1_a0.1 s1`), `57067278_5` (`L1_a0.1 s2`) — completing all `3/3` seeds of `E`, `M`, `Hrep`, `L1_a0.03`, and `L1_a0.1`!
  - Archived in [`raw/metrics_18of49.tar.xz`](raw/metrics_18of49.tar.xz) (`SHA-256: 9b82df24f4d1befa8a53a754556554e230c57b100b7c740dc7dcec27ab7a693d`) + [`raw/data_manifest.json`](raw/data_manifest.json) (`SHA-256: 168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997`), independently verified to `1e-9` by [`verify30.py`](verify30.py) (`VERIFY30 PASS`, `pytest test_exp30.py` `4/4 PASS`); full live table in [`results.md`](results.md).
- **Queued (`PD Priority` on Sherlock):** **`31/49` runs remaining** (~`14.3` H100-hours total):
  - `57067274_[40,41,43,44,45,47,48]` (`tdc_g1g2`, `7` runs: `H s1,s2`, `P s0,s1,s2`, `N s1,s2`; ~`4.9` H100-hours, `Priority=277862`).
  - `57067278_[6-8,15-35]` (`tdc_g3`, `24` runs: `L1_a0.3 s0..2` + `L2` `12` runs + `L3_a0.03..0.3` `9` runs; ~`9.4` H100-hours).
- **Cross-cluster `80 GB+` GPU audit (12-28-2026 18:40–18:46 CST, Trigger Rule 75):** Inspected all three `80 GB+` SNAP nodes (`peak_gpu_gb = 39.72` GB exceeds `16 GB` `mercury1/2` RTX A4000s, and an earlier `48 GB` L40S pilot attempt `48439388` hit CUDA out-of-memory, so `-C GPU_MEM:80GB` was pinned per `experiments/gpu/CKPT.md`): `skampere1` (`0/8` A100-80GB free), `skampere2` (`0/8` H200-140GB free), `skampere3` (`0/8` B200-180GB free). Leaving the remaining `31/49` tasks queued in Sherlock `57067274`/`57067278` preserves 100% H100 + `torch 2.6.0+cu124` hardware homogeneity across all 3 seeds of every arm.

## Launch Receipt (12-25-2026)
- **Frozen commit:** `a119c5d9d1bb18ec7b1f36d9928a9464486e80fd` (clean detached checkout at `$SCRATCH/tdc_gpu/the-difficulty-confound`).
- **Data manifest:** `$SCRATCH/tdc_gpu/data/v1/manifest.json`, SHA-256 `168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997` (all 5 pools verified: `L1_gradeschool.jsonl`, `L2_competition.jsonl`, `L3_olympiad.jsonl`, `poetry.jsonl`, `web.jsonl`).
- **Environment:** `$SCRATCH/tdc_gpu/venv_py312_torch260` (Python 3.12.1, PyTorch `2.6.0+cu124`, `transformers 4.57.6`), matching seed 0 (`54140287`).
- **Pre-launch status:** `6/49` runs `DONE` (`g1` seed-0: `base`, `E`, `H`, `M`, `N`, `Hrep`), `0` stale claims.
- **Disjoint Slurm arrays submitted via `sherlockctl` (with `PLANS=g1,g2,g3` exported outside `--export=ALL` to avoid Slurm comma splitting; `--mail-type=BEGIN,END,FAIL --mail-user=brando.science@gmail.com`):**
  - **Array 1 (`tdc_g1g2`):** Slurm ID **`57067274`**, indices `10,11,13,14,37,38,40,41,43,44,45,47,48%8` (13 runs: `g1` seeds 1–2 + `g2` `P` seeds 0–2; ~9.4 H100-hours).
  - **Array 2 (`tdc_g3`):** Slurm ID **`57067278`**, indices `0-8,15-35%8` (30 runs: `g3` non-shared cells; ~11.5 H100-hours).
- **Rule 70 `[RUN START]` email:** Sent `12-25-2026` to `brando.science@gmail.com` (CC all 4 Brando accounts).

## Final Harvest, Analysis, and Verification Commands (Run Once `49/49` DONE)
> **Important:** Keep `$SCRATCH/tdc_gpu/the-difficulty-confound` completely clean while any task is running (`--report-dir /tmp/tdc_final_reports` until `49/49` `DONE`).
```bash
sherlockctl exec '
PY=$SCRATCH/tdc_gpu/venv_py312_torch260/bin/python
G=$SCRATCH/tdc_gpu/the-difficulty-confound/experiments/gpu
OUT=$SCRATCH/tdc_gpu/runs
DATA=$SCRATCH/tdc_gpu/data
$PY $G/common/runs.py status --tier main --plans g1,g2,g3 --out-root $OUT
$PY $G/g1_hard_to_easy_putnam_style_vs_gsm8k/analyze.py --out-root $OUT --tier main --report-dir /tmp/tdc_results_g1
$PY $G/common/verify.py --plan g1 --tier main --out-root $OUT --report-dir /tmp/tdc_results_g1
$PY $G/g2_cross_domain_math_vs_poetry/analyze.py --out-root $OUT --tier main --report-dir /tmp/tdc_results_g2
$PY $G/common/verify.py --plan g2 --tier main --out-root $OUT --report-dir /tmp/tdc_results_g2
$PY $G/g3_llm_complexity_vs_alignment_elasticity/analyze.py --out-root $OUT --data-root $DATA --tier main --report-dir /tmp/tdc_results_g3
$PY $G/common/verify.py --plan g3 --tier main --out-root $OUT --data-root $DATA --report-dir /tmp/tdc_results_g3
'
```
Assert `VERIFY PASS` for all three plans (`g1`, `g2`, `g3`), harvest `/tmp/tdc_results_g*` and the `49/49` `metrics.jsonl` archive into `experiments/gpu/g*_*/results_main/` and this folder, update `ARTIFACT_SHA256.json` and ICML 2027 Section 6, and send Rule 70 `[RUN DONE]` email.

**TLDR-end:** [the-difficulty-confound: Exp 30 CKPT] As of `12-28-2026`, `18/49` shared-registry `Qwen2.5-0.5B` `40M`-token runs are `DONE` on Sherlock H100 (`0` failures), harvested bit-exactly into `raw/metrics_18of49.tar.xz`, and verified (`VERIFY30 PASS`); remaining `31/49` runs (`7` in `57067274`, `24` in `57067278`) remain cleanly queued on Sherlock (`0/24` SNAP `80 GB+` GPUs free).
