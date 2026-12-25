# Experiment 37: Step-Saturated Identifiability (Lean 4) & Two-Batch Anchor Calibration

- **Date:** 12-25-2026
- **Status:** Active (formal Lean 4.18.0 proofs + exact rational `pytest` + secondary zero-leakage calibration check on committed Experiments 26 and 29; zero new GPU runs)

## Research Question
Why did Experiment 36's single-batch $B=128$ step-plus-token fit fail out-of-sample on boundary cell `M|8` (`log-R^2 = -1.822`), and does **two-batch anchor calibration** ($B \in \{16, 128\} \to$ held-out $B = 64$) mathematically and empirically resolve step-saturated non-identifiability across all 4 cells of Experiment 26?

## Contents
- [PROTOCOL.md](PROTOCOL.md): Formal theorem statements (`T6` sensitivity amplification, `T7` exact two-point identification) and zero-leakage batch-split evaluation protocol.
- [lean/IdentifiabilityLaw.lean](lean/IdentifiabilityLaw.lean) & [lean/axioms_output_25Dec2026.txt](lean/axioms_output_25Dec2026.txt): Standalone Lean 4.18.0 machine-checked proofs (zero `sorry`, standard axioms only).
- [tests/test_identifiability_law.py](tests/test_identifiability_law.py): Exact `fractions.Fraction` numerical & counterexample tests.
- [analyze37.py](analyze37.py) & [verify37.py](verify37.py): Zero-leakage batch-split evaluation across Experiments 26 and 29 + strict axiom & `1e-9` verifier.
- [results.md](results.md), [summary37.json](summary37.json), [ARTIFACT_SHA256.json](ARTIFACT_SHA256.json).
