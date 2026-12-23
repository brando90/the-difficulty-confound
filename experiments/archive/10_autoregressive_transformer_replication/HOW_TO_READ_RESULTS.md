# How to read Experiment 10 results (erratum, 12-23-2026)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/archive/10_autoregressive_transformer_replication/HOW_TO_READ_RESULTS.md>

**TLDR:** The frozen README's blanket ceiling-saturation sentence is too strong, and its width-32 summary mixes full-stratum and pure-compositional contrasts. Use this erratum with the pinned JSON receipts; every frozen gate verdict is unchanged.

**As of:** 12-23-2026 12:34 CST.

## Source-backed corrections

- **Contrasts:** On the reported test split, descriptive eight-seed means at width 32 are **11.76 / 2.38 percentage points full-stratum** (`e_low` / `e_high`) and **8.65 / 2.29 points pure-compositional** (`pure_low` / `pure_high`). Full-stratum recovery is **93.19%**; pure-compositional recovery is **94.52%**. Both have **+0.23 points** control change. Positive point estimates occur at every width, but these per-width values are descriptive means, not new gate decisions; no new per-width intervals were computed (p-val=n/a). Sources: [intervention_summary.json](expt_v1/results/intervention_summary.json) and [retention_summary.json](expt_v1/results/retention_summary.json).
- **Near-ceiling accuracy:** After 1,500 pretraining updates at widths 64, 96, 128, and 384, target accuracy ranges from **98.32% to 99.18% full-stratum** and **98.35% to 99.10% pure**, while control accuracy is **100%**. “Near ceiling” is supported; the frozen README's “>99.8% to 100.0% across both carry strata” wording is not.
- **Loss claim:** The summary-only package does not contain the raw metric tables needed to verify the frozen README's `loss < 0.005 bits` statement. Do not cite that numerical loss claim without the original raw metrics.
- **Frozen verdicts:** All five prospective gates remain **NOT_ESTABLISHED** under the frozen criteria in [RESULTS_transformer_history.md](RESULTS_transformer_history.md). This erratum changes no protocol, threshold, result table, or hash receipt.

## Verification scope

No new training or replay ran for this erratum. The required `pretrain_test_metrics.csv`, `test_metrics.csv`, and `cell_test_metrics.csv` inputs are absent from this summary-only package, so an independent analysis rerun remains pending. The numerical corrections above read only the committed, SHA-256-pinned JSON summaries.
