# CKPT: Experiment 35 (Carry-Matched MLP & Causal Transformer Width × Budget Trajectories)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/CKPT_exp35.md>

- **12-25-2026 14:48 CST:** Froze `PROTOCOL.md` at commit `2a2939022ed729f92ecc443ab99a006a307a3669` before any measured run.
- **12-25-2026 14:49 CST:** `run35.py --check-only` and `pytest -q test_exp35.py` passed (`2 passed`).
- **12-25-2026 14:50–15:04 CST:** Ran all 16 seed jobs (8 Arm A + 8 Arm B = 160 trajectories) across 4 free SNAP `mercury2` RTX A4000 GPUs (`0, 3, 4, 5`, PyTorch `2.5.1+cu124`, `/tmp/tdc_exp35`, zero writes to `/lfs/mercury2/0`). Wall time: `13m47s`.
- **12-25-2026 15:05 CST:** Harvested all `16/16` CSVs into `raw/`, removed `/tmp/tdc_exp35` on `mercury2`, verified GPUs `0, 3, 4, 5` back at `1 MiB / 0%` via `nvidia-smi`.
- **12-25-2026 15:05 CST:** `analyze35.py` + `verify35.py` (`VERIFY35 PASS`, 125/125 cells to `1e-9`) + `pytest -q test_exp35.py` (`2 passed`) + `ARTIFACT_SHA256.json` generated and verified. All gates G1–G4 `SUPPORTED`.
