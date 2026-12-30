# Experiment 42: Pre-Registered Batch-Scaled LR Follow-Up of Exp 41 G4b (`SmolLM2-360M`, MMLU)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/README.md>

Tests whether Exp 41's `NOT_ESTABLISHED` SmolLM2-360M G4b loss to the unrestricted 2D power law (`−149.6%` under fixed `lr = 1e-4`) reverses when learning rate is batch-scaled as `lr(B) = lr_star * sqrt(B/32)` on the same MMLU next-token NLL protocol. This tests the project goal by asking whether the remaining real-LLM G4b boundary is an optimizer-regime artifact rather than a failure of $T^\star(B, \alpha) = S_0 L B + T_1 / \alpha$.

- **Pre-registration (`PREREG.md`, Scientific Rigor 12):** Frozen and committed to `origin/main` strictly prior to any Exp 42 pilot or gated run.
- **Files:** [PREREG.md](PREREG.md) · [PROTOCOL.md](PROTOCOL.md) · [run42.py](run42.py) · [analyze42.py](analyze42.py) · [verify42.py](verify42.py) · [test_exp42.py](test_exp42.py).
