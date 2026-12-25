# How to read Experiment 31 results (additive audit note, 12-25-2026)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/HOW_TO_READ_RESULTS.md>

**As of:** 12-25-2026.

## Purpose

All original Experiment 31 files pinned in [ARTIFACT_SHA256.json](ARTIFACT_SHA256.json) remain byte-identical. This note records three non-substantive packaging/generator errata and the additive `G6a` exact-arithmetic check:

1. **Seeded exact-`Fraction` check for `G6a` (`lean/DifficultyInvariance.lean`):** [tests/test_g6a_lean_identity.py](tests/test_g6a_lean_identity.py) adds the deterministic seeded `pytest` check requested by `PROTOCOL.md` (exact `fractions.Fraction` verification of `logit_eq_effDiff` and `exposure_not_identified`, explicit failing counterexample for cross-mixture invariance, and Rasch `scoreFn` monotonicity + negative-$\tau^2$ counterexample). The original Lean 4 axiom receipt (`lean/axioms_output_11Dec2026.txt`) remains pinned unchanged.
2. **Known generator leftovers (already fixed in committed tables):**
   - `code/summarize_e3.py` writes merged-lineage matrix names verbatim; if regenerated directly, escape any pipe character or keep the committed Markdown tables in `results/e3/e3_tables.md` and `results.md`.
   - In `results.md`, the D3 step-1000 `G4b` cell is explicitly labeled `"not testable (G4a fails)"`, whereas the original generator emitted the raw boolean.
3. **External WILD response matrices (`F13` in [QA_astra_ultra_11Dec2026.md](QA_astra_ultra_11Dec2026.md)):** The WILD parquet inputs remain external to this repository, so `E3` summary counts verify against the committed JSONs rather than regenerating from raw parquet inside this checkout.
