# Experiment 36: Step-Plus-Token Dilution Theory (Lean 4) and Empirical Master-Curve Collapse

- **Date:** 12-25-2026
- **Status:** Active (formal Lean 4 proofs + secondary structural verification of frozen Experiments 25, 26, and 29; zero new GPU training runs)

## Research Question
Does the optimizer step-plus-token mixture dilution law
$$T^\star(B, \alpha) = S_0 L B + \frac{T_1}{\alpha}$$
satisfy exact, machine-checked algebraic laws explaining (i) sub-linear distractor dilution ($0 < e_\alpha < 1$), (ii) exact batch/share elasticity duality ($e_\alpha + e_B = 1$), (iii) strict monotonicity in batch size $B$ and target share $\alpha$, (iv) the step-to-token crossover share $\alpha_c(B) = T_1 / (S_0 L B)$, and (v) dimensionless master-curve collapse $T^\star / (S_0 L B) = 1 + 1/u$ with $u = \alpha / \alpha_c(B)$ — and does that parameter-free master curve collapse the held-out batch-size runs of Experiment 26 ($B \in \{16, 64, 128\}$) using only the frozen $B=128$-fitted parameters?

## Contents
- [PROTOCOL.md](PROTOCOL.md): Locked theorem statements, exact rational check contract, and out-of-sample collapse specification.
- [lean/StepPlusTokenLaw.lean](lean/StepPlusTokenLaw.lean): Self-contained Lean 4.18.0 machine-checked proofs (zero `sorry`, zero custom axioms).
- [lean/axioms_output_25Dec2026.txt](lean/axioms_output_25Dec2026.txt): Saved Lean 4 compiler & `#print axioms` receipt.
- [tests/test_step_plus_token_law.py](tests/test_step_plus_token_law.py): Exact `fractions.Fraction` numerical & counterexample `pytest` suite.
- [analyze36.py](analyze36.py) & [verify36.py](verify36.py): Secondary empirical master-curve collapse and publication figures (`Figure 2` and `Figure 3` for the unified ICML 2027 manuscript).
- [results.md](results.md) & [summary36.json](summary36.json): Verified empirical collapse diagnostics and artifact receipts.
- [ARTIFACT_SHA256.json](ARTIFACT_SHA256.json): SHA-256 manifest pinning all Experiment 36 artifacts.
