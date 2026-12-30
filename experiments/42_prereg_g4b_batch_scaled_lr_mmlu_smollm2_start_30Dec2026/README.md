# Experiment 42: Pre-Registered Batch-Scaled LR Follow-Up of Exp 41 G4b (`SmolLM2-360M`, MMLU)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/README.md>

Tests whether Exp 41's `NOT_ESTABLISHED` SmolLM2-360M G4b loss to the unrestricted 2D power law (`−149.6%` under fixed `lr = 1e-4`) reverses when learning rate is batch-scaled as `lr(B) = lr_star * sqrt(B/32)` on the same MMLU next-token NLL protocol. This tests the project goal by asking whether the remaining real-LLM G4b boundary is an optimizer-regime artifact rather than a failure of $T^\star(B, \alpha) = S_0 L B + T_1 / \alpha$.

- **Pre-registration (`PREREG.md`, Scientific Rigor 12):** Frozen at [`961f1350`](https://github.com/brando90/the-difficulty-confound/commit/961f1350) and committed to `origin/main` strictly prior to any Exp 42 pilot or gated run.
- **Status (12-30-2026):** COMPLETE. `60/60` gated runs, `0/60` censored. Headline G4b `NOT_ESTABLISHED` at `-103.6% [-134.5%, -78.1%]` vs the 2D power law; G1 `e_B=-0.076 [-0.097, -0.044]` `NOT_ESTABLISHED` (`17/20` `B=128` first-step crossings); G4a `-140.0%` `NOT_ESTABLISHED`; G2 `0.184 [0.150, 0.218]` `SUPPORTED`. See [results.md](results.md) and [HOW_TO_READ_RESULTS.md](HOW_TO_READ_RESULTS.md).
- **Files:** [PREREG.md](PREREG.md) · [PROTOCOL.md](PROTOCOL.md) · [run42.py](run42.py) · [analyze42.py](analyze42.py) · [verify42.py](verify42.py) · [test_exp42.py](test_exp42.py) · [results.md](results.md) · [HOW_TO_READ_RESULTS.md](HOW_TO_READ_RESULTS.md).
