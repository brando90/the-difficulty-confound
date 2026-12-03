# Experiment 28: g1 Main-Tier Seed-0 First Look, Harvested Read-Only From Sherlock (`28_gpu_g1_main_seed0_harvest_start_02Dec2026`)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/README.md>

**As of:** 12-02-2026. **Status:** COMPLETE (preview, no gates).

The real-model GPU plan g1 (`experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/PLAN.md`) asks whether training Qwen2.5-0.5B only on olympiad-style ("Putnam-style") maths also buys grade-school maths (GSM8K). Its seed-0 first look (6 runs at 40M tokens: easy-only E, hard-only H, mixed M, web control N, repeated hard slice Hrep, base) finished on Sherlock on 11-30-2026 and had not been analysed. This folder harvests those runs read-only, runs the frozen `analyze.py` and `verify.py`, recomputes everything independently, re-grades the raw generations, and documents why g2 and g3 never started.

- **Protocol (written before any number was opened):** [PROTOCOL.md](PROTOCOL.md)
- **Results:** [results.md](results.md)
- **Checkpoint, decisions, relaunch steps:** [CKPT_exp28.md](CKPT_exp28.md)
- **Code:** [`expt_v1/`](expt_v1/) (`run_frozen28.py` shim, `recompute28.py`, `report28.py`, `test_exp28.py`); raw harvested runs in `expt_v1/raw/` (two `.tar.xz` archives); receipts in [ARTIFACT_SHA256.json](ARTIFACT_SHA256.json)

**TLDR-end:** [the-difficulty-confound: Exp 28 README] Seed-0 preview of g1 at 40M tokens: no visible easy-vs-hard GSM8K difference (E - H -1.29 [-4.25, +1.59]) and a 15x-repeated hard slice scores 10.61 points lower than fresh hard data; g2/g3 never ran because sbatch split `PLANS=g1,g2,g3` at its commas.
