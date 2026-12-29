# CKPT: Experiment 30 (Real-LLM Main Tier: `g1` seeds 1–2, `g2`, and `g3` on Sherlock)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/CKPT_exp30.md>

**As of:** 12-29-2026 12:35 CST (12-29-2026 18:35 UTC).

## Live Progress & Wave-2 Harvest (`21/49` Complete, `12-29-2026`)
- **Completed & harvested bit-exactly:** **`21/49` unique registry runs `DONE`** (`g1`: `14/16`, `g2`: `8/13`, `g3`: `14/37`), **`0` failures**, **`0` stale claims**, all on identical Stanford Sherlock `NVIDIA H100 80GB HBM3` (`peak_gpu_gb = 39.72` GB, PyTorch `2.6.0+cu124`).
  - Newly completed since 12-28-2026 (`18/49 -> 21/49`): `57067274_40` (`H s1`), `57067274_41` (`H s2`), and `57067278_6` (`L1_a0.3 s0`) — completing **`3/3` seeds of `H` (`100% L3_olympiad`)** and **`3/3` seeds of `C1` (`M_K = T*(L3,1)/T*(L1,1)`)**!
  - Archived in [`raw/metrics_21of49.tar.xz`](raw/metrics_21of49.tar.xz) (`SHA-256: 3c480024d98a91e8ea977f8603e9e36200da32a2999f62abae1fc22b003dfb3d`) + [`raw/data_manifest.json`](raw/data_manifest.json) (`SHA-256: 168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997`), independently verified by [`verify30.py`](verify30.py) (`VERIFY30 PASS`, `pytest test_exp30.py` `5/5 PASS`); full live table in [`results.md`](results.md).
- **Queued (`PD Priority` on Sherlock):** **`28/49` runs remaining** (~`12.6` H100-hours total):
  - `57067274_[43-45,47-48%8]` (`tdc_g1g2`, `5` runs: `P s0,s1,s2`, `N s1,s2`; ~`3.5` H100-hours).
  - `57067278_[7-8,15-35%8]` (`tdc_g3`, `23` runs: `L1_a0.3 s1,s2` + `L2` `12` runs + `L3_a0.03..0.3` `9` runs; ~`9.1` H100-hours).
- **Cross-cluster `80 GB+` GPU audit (`12-29-2026`, Trigger Rule 75):** Inspected all three `80 GB+` SNAP nodes: `skampere1` (`0/8` empty A100-80GB), `skampere2` (`0/8` empty H200-140GB), `skampere3` (`0/8` empty B200-180GB). Leaving the remaining `28/49` tasks queued in Sherlock `57067274`/`57067278` preserves 100% H100 + `torch 2.6.0+cu124` homogeneity across all `49` runs.

## Launch Receipt (12-25-2026)
- **Frozen commit:** `a119c5d9d1bb18ec7b1f36d9928a9464486e80fd` (clean detached checkout at `$SCRATCH/tdc_gpu/the-difficulty-confound`).
- **Data manifest:** `$SCRATCH/tdc_gpu/data/v1/manifest.json`, SHA-256 `168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997`.
- **Environment:** `$SCRATCH/tdc_gpu/venv_py312_torch260` (Python 3.12.1, PyTorch `2.6.0+cu124`, `transformers 4.57.6`).
- **Slurm arrays:** `57067274` (`tdc_g1g2`) and `57067278` (`tdc_g3`).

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
Assert `VERIFY PASS` for all three plans (`g1`, `g2`, `g3`), harvest `/tmp/tdc_results_g*` and the `49/49` `metrics.jsonl` archive into `experiments/gpu/g*_*/results_main/` and this folder, update `ARTIFACT_SHA256.json` and ICML 2027 Section 6, and send Rule 70 `[RUN DONE]` email To `brando.science@gmail.com` ONLY (no Cc/Bcc).

**TLDR-end:** [the-difficulty-confound: Exp 30 CKPT] As of `12-29-2026`, `21/49` shared-registry `Qwen2.5-0.5B` `40M`-token runs are `DONE` on Sherlock H100 (`0` failures), harvested bit-exactly into `raw/metrics_21of49.tar.xz` (`1,247` unique rows), and verified (`VERIFY30 PASS`, `5/5` `pytest`), completing `3/3` seeds of all 4 `g1` math arms (`E, H, M, Hrep`) and `C1` (`M_K = 2.583 [2.556, 2.610]`); remaining `28/49` runs (`5` in `57067274`, `23` in `57067278`) remain cleanly queued on Sherlock.
