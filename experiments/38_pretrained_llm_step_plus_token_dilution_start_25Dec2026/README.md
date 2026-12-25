# Experiment 38: Pre-Registered Real-Pretrained-LLM Validation of the Step-Plus-Token Dilution Law (`Qwen2.5-0.5B`)

- **Date:** 12-25-2026
- **Status:** Pre-registered (`PROTOCOL.md` frozen before gated runs); 63 gated runs on `Qwen/Qwen2.5-0.5B` (3 fresh seeds × 3 batch sizes × 7 `(arm, alpha)` cells) on SNAP `mercury2` RTX A4000 GPU 0.

## Research Question
Does the optimizer step-plus-token mixture dilution law $T^\star(B, \alpha) \approx S_0 L B + T_1 / \alpha$ (verified in Tracks B and Experiments 25, 26, 29, 36, and 37 on synthetic HMMs) hold directly on a **real pretrained large language model (`Qwen/Qwen2.5-0.5B`)** fine-tuned on real GSM8K math problems mixed with real unrelated WikiText prose or zero-gradient masked distractors?

## Contents
- [PROTOCOL.md](PROTOCOL.md): Frozen pre-registered design, pilot disclosure (`seed 38000`, never reused), exact leak-free splits, and 4 pass/fail gates (`G1`–`G4`).
- [run38.py](run38.py): Exact `bf16` + gradient-checkpointing training and evaluation script.
- `raw/`: 63 harvested per-run trajectory CSVs (`3` seeds × `3` batch sizes × `7` cells).
- `analyze38.py`, `verify38.py`, `test_exp38.py`, `results.md`, `summary38.json`, `ARTIFACT_SHA256.json`.
