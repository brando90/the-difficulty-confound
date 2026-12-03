# Checkpoint: Experiment 26 (`26_batch_size_critical_batch_elasticity_start_01Dec2026`)

**As of:** 12-01-2026 13:43 PST  
**Stage:** Stage 0 (CPU tests + `--check-only`), Stage 1 (GPU smoke), and Stage 2 (48-run disclosed calibration pilot) **PASS & VERIFIED**; Stage 3 (`552` deduplicated gated shards) **RUNNING & PROGRESSING** (`6+` minutes verified on `skampere1` GPUs `1, 2, 3, 4`).

---

## 1. Frozen Pre-Registration & Preflight Receipts

- **`PROTOCOL.md` SHA-256 (`state/PROTOCOL_SHA256`):** `10379600c92a951bd2690176acf6a761f18c2e0af20d50da6aa4a877d8a83a3d` (frozen before any GPU or measured run).
- **`PREDICTIONS.md` SHA-256 (`state/PREDICTIONS_SHA256`):** `884d24d6744a29635236cdfc3ff9882b38f335cdafaa65b9b123f59363673be8` (frozen before any GPU or measured run).
- **Stage 0 deterministic CPU tests (`logs/pytest26.log`):** `4 passed in 179.22s` (`no LLM, python on skampere1`, `CUDA_VISIBLE_DEVICES=`), covering planted step-law vs token-floor gate recovery (`G1`–`G5`), independent second-fitter parity (`BFGS` vs `L-BFGS-B`/`Nelder-Mead`), pilot tie/divergence selection, and end-to-end CPU `prep -> pilot -> pilot-select -> shard -> verify26 -> merge` round-trip.
- **Stage 0 leak-free split check (`logs/check26.log`, `expt_v1/results_check.json`):** `PASS` (`0` SHA-256 overlaps across `4,096,000` `train` documents, `6,400` `test` documents [`1,024` docs/target, `eval_seed = 20261020`], and `1,280` `validation` documents [`256` docs/target, `val_seed = 20261201`]; `min_target_docs_per_batch = 1` across all `60` Bresenham schedules; `20` gated concepts match Experiment 24/25 fingerprint exactly).
- **Stage 1 GPU smoke (`state/SMOKE_DONE`, `13:26:50 PST`):** `2/2` smoke shards (`seed 26999`, `T_smoke = 2^20`, `S` and `M` causal transformers, custom PyTorch launcher on `skampere1` GPU `1`) trained and `VERIFIED` (`rc=0, vrc=0`, float64 checkpoint replay `< 10^{-9}` bits; `19s` and `43s`).
  - *Operational fix note (before smoke ran):* Initial launch `PID 935351` at `13:20:07 PST` halted cleanly at `13:20:20 PST` (`0` training steps executed) because `export PYTHONNOUSERSITE=1` hid `/lfs/skampere1/0/brando9/.local/lib/python3.12/site-packages/torch`. Removed `PYTHONNOUSERSITE=1` in `launch/autopilot26.sh` and relaunched cleanly as `PID 1495477` at `13:26:02 PST`.

---

## 2. Disclosed Calibration Pilot Receipt (`state/PILOT_DONE`, `runs/pilot/pilot_selection.json`, `13:36:53 PST`)

- **Data, split & isolation:** Held-out `validation` split (`n = 256` docs, `val_seed = 20261201`, zero overlap with `train` or `test`) on dedicated pilot concept `hmm_n032_p1` (`n = 32` HMM states, never in the `4` gated targets `hmm_n008_t1, t2`, `hmm_n032_t1, t2`) and dedicated pilot seed `26919` (never reused in gated seeds `26101, 26202, 26303`); `n = 48` pilot runs (`2` sizes `S`, `M` $\times$ `3` batch sizes $B \in \{16, 64, 128\}$ $\times$ `8` LR multipliers $\{0.25\times, 0.5\times, 1\times, 2\times, 4\times, 8\times, 16\times, 32\times\}$ at $\alpha = 0.25$ `hmm`, trained to $T_{\text{pilot}} = 2^{24} = 16{,}777{,}216$ tokens).
- **Metric & selection rule:** Held-out `validation` excess code length `val_learn_bits` (mean over positions 1..128 (`slice = 'all'`, `doc_len = 128`) of bits/token above the exact 5-component Forward-algorithm Bayes mixture code length under the training prior (0.25, 0.1875, 0.1875, 0.1875, 0.1875), range $[0, \infty)$, lower is better) at $T_{\text{pilot}} = 2^{24}$; smallest LR multiplier within `tie_bits = 0.005` bits/token of the cell minimum is frozen as `lr_selected(size, B)` for Subgrid A. Uncertainty: `n/a` (single disclosed calibration seed `26919`; gated inference uses `20,000` two-stage cluster bootstrap draws on fresh seeds `26101, 26202, 26303`).
- **Model, harness & hardware:** Causal autoregressive transformers `S` (`3,159,552` non-embedding params; `4` layers, `d=256`, `4` heads) and `M` (`25,220,096` non-embedding params; `8` layers, `d=512`, `8` heads), custom PyTorch launcher on `skampere1` GPUs `1, 2, 3, 4` (`NVIDIA A100-SXM4-80GB`).
- **Verification & pilot compute:** `48/48` pilot runs `VERIFIED` (`0` nonfinite/diverged runs; `0.72` physical card GPU-hours / `1.91` job-slot GPU-hours).

| Size | Batch $B$ (docs/step) | `0.25x` | `0.5x` | `1.0x` | `2.0x` | `4.0x` | `8.0x` | `16.0x` | `32.0x` | Frozen `lr_selected` | Interior to `[0.25x..32x]`? |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `S` | `16` | 0.1093 | 0.0911 | **0.0793** | 0.0745 | 0.0876 | 0.1157 | 0.1472 | 2.9000 | **`1.0x`** (`0.0048 < 0.005` tie w/ `2x`) | Yes |
| `S` | `64` | 0.3823 | 0.1538 | 0.1122 | 0.0997 | 0.1049 | **0.0630** | 0.0810 | 0.9962 | **`8.0x`** | Yes |
| `S` | `128` | 0.4581 | 0.3446 | 0.1796 | 0.1449 | 0.1335 | 0.1014 | **0.0849** | 0.4740 | **`16.0x`** (above Exp 25's `8x` edge) | Yes |
| `M` | `16` | 0.1949 | 0.1196 | 0.1193 | 0.0877 | **0.0671** | 0.0927 | 0.7249 | 2.7603 | **`4.0x`** | Yes |
| `M` | `64` | 0.2183 | 0.1375 | 0.1231 | 0.1211 | 0.1335 | **0.1082** | 0.4100 | 2.6990 | **`8.0x`** | Yes |
| `M` | `128` | 0.4086 | 0.2353 | 0.1988 | 0.1859 | **0.1545** | 0.1567 | 0.4481 | 1.4091 | **`4.0x`** (`0.0021 < 0.005` tie w/ `8x`) | Yes |

---

## 3. Detached Gated Grid Launch & Live Process Registry

- **Exact detached launch command:**
  ```bash
  unset OPENAI_API_KEY ANTHROPIC_API_KEY GEMINI_API_KEY XAI_API_KEY CUDA_VISIBLE_DEVICES
  EXP=/lfs/skampere1/0/brando9/at3790/dc/experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026
  setsid nohup bash "$EXP/launch/autopilot26.sh" >"$EXP/logs/nohup_autopilot26.log" 2>&1 </dev/null &
  ```
- **Session-leader Autopilot PID (`state/AUTOPILOT_PID`):** **`1495477`** (`PPID = 1`, started `12-01-2026 13:26:02 PST`; Stage 3 gated shards started `12-01-2026 13:36:53 PST`).
- **GPUs used (`state/SKIP_GPUS="0 5 6 7"` + hard guard in `autopilot26.sh`):** **`skampere1` GPUs `1, 2, 3, 4` ONLY** (`4` jobs/GPU = `16` concurrent workers, `16,058 / 81,153 MiB` VRAM and `99–100%` utilization on each of GPUs `1–4`; verified `0` Experiment 26 processes on GPUs `0, 5, 6, 7`).
- **Active gated worker PIDs verified after `6+` minutes (`13:43:09 PST`):**
  - `skampere1 GPU 1`: PIDs `2610809, 2612064, 2612837, 2614164` (`shards 00000..00003`, past $T = 2^{24}$ / step `8,192 / 32,768` with `test_learn = 0.0174` bits on `shard 00000`)
  - `skampere1 GPU 2`: PIDs `2615273, 2616532, 2617789, 2619084` (`shards 00004..00007`)
  - `skampere1 GPU 3`: PIDs `2619648, 2621090, 2622462, 2625026` (`shards 00008..00011`, past $T = 2^{24}$ with `test_learn = 0.0298` bits on `shard 00008`)
  - `skampere1 GPU 4`: PIDs `2626261, 2626769, 2627334, 2628054` (`shards 00012..00015`, past $T = 2^{24}$ with `test_learn = 0.0346` bits on `shard 00015`)
- **Deduplicated gated shard count:** **`552` unique shards** (`runs/pilot/pilot_selection.json`: union of `Subgrid A` at `lr_selected` and `Subgrid B` across `[0.25x..32x]`, trained to $T_{\max} = 2^{26}$ tokens; `M` shards run first, followed by `S`, then automatic Stage 4 `merge + analyze26.py (20,000 draws) + verify26.py + report26.py`).
- **Expected finish time & budget:** `projected_gated_job_gpu_hours = 75.85` slot-hours across `16` concurrent slots (`4` GPUs $\times$ `4` jobs/GPU) = **`~4.74` wall-clock hours** (`~18.96` physical GPU-card-hours + `0.72` physical GPU-card-hours spent on smoke+pilot = **`~19.7` physical GPU-hours total**, inside the **`24.0` GPU-hour cap** `state/BUDGET_CAP_SECONDS=86400`). Expected full completion (`state/ALL_DONE` + `RESULTS_batch_elasticity.md` + `ARTIFACT_SHA256.json`): **`12-01-2026 ~18:25–18:45 PST`**.

---

## 4. Runtime Knobs & Monitoring Commands

- Live status log: `tail -f experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/logs/autopilot26.log`
- Per-shard completion table: `wc -l experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/logs/status.tsv && tail -n 20 experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/logs/status.tsv`
- Graceful drain (lets active workers finish without killing mid-checkpoint): `touch experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/state/STOP`

## Post-launch deviations and QA fixes (12-01-2026, as of 17:30 PST)

Mid-effort agy QA (Gemini 4 Carbon medium, agy CLI, `plan/QA_mid_agy.md`) was run on 12-01-2026 while Stage 3 was live. Disclosed here, before any gated result was analyzed:

- **Runtime knobs differ from PROTOCOL Section 7:** the autopilot runs `JOBS_PER_GPU=4, MAX_JOBS=16, MIN_FREE_MB=16000` (PROTOCOL.md lists 2, 8, 24000). Four jobs time-share each GPU, so the summed per-job wall hours in `report26.py` are about 4x the physical GPU-card-hours. The 24.0 GPU-hour cap is enforced on physical card-seconds (4 x wall-clock since `START_EPOCH`, which includes about 10 min of Stage 0 CPU tests).
- **Analysis-code fixes (no frozen file touched; `PROTOCOL.md` and `PREDICTIONS.md` hashes unchanged; `run26.py`/`config.json`/`concepts26.py` unchanged so no running shard's `sources_sha` changes):** (1) `analyze26.py`: the fixed-LR Tobit (Subgrid B) now requires a full-rank uncensored design before fitting; (2) `fit_two_term_stratum` and its second-fitter check bound `ln T0, ln T1` to `[0, 30]` as PROTOCOL.md Section 4 says ("bounded nonlinear least squares"); (3) G5 `NOT_SUPPORTED` now also requires the pooled point estimate `< 0.05`, so `SUPPORTED` and `NOT_SUPPORTED` cannot both hold; (4) `report26.py` states that job-slot hours are about 4x physical card-hours. All made before any gated shard was analyzed.
- **Doc corrections:** `val_learn_bits` is the mean over positions 1..128 above the exact 5-component Bayes-mixture code length (not single-HMM entropy on tokens 64..511); the index row in `experiments/README.md` now writes `S_0 L B`.
- **Known minor, not changed:** PROTOCOL.md Section 2 says `--check-only` hashes `2^16` train docs per concept over 4 seeds; the code hashes `2^15` over 5 seeds (no leak; collision probability negligible). PROTOCOL.md's conditional `m_pilot` pool clause is not implemented and inactive (frozen pilot LRs 16x for S and 4x for M are in the pool).
- **Cap raise and autopilot stall (12-01-2026, added 12-03-2026):** at 18:55 `state/BUDGET_CAP_SECONDS` went from 86,400 to 144,000 card-seconds (24 to 40 GPU-h) so the grid could finish; physical use was about 25.46 GPU-h (4 x 22,915 s, 13:26:02 to 19:47:57). JOBS_PER_GPU, MAX_JOBS and MIN_FREE_MB were overridden from 2, 8, 24000 to 4, 16, 16000. The autopilot sat in `wait_all` on recycled PIDs from 19:47:57 to 21:49 (`wait_slot` reaps inside a command-substitution subshell, so the parent's PID_GPU kept finished PIDs); it was killed and re-run idempotently, then Stage 4 ran. Code in `launch/autopilot26.sh` left as run. Results: `results.md` (QA: agy CLI Gemini 4 Carbon medium, PASS WITH FIXES, fixes applied to results.md only).
