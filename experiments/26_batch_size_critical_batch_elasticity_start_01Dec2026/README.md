# Experiment 26: Batch-Size and Extended Learning-Rate Test of Step-Limited Dilution Elasticity (`26_batch_size_critical_batch_elasticity_start_01Dec2026`)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/README.md>

**As of:** 12-01-2026.

Tests whether [Experiment 25](../25_alpha_elasticity_diagnosis/RESULTS_alpha_elasticity.md)'s share-independent bill $T_0$ ($\approx 90\%\text{–}93\%$ of the $\alpha = 1$ token cost at $B = 128$) is genuinely a fixed number of optimizer steps ($T^\star(B, \alpha) \approx S_0 L B + T_1 / \alpha$) rather than a fixed token floor, and whether extending per-setting learning rates across a $128\times$ range (`[0.25x..32x]`, addressing Experiment 25's `33/64` grid-edge cells) changes target-share elasticity $e_\alpha$.

- **Locked protocol:** [PROTOCOL.md](PROTOCOL.md)
- **Pre-run predictions:** [PREDICTIONS.md](PREDICTIONS.md)
- **Live checkpoint & job log:** [CKPT_exp26.md](CKPT_exp26.md)
- **Live results status:** [results.md](results.md)
- **Code & tests:** [`expt_v1/`](expt_v1/) (imports Experiments 13, 24, and 25 read-only)
- **Autopilot launcher:** [`launch/autopilot26.sh`](launch/autopilot26.sh) (`skampere1` GPUs `1, 2, 3, 4` only; 24 GPU-hour cap)

**TLDR-end:** [the-difficulty-confound: Exp 26 README] Experiment 26 varies batch size $B \in \{16, 64, 128\}$ at fixed shares $\alpha \in \{0.10, 0.25, 1.00\}$ and extends learning rates across `0.25x–32x` on `skampere1` GPUs 1–4 (`<= 24` GPU-hours) to test $T^\star(B, \alpha) \approx S_0 L B + T_1/\alpha$ out of sample.
