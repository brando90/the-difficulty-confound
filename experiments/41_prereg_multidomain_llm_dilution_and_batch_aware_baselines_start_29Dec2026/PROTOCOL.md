# Protocol: Experiment 41 — Cross-Domain (`MMLU`) Multi-Family Pretrained-LLM Dilution & Pre-Registered Batch-Aware Baselines

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/PROTOCOL.md>

See [`PREREG.md`](PREREG.md) for the complete pre-registration frozen and committed to `origin/main` strictly prior to any gated run on `heldout_test` (Scientific Rigor 12), including the calibration pilot disclosure (`seed 41000`, `MMLU validation` only), exact prompt/formatting rules, locked model hyperparameters (`Qwen/Qwen3-0.6B-Base` `lr=1e-5`, $\Delta^\star=0.050$ nats; `HuggingFaceTB/SmolLM2-360M` `lr=1e-4`, $\Delta^\star=0.055$ nats), exact log-linear crossing rule, Tobit MLE + `20,000`-draw 5-seed block bootstrap, and Holm-Bonferroni (`m=6`) gate definitions (`G1`, `G2`, `G3`, `G4a`, `G4b`, `G5`).
