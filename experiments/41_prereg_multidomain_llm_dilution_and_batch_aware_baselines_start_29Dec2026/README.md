# Experiment 41: Pre-Registered Cross-Domain (`MMLU`) Multi-Family Pretrained-LLM Dilution & Batch-Aware Baselines

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/README.md>

Tests whether the step-plus-token dilution law $T^\star(B, \alpha) = S_0 L B + T_1 / \alpha$ generalizes beyond `GSM8K` math (`Exp 39`) to a disjoint 57-subject academic QA domain (`cais/mmlu`) and two additional pretrained LLM families (`Qwen/Qwen3-0.6B-Base` and `HuggingFaceTB/SmolLM2-360M`), prospectively comparing Eq. (1) against **both** the batch-blind null (`G4a`) and an **unrestricted batch-aware 2D power law** (`G4b`) under exact log-linear crossing interpolation, right-censored Gaussian Tobit MLE, `20,000`-draw 5-seed block bootstrap, and Holm-Bonferroni step-down correction (`m = 6` primary gates/model).

- **Pre-registration (`PREREG.md`, Scientific Rigor 12):** Frozen and committed to `origin/main` strictly prior to any gated run on `heldout_test` (includes ready-to-paste anonymous OSF/AsPredicted draft and ICML 2027 submission form answer).
- **Files:** [PREREG.md](PREREG.md) · [PROTOCOL.md](PROTOCOL.md) · [run41.py](run41.py) · [analyze41.py](analyze41.py) · [verify41.py](verify41.py) · [test_exp41.py](test_exp41.py).
