# Experiment 27 (Exploratory): Step-Law Confidence Intervals and Learning-Rate Grid-Edge Sensitivity on Experiment 25 (`27_exp25_step_law_and_lr_edge_reanalysis_start_01Dec2026`)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/27_exp25_step_law_and_lr_edge_reanalysis_start_01Dec2026/README.md>

**As of:** 12-01-2026. **Status:** Exploratory CPU-only secondary analysis (`no LLM, python on skampere1`).

Reanalyzes [Experiment 25](../25_alpha_elasticity_diagnosis/RESULTS_alpha_elasticity.md)'s `2,880` verified runs (`expt_v1/results/`, read-only) with `20,000` two-stage seed/target bootstrap draws, individual-run censoring-aware nonlinear Tobit fits, interior-LR (`1x–4x`) and grid-edge (`33/64` settings) sensitivity tests, leave-one-seed-out cross-validated LR selection, and $\alpha = 0.02$ extrapolation backtests.

- **Protocol (written before code):** [PROTOCOL.md](PROTOCOL.md)
- **Results:** [RESULTS_exp25_step_law_reanalysis.md](RESULTS_exp25_step_law_reanalysis.md) · [results.md](results.md)
- **Code & tests:** [`expt_v1/`](expt_v1/)

**TLDR-end:** [the-difficulty-confound: Exp 27 README] Exploratory CPU reanalysis of Experiment 25's 2,880 runs testing $T^\star \approx T_0 + T_1/\alpha$ intervals, censoring-aware nonlinear Tobit, and `33/64` LR grid-edge sensitivity.
