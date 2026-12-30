# Pre-Registration (`PREREG.md`): Experiment 42 — Batch-Scaled Learning-Rate Follow-Up of Exp 41 G4b on SmolLM2-360M MMLU

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/PREREG.md>
**Date frozen:** 12-30-2026 (committed to `brando90/the-difficulty-confound` `main` strictly **before** any Exp 42 pilot or gated run loads or evaluates `heldout_test`, and before any Exp 42 `cal_val` score is read).
**Compliance:** ICML 2027 Anti-p-Hacking Policy (Scientific Rigor 12; <https://blog.icml.cc/2026/12/28/introducing-protections-against-p-hacking-and-llm-based-p-hacking/>).

---

## 1. Scientific Question, Historical Control, and Why This Follow-Up Exists

- **Question:** Exp 41 pre-registered G4b (`B ∈ {8, 32} → held-out B = 128`, masked) failed on `HuggingFaceTB/SmolLM2-360M` under **fixed** AdamW learning rate `1e-4`: the step-plus-token law lost to an unrestricted 3-parameter batch-aware 2D power law (`−149.6% [−502.2%, −18.6%]`, `NOT_ESTABLISHED`; freeze `eb8a48ed`, results `b37bb1b8`). Does the same G4b comparison become `SUPPORTED` when learning rate is **batch-scaled** as `lr(B) = lr_star * sqrt(B / 32)` (McCandlish-style square-root scaling around the `B = 32` anchor), holding the MMLU next-token NLL protocol otherwise matched?
- **Historical control (not re-gated):** Exp 41 SmolLM2-360M fixed-LR G4b `−149.6% [−502.2%, −18.6%]`. Exp 42 does **not** reuse Exp 41 seeds `{41401..41405}` or the Exp 41 pilot seed `41000`.
- **This experiment tests the project goal** by asking whether the remaining real-LLM G4b boundary is an optimizer-regime artifact of fixed LR rather than a failure of the step-plus-token dilution law.

---

## 2. Datasets, Exact Prompt Format, Splits, and Metric

- **Exact text formatting (`fmt_mmlu` in `run42.py`), identical to Exp 41:**
  ```text
  Question: <question.strip()>
  A. <choices[0].strip()>
  B. <choices[1].strip()>
  C. <choices[2].strip()>
  D. <choices[3].strip()>
  Answer: <A|B|C|D>
  ```
  Documents are tokenized without extra special tokens, separated by `eos_token_id`, and packed into `SEQ_LEN = 256`.
- **Disjoint splits (`SPLIT_SEED = 42000`, zero SHA-256 item overlap asserted in code):**
  - `train_tgt`: `25,000` deterministically sampled items from `cais/mmlu` (`all`, `auxiliary_train`) with `0` exact SHA-256 matches to `validation` or `test`.
  - `cal_val` (pilot ONLY): `cais/mmlu` (`all`, `validation`, packed to `64` chunks). Used exclusively by `--mode pilot` (`seed 42000`). Never used for gated scoring.
  - `heldout_test` (gated ONLY): `cais/mmlu` (`all`, `test`) filtered for zero overlap with `validation`, packed to `128` chunks = `32,640` next-token predictions/checkpoint. Never loaded during `--mode pilot`. Never used for early stopping.
  - `train_dist` (`masked` distractor tokens only; labels set to `-100`): `Salesforce/wikitext` (`wikitext-2-raw-v1`, `train`, `len(strip) > 40`).
- **Metric:** packed next-token cross-entropy (`test_nll` / `cal_nll`, nats/token, lower is better), `torch.no_grad()` + `bf16` autocast, deterministic forward pass. This is **not** MMLU multiple-choice accuracy.
- **Disclosure:** Exp 42 uses a fresh packing seed (`42000`) relative to Exp 41 (`41000`), so held-out chunks are a new packing of the official MMLU `test` items. Official MMLU `test` items themselves were already scored in Exp 41 under a different optimizer regime; this is a pre-registered follow-up on the same public test split, not a new unseen benchmark.

---

## 3. Model, Optimizer, Locked Pilot Rule, and Gated Grid (`60` Runs)

- **Model:** `HuggingFaceTB/SmolLM2-360M` only (`362M`).
- **Optimizer:** full fine-tuning, `bf16` weights + autocast, AdamW `β = (0.9, 0.95)`, weight decay `0.0`, gradient clip `1.0`, constant LR within a run, `T_cap = 524,288` gated tokens, **zero** early stopping. Masked-distractor normalization `loss_sum / (B * (L - 1))`. Gradient checkpointing and `micro_batch = 4` are allowed solely for 16 GB GPU memory; they do not change the mathematical objective.
- **Checkpoint schedule:** `[0, 2048, 4096, 8192, 16384, 32768, 65536, 98304, 131072, 196608, 262144, 393216, 524288]` filtered to exact multiples of `B * 256`.
- **Pilot (strictly `cal_val`, seed `42000`, never gated seeds, never `heldout_test`):**
  1. Run `B = 32`, `arm = none`, `α = 1.0`, `T_cap_pilot = 131,072` at each `lr ∈ {3e-5, 1e-4, 3e-4}`.
  2. A candidate is **eligible** iff final `cal_nll` is finite and strictly below step-0 `cal_nll`.
  3. **`lr_star`** = eligible candidate with the lowest final `cal_nll`; ties broken toward the **smaller** LR.
  4. If no candidate is eligible, gated runs are **aborted** and G4b is `NOT_ESTABLISHED` (pilot failure). No post-hoc LR substitution.
  5. Pilot CSVs are archived under `pilot_raw/` and excluded from every gated estimator.
- **Locked gated LR schedule (after `lr_star` is written to `pilot_raw/lr_star.json`):**
  - `lr(B) = lr_star * sqrt(B / 32)`
  - therefore `lr(8) = lr_star / 2`, `lr(32) = lr_star`, `lr(128) = 2 * lr_star`.
- **Inherited threshold (comparability with Exp 41 SmolLM2, not re-tuned on Exp 42 held-out scores):** `Delta_star = 0.055` nats below deterministic step-0 `test_nll(0)`; sensitivity band `{0.050, 0.055, 0.060}`.
- **Gated seeds:** `{42101, 42102, 42103, 42104, 42105}`. Pilot seed `42000` is forbidden in gated runs.
- **Gated grid (`60` runs):** `5` seeds × `B ∈ {8, 32, 128}` × `4` cells: `(none, 1.0)`, `(masked, 0.50)`, `(masked, 0.25)`, `(masked, 0.125)`. Exact integer `k_tgt = B * α ≥ 1`. No WikiText `text` arm (G5 is out of scope).

---

## 4. Locked Estimators, Crossing Rule, and Gates

- **Exact log-linear crossing:** identical to Exp 41 `first_crossing_loglinear` at `D(T) = test_nll(0) − test_nll(T) ≥ Delta_star`. Linear-in-tokens crossing is a pre-registered sensitivity check.
- **Estimators:** right-censored Gaussian Tobit MLE (OLS sensitivity); `20,000`-draw 5-seed block bootstrap (`rng_seed = 42155`).
- **Censoring abort:** if `> 12/60` gated runs are right-censored at `Delta_star = 0.055`, primary G4b is `NOT_ESTABLISHED` regardless of RMSE.
- **Co-primary gates (Holm–Bonferroni `m = 4`, one-sided Phipson–Smyth `(1 + n_violations)/(1 + 20000)`, `SUPPORTED` requires every listed criterion):**
  - **G1:** Tobit `e_B(α=1) > 0.20`, 95% CI lower bound `> 0`, positive in `5/5` seeds, `p_Holm < 0.05` (null `e_B ≤ 0`).
  - **G2:** Tobit `0 < e_α(masked, B=128) < 0.80`, 95% CI strictly inside `(0, 0.85)`, `p_Holm < 0.05`.
  - **G4a:** Eq. (1) cuts held-out `B=128` masked log-RMSE by `≥ 25%` vs batch-blind `T* = T0 + T1/α`, CI lower bound `> 0`, positive in `5/5` seeds, `p_Holm < 0.05`.
  - **G4b (headline):** Eq. (1) cuts held-out `B=128` masked log-RMSE by `≥ 15%` vs unrestricted `log T* = c + β_B log B − e_α log α` fit on the same uncensored training runs, CI lower bound `> 0`, positive in `5/5` seeds, `p_Holm < 0.05`.
- **Secondary (non-gating, reported in full):** G3 `Δ_B(masked) = e_α(B=8) − e_α(B=128)`; `B ∈ {8, 128} → 32` interpolation; 3-point `Delta` band; linear-in-tokens crossing; comparison of the G4b point estimate against the Exp 41 fixed-LR historical control `−149.6%`.
- **No post-hoc addenda.** Changing `lr_star` rule, seeds, `Delta_star`, Holm family, or G4b threshold after any gated `heldout_test` score is read is forbidden.

---

## 5. ICML 2027 Form Answer and Anonymous OSF / AsPredicted Paste Block

- **ICML 2027 Submission Form — Anti-p-Hacking Question:**
  - *Question:* Does the paper include statistical analyses or hypothesis tests relying on newly collected data (human data, LLM-generated annotations/judge scores, or synthetic/simulated data)?
  - *Accurate answer:* **Yes** (controlled synthetic/simulated neural-network studies in Tracks A–B and newly executed pretrained-LLM training/evaluation trajectories in Track D, including this Exp 42 follow-up; the paper does **not** collect new human subject ratings or LLM-judge scores). Every prospective study freezes protocol, splits, functional forms, and numerical gates in git prior to reading held-out test outcomes (`Exp 41/PREREG.md` at `eb8a48ed`; `Exp 42/PREREG.md` before any Exp 42 gated score). All `NOT_ESTABLISHED` / `NOT_SUPPORTED` gates are reported with equal prominence.
- **Anonymous OSF / AsPredicted Paste Block:**
  > **Title:** Batch-Scaled Learning-Rate Follow-Up of the Pre-Registered MMLU G4b Comparison on SmolLM2-360M
  > **Data:** `cais/mmlu` (`all`; `25,000` deduplicated `auxiliary_train` items; `validation` pilot-only; `128` packed 256-token `test` chunks held out for gated runs) + `Salesforce/wikitext` masked distractors. Packing seed `42000`.
  > **Model & schedule:** `HuggingFaceTB/SmolLM2-360M`, AdamW `(0.9, 0.95)`, `bf16`, gated `T_cap=524,288`, zero early stopping. Pilot seed `42000` selects `lr_star` on `cal_val` from `{3e-5, 1e-4, 3e-4}` at `B=32`, `none`, `T_cap=131,072`. Gated `lr(B)=lr_star*sqrt(B/32)`, seeds `42101..42105`, `60` runs, `Delta*=0.055` nats.
  > **Primary analyses:** exact log-linear crossing, Tobit MLE, `20,000`-draw 5-seed block bootstrap, Holm–Bonferroni `m=4` (`G1`, `G2`, `G4a`, headline `G4b` `≥ 15%` held-out `B=128` masked log-RMSE cut vs unrestricted 2D power law). Historical Exp 41 fixed-LR SmolLM2 G4b `−149.6%` is a control, not a gate. All `NOT_ESTABLISHED` outcomes will be reported with equal prominence.
