# Experiment 30: Real-LLM Main-Tier Suite (`g1` Hard-to-Easy, `g2` Cross-Domain Math→Poetry, `g3` Complexity vs. Alignment Elasticity)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/README.md>

Fills reserved experiment slot `30_` (`experiments/README.md`, `CKPT_exp29.md`) for the unified real-LLM main-tier (`Qwen2.5-0.5B`, 40M tokens, 3 seeds, 49 shared runs across `g1`, `g2`, and `g3`).

- **Status (12-25-2026):** `6/49` runs `DONE` (`g1` seed-0 preview, analyzed in Experiment 28); remaining `43/49` runs submitted cleanly to Stanford Sherlock (`57067274` `tdc_g1g2`, 13 runs; `57067278` `tdc_g3`, 30 runs) at frozen commit `a119c5d9d1bb18ec7b1f36d9928a9464486e80fd`.
- See [CKPT_exp30.md](CKPT_exp30.md) for live Slurm array IDs, verification state, and exact harvest commands.
