# Protocol: Experiment 42 — Batch-Scaled Learning-Rate Follow-Up of Exp 41 G4b on SmolLM2-360M MMLU

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/PROTOCOL.md>

See [`PREREG.md`](PREREG.md) for the complete pre-registration frozen and committed to `origin/main` strictly prior to any Exp 42 pilot score or gated `heldout_test` run (Scientific Rigor 12). Locked items: SmolLM2-360M only; packing seed `42000`; pilot seed `42000` on `cal_val` selecting `lr_star` from `{3e-5, 1e-4, 3e-4}`; gated `lr(B) = lr_star * sqrt(B/32)`; seeds `42101..42105`; `60` runs; `Delta_star = 0.055` nats; exact log-linear crossing; Tobit MLE; `20,000`-draw 5-seed block bootstrap (`rng_seed = 42155`); Holm–Bonferroni `m = 4` (`G1`, `G2`, `G4a`, headline `G4b`). Exp 41 SmolLM2 fixed-LR G4b `−149.6%` is the historical control.
