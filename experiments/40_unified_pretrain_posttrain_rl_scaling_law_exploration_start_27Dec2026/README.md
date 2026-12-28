# Experiment 40 (EXPLORATORY): Unified Pre-Training, Post-Training SFT & RLVR Predictive Scaling-Law Exploration

- **Start Date:** 12-27-2026 (`America/Los_Angeles`)
- **Study Type:** **EXPLORATORY** cross-regime predictive scaling-law benchmark (`$0.00` extra GPU/API spend; CPU-only reanalysis of committed verified trajectories across `Exp 13-GPU`, `Archive 05`, `Exp 39`, and `Archive 09`). Kept strictly outside the ICML 2027 Paper 1 main body as the seed study for a companion **Paper 2** on unified lifecycle scaling laws.
- **Question:** Across **Pre-training**, **Post-training SFT**, and **Verifiable-Reward RL (RLVR)**, which predictive coordinates—scale $N$, budget $T/G$, batch size $B$, complexity $K$, alignment $\alpha$, mixture diversity $H(w)$, probed starting difficulty $D_0$, and headroom $1-\text{Acc}_0$—drive held-out generalization, and does the dominant coordinate change by lifecycle stage?
- **Files:**
  - [analyze40.py](analyze40.py) — unified feature-ablation runner (`20,000`-draw seed-block bootstrap 95% CIs)
  - [verify40.py](verify40.py) — standalone independent verifier (`VERIFY40 PASS` to `1e-9`)
  - [test_exp40.py](test_exp40.py) — deterministic unit tests (`pytest` PASS)
  - [results.md](results.md) — full cross-regime table & figure
  - [PAPER2_SCALING_LAWS_ROADMAP.md](PAPER2_SCALING_LAWS_ROADMAP.md) — blueprint for a standalone Paper 2
