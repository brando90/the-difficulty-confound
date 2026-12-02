# Live Results: Experiment 26 (`26_batch_size_critical_batch_elasticity_start_01Dec2026`)

**Status:** **IN PROGRESS** on `skampere1` GPUs `1, 2, 3, 4` (`autopilot26.sh` PID `1495477`; Stage 0 preflight, Stage 1 GPU smoke, and Stage 2 disclosed calibration pilot **COMPLETE & VERIFIED**; Stage 3 `552` deduplicated gated shards running since `13:36:53 PST`, expected finish `12-01-2026 ~18:25–18:45 PST` within the `24.0` GPU-hour cap). Upon Stage 4 completion, `report26.py` writes the final `RESULTS_batch_elasticity.md` and updates this file automatically.

## Stage Progress

| Stage | Scope | Status | Receipt |
|---|---|---|---|
| Preflight & Unit Tests | `pytest` (`4/4` tests) + `run26.py --check-only` (`0` train/val/test SHA-256 overlaps across `4,096,000` train / `6,400` test / `1,280` val docs) | **COMPLETE** | `logs/pytest26.log`, `expt_v1/results_check.json` |
| GPU Smoke | `2/2` shards to $2^{20}$ tokens (`seed 26999`, `S` & `M`, `skampere1` GPU `1`) + float64 replay `< 10^{-9}` bits | **COMPLETE** | `state/SMOKE_DONE` (`13:26:50 PST`) |
| Disclosed Calibration Pilot | `48/48` runs (`seed 26919`, `hmm_n032_p1`, $B \in \{16,64,128\}$, LR $\in [0.25\times..32\times]$, $T = 2^{24}$) `VERIFIED` (`0` diverged; `0.72` physical GPU-h) | **COMPLETE** | `runs/pilot/pilot_selection.json` (`13:36:52 PST`) |
| Gated Grid (`G1`–`G5`) | `552` deduplicated shards (`Subgrid A` + `Subgrid B`) across `skampere1` GPUs `1–4` (`16` workers active; verified `6+` min progress past $T = 2^{24}$ on Wave 1) | **IN PROGRESS** | `CKPT_exp26.md`, `logs/autopilot26.log` |
| Analysis, Replay & Report | `analyze26.py` (`20,000` two-stage cluster bootstrap draws) + `verify26.py` + `report26.py` | **QUEUED (auto Stage 4)** | `RESULTS_batch_elasticity.md` |

## Disclosed Calibration Pilot Summary (Not Gated; Never Reused in Gated Fits)

- **Data & split:** Held-out `validation` split (`n = 256` docs, `val_seed = 20261201`, zero overlap with `train` or `test`) on dedicated pilot concept `hmm_n032_p1` (`32` states) and pilot seed `26919` (`n = 48` runs at $\alpha = 0.25$ `hmm`, $T_{\text{pilot}} = 2^{24}$ tokens; uncertainty `n/a` for single calibration seed).
- **Metric:** `val_learn_bits` (excess code length, mean over positions 1..128 (`slice = 'all'`, `doc_len = 128`), in bits/token above the exact 5-component Forward-algorithm Bayes mixture code length under the training prior (0.25, 0.1875, 0.1875, 0.1875, 0.1875), range $[0, \infty)$, lower is better).
- **Model, harness & hardware:** Causal transformers `S` (`3.16M` non-embedding params) and `M` (`25.22M` non-embedding params), custom PyTorch launcher on `skampere1` GPUs `1, 2, 3, 4` (`NVIDIA A100-SXM4-80GB`).
- **Frozen `lr_selected` (`tie_bits = 0.005`):**
  - `S`: `B=16 -> 1.0x` (`0.0793` bits, tied within `0.0048` bits of `2.0x` `0.0745`), `B=64 -> 8.0x` (`0.0630` bits), `B=128 -> 16.0x` (`0.0849` bits vs `8.0x` `0.1014` bits — interior above Exp 25's `8x` edge; `32.0x` rises to `0.4740` bits).
  - `M`: `B=16 -> 4.0x` (`0.0671` bits), `B=64 -> 8.0x` (`0.1082` bits; `16.0x` rises to `0.4100`), `B=128 -> 4.0x` (`0.1545` bits, tied within `0.0021` bits of `8.0x` `0.1567`; `16.0x` rises to `0.4481`).
  - All `6/6` `(size, B)` pilot selections lie strictly inside `[0.25x..32x]` (`0` boundary picks at `0.25x` or `32x`), and at equal token budget $T_{\text{pilot}} = 2^{24}$ on `M`, best validation excess code length rises monotonically with batch size (`0.0671` at `B=16` $\to$ `0.1082` at `B=64` $\to$ `0.1545` bits/token at `B=128`).
