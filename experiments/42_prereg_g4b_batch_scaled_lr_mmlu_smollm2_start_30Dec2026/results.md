# Results: Experiment 42 — Batch-Scaled LR Follow-Up of Exp 41 G4b (`SmolLM2-360M`, MMLU)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/results.md>

- **Date:** 12-30-2026 (`~9 min` gated wall time on SNAP `mercury2` NVIDIA RTX A4000 GPUs `0–9`; `$0.00` paid API spend)
- **Pre-registration freeze (Scientific Rigor 12):** [`961f1350`](https://github.com/brando90/the-difficulty-confound/commit/961f1350) (`PREREG.md`, `PROTOCOL.md`, `run42.py`, `analyze42.py`, `verify42.py` committed and pushed **before** any Exp 42 pilot or gated score).
- **Hardware disclosure:** `mercury2` RTX A4000 16 GB with `micro_batch=4` and gradient checkpointing (allowed in `PREREG.md` solely for memory). Peak allocated VRAM `4842.0` MiB (`4.73` GiB). Optimizer AdamW, `bf16`, `T_cap=524,288`, and zero early stopping match the freeze.
- **Metric definitions:** next-token NLL on `128` packed MMLU `test` chunks. `e_B` is the Tobit slope of `ln T*` on `ln B` at `α=1`. Masked `e_α` is the sign-flipped Tobit slope of `ln T*` on `ln α`. RMSE cut = `(RMSE_baseline − RMSE_Eq1) / RMSE_baseline`; a negative cut means Eq. (1) has higher held-out log-RMSE than the named baseline.
- **Checkpoint-resolution caveat (not a gate change):** `17/60` runs, all at `B=128` (`17/20` held-out `B=128` cells), cross `Δ*=0.055` on the first optimizer step. The first checkpoint is `32,768` tokens, so those `T*` values are linear interpolations inside step 1 (`analyze42.py`). Pre-registered G1/G4a/G4b remain `NOT_ESTABLISHED` and G2 remains `SUPPORTED`; the negative `e_B` sign and the `B=128` G2 magnitude are resolution-limited. Exp 41 SmolLM2 had `0` such first-step crossings, so the Exp 41 `e_B=0.719` vs Exp 42 `e_B=-0.076` comparison is not resolution-matched.
- **Verification:** standalone [`verify42.py`](verify42.py) and `pytest test_exp42.py`. After gated data, `test_exp42.py` changed the G4b Holm-p negative mutation from `1.0` to `0.0` because the observed Holm p is already `1.0`. See [HOW_TO_READ_RESULTS.md](HOW_TO_READ_RESULTS.md).

## 1. Pilot (`cal_val` only, seed `42000`, `T_cap=131,072`, `B=32`, `none`)

Held-out `test` was not loaded. Step-0 `cal_nll = 2.347236`. Final `cal_nll`: `lr=3e-5 → 2.306678`, **`lr=1e-4 → 2.196367`**, `lr=3e-4 → 2.222399`. All three eligible. Frozen rule selects **`lr_star = 1e-4`**. Gated schedule: `lr(8)=5e-5`, `lr(32)=1e-4`, `lr(128)=2e-4`.

## 2. Pre-registered gated verdicts (`60/60` runs, `0/60` censored, `17/60` zero-interval crossings)

**Split / metric:** `128` packed `256`-token MMLU `test` chunks (`32,640` next-token NLL predictions/checkpoint from `14,015` post-dedup items; packing seed `42000`; `0` SHA-256 overlap). This is next-token NLL, not multiple-choice accuracy. `Delta_star = 0.055` nats below step-0 `test_nll = 2.3521`. Uncertainty: `20,000`-draw 5-seed block bootstrap 95% CIs (`rng_seed=42155`). Holm–Bonferroni `m=4` on `{G1, G2, G4a, G4b}`. G3 is secondary.

| Gate (Holm `m=4` unless noted) | Result (`n=5` seeds, `60/60` runs) | Verdict |
|---|---|---|
| **G1** step-floor `e_B(α=1) > 0.20` | **`-0.076 [-0.097, -0.044]`** (OLS identical; `5/5` seeds negative: `[-0.013, -0.077, -0.090, -0.104, -0.094]`; `p_Holm=1.0000`) | **`NOT_ESTABLISHED`** |
| **G2** masked `0 < e_α(B=128) < 0.80` | **`0.184 [0.150, 0.218]`** (`p_Holm=0.0002`) | **`SUPPORTED`** |
| **G4a** `B∈{8,32}→128` masked cut vs batch-blind `≥ 25%` | **`-140.0% [-163.6%, -119.8%]`** (log-RMSE `0.4106 → 0.9856`; `p_Holm=1.0000`) | **`NOT_ESTABLISHED`** |
| **G4b** headline cut vs unrestricted 2D power law `≥ 15%` | **`-103.6% [-134.5%, -78.1%]`** (log-RMSE `0.4841 → 0.9856`; `5/5` seeds negative; `p_Holm=1.0000`) | **`NOT_ESTABLISHED`** |
| **G3** secondary `Δ_B(masked) ≥ 0.10` | **`+0.371 [0.296, 0.456]`** (`0.555 → 0.344 → 0.184`) | **`SUPPORTED`** (non-gating) |

**Mean tokens-to-threshold `T*` (`α=1`, `none`):** `B=8`: `27,850`; `B=32`: `20,911`; `B=128`: `22,459`. The `B=8 → B=32` drop is resolved at the `32,768`-token checkpoint grid. The pre-registered `e_B=-0.076` uses all three batches, including `B=128` first-step interpolations, so a negative `e_B` is **not** by itself evidence that the step floor reversed. Eq. (1) still loses G4a and G4b on the frozen crossing rule.

**Historical control (not a gate):** Exp 41 SmolLM2-360M fixed `lr=1e-4` G4b `−149.6% [−502.2%, −18.6%]`. Exp 42 batch-scaled G4b is `−103.6% [−134.5%, −78.1%]`. The 2D power law still wins; the G4b loss is **not** rescued.

**Sensitivity (all `0/60` censored; G2 and secondary G3 remain `SUPPORTED`; G1/G4a/G4b remain `NOT_ESTABLISHED`):** `Δ=0.050`: `e_B=-0.058`, G4b `-88.7%`; `Δ=0.055`: `e_B=-0.076`, G4b `-103.6%`; `Δ=0.060`: `e_B=-0.095`, G4b `-124.5%`. Linear-in-tokens crossing yields the same `1/4` co-primary verdict (`G2` only). Interpolation `B∈{8,128}→32` masked: `-107.8%` vs batch-blind / `-107.1%` vs 2D power law.

## 3. Scientific takeaway

Pre-registered McCandlish-style `sqrt(B)` learning-rate scaling on SmolLM2-360M MMLU **does not repair** Exp 41 G4b (`-103.6%`) or G4a (`-140.0%`). Pre-registered G1 `e_B=-0.076` is `NOT_ESTABLISHED`. Because `17/20` `B=128` runs cross `Δ*` inside the first optimizer step, that negative `e_B` is checkpoint-resolution limited and is not a resolution-matched reversal of Exp 41's fixed-LR `e_B=0.719`. Masked share elasticity remains the pre-registered G2 `SUPPORTED` gate (`0.184`), with the same `B=128` resolution caveat. Equal-prominence conclusion: the remaining real-LLM G4b boundary is **not** removed by this one pre-registered square-root LR schedule on this one model.

![Experiment 42 batch-scaled LR masked elasticity](exp42_g4b_batch_scaled_lr.png)

**TLDR-end:** [the-difficulty-confound: Exp 42] `60/60` pre-registered SmolLM2-360M MMLU runs (`PREREG.md` `961f1350`, `lr_star=1e-4`, `0/60` censored) leave headline G4b `NOT_ESTABLISHED` at `-103.6% [-134.5%, -78.1%]` vs the 2D power law; batch-scaled LR flips `e_B` to `-0.076 [-0.097, -0.044]` and G4a to `-140.0%`, while G2 `0.184` stays `SUPPORTED`.
