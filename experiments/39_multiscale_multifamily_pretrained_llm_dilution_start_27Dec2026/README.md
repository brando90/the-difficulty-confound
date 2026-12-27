# Experiment 39: Pre-Registered Multi-Family 3B Pretrained-LLM Validation of Step-Plus-Token Dilution

- **Start Date:** 12-27-2026 (`America/Los_Angeles`)
- **Models (2 independent families at 3B scale):**
  - `Qwen/Qwen2.5-3B` (`3.09B` parameters, Apache-2.0) — 5 fresh seeds (`105` gated runs)
  - `ibm-granite/granite-3b-code-base` (`3.3B` parameters, Apache-2.0) — 5 fresh seeds (`105` gated runs)
- **Question:** Does the step-plus-token dilution law $T^\star(B, \alpha) = S_0 L B + T_1/\alpha$ (Propositions 2 & 3, Experiments 25–29, 36–38) pass pre-registered, non-censored, zero-leakage prospective gates on 3B pretrained large language models (LLMs) across two distinct model families, and does real `WikiText` prose strictly increase dilution elasticity above zero-gradient `masked` distractors?
- **Key methodological upgrades over Experiment 38:**
  1. Official GSM8K `test` (`1,319` items) is deterministically split (`seed 39000`) into two strictly disjoint halves (`0` SHA-256 item-hash overlap): `cal_test` (`659` items, used ONLY by the `seed 39000` pilot) and `heldout_test` (`660` items, never loaded by the pilot and never used for early stopping), eliminating the `+0.652`-nat train/test offset that censored Experiment 38.
  2. `16×` batch-size span (`B ∈ {8, 32, 128}`) enabling true out-of-sample batch extrapolation (`B ∈ {8, 32} -> held-out B = 128`).
  3. `5` fresh seeds per model (`126` distinct bootstrap compositions vs. `10` with 3 seeds), censoring-aware Tobit MLE (zero silent cap-imputation), pre-registered threshold-sensitivity bands, and a 100% standalone independent verifier (`verify39.py`).
- **Locked Protocol:** [PROTOCOL.md](PROTOCOL.md)
- **Live Results:** `results.md` (written after all `210/210` gated runs complete and verify).
