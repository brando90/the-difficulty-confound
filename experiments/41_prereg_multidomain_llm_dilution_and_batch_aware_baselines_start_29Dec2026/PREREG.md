# Pre-Registration (`PREREG.md`): Experiment 41 — Cross-Domain (`MMLU`) Multi-Family Pretrained-LLM Step-Plus-Token Dilution & Pre-Registered Batch-Aware Baseline Comparison

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/PREREG.md>
**Date frozen:** 12-29-2026 (committed to `brando90/the-difficulty-confound` `main` strictly **before** any gated run loads or evaluates `heldout_test`).
**Compliance:** ICML 2027 Anti-p-Hacking Policy (Scientific Rigor 12; <https://blog.icml.cc/2026/12/28/introducing-protections-against-p-hacking-and-llm-based-p-hacking/>).

---

## 1. Study Design, Datasets, Exact Prompt Format, and Zero-Leakage Splits

- **Scientific question:** Does the step-plus-token mixture dilution law $T^\star(B, \alpha) = S_0 L B + T_1 / \alpha$ generalize beyond `GSM8K` math (`Exp 39`) to a disjoint 57-subject academic QA domain (`cais/mmlu`) and two additional pretrained LLM families (`Qwen/Qwen3-0.6B-Base` and `HuggingFaceTB/SmolLM2-360M`), and does it prospectively beat **both** a batch-blind null **and** an unrestricted **batch-aware 2D power-law** baseline ($\log T^\star = c + \beta_B \log B - e_\alpha \log \alpha$) on out-of-sample batch extrapolation ($B \in \{8, 32\} \to B = 128$)?
- **Exact text formatting (`fmt_mmlu` in `run41.py`):**
  ```text
  Question: <question.strip()>
  A. <choices[0].strip()>
  B. <choices[1].strip()>
  C. <choices[2].strip()>
  D. <choices[3].strip()>
  Answer: <A|B|C|D>
  ```
  Documents are tokenized without extra special tokens, separated by `eos_token_id`, and packed contiguously into fixed length `SEQ_LEN = 256` token sequences.
- **Disjoint splits (`SPLIT_SEED = 41000`, zero SHA-256 item overlap asserted in code):**
  - `train_tgt`: `25,000` deterministically sampled items from `cais/mmlu` (`all`, `auxiliary_train`) strictly filtered to `0` exact SHA-256 matches with `validation` or `test`.
  - `cal_val` (pilot ONLY): `cais/mmlu` (`all`, `validation`, `1,531` items -> `64` packed `256`-token chunks). Used exclusively by `--mode pilot` (`seed 41000`).
  - `heldout_test` (gated ONLY): `cais/mmlu` (`all`, `test`, `14,042` items filtered for zero overlap with `validation` -> `128` packed `256`-token chunks = `32,640` next-token predictions/checkpoint). Never loaded or evaluated during `--mode pilot`, and never consulted for early stopping during `--mode gated`.
  - `train_dist` (`text` distractor): `Salesforce/wikitext` (`wikitext-2-raw-v1`, `train`, lines with `len(strip) > 40`, packed to `SEQ_LEN = 256`).
- **Evaluation metric:** Exact packed next-token cross-entropy loss (`test_nll`, natural-log nats/token, lower is better) evaluated in `torch.no_grad()` + `bf16` autocast (no generative decoding; deterministic forward pass over the `128` fixed `heldout_test` chunks).

---

## 2. Models, Optimizer, Locked Pilot Calibration (`cal_val` Only), and Gated Grid (`210` Runs)

- **Shared optimizer & precision:** Full fine-tuning (`bf16` weights + autocast, no gradient checkpointing), AdamW ($\beta = (0.9, 0.95)$, weight decay `0.0`, gradient clip `1.0`), constant learning rate, `T_cap = 524,288` tokens (`zero` early stopping), exact masked-distractor normalization `loss_sum / (B * (L - 1))` with non-target labels set to `-100`.
- **Step-aligned checkpoint schedule:** `[0, 2048, 4096, 8192, 16384, 32768, 65536, 98304, 131072, 196608, 262144, 393216, 524288]` filtered to exact multiples of `B * 256`.
- **Locked calibration from `seed 41000` `cal_val`-only pilot (strictly excluded from gated runs):**
  1. **`qwen3_06b` (`Qwen/Qwen3-0.6B-Base`, `596M` params, Qwen3 GQA + QK-Norm):** Pilot on `cal_val` (`NLL(0) = 2.3689`) tested `lr ∈ {1e-5, 3e-5, 1e-4}`; `3e-5` and `1e-4` overfit/diverged (`2.27–2.61`), while `lr = 1e-5` dropped smoothly across all 4 pilot arms (`B=8 none -> 2.2521`, `B=128 none -> 2.2438`, `B=128 masked 0.125 -> 2.2669`, `B=128 text 0.125 -> 2.3066`).
     - **Locked settings (`qwen3_06b`):** `lr = 1e-5`, `micro_batch = 16`, fresh gated seeds `{41101, 41102, 41103, 41104, 41105}`, target NLL drop **`Delta_star = 0.050` nats** below deterministic step-0 `test_nll(0)` (i.e., `test_nll <= test_nll(0) - 0.050`), pre-registered 3-point sensitivity band **`{0.045, 0.050, 0.055}` nats**.
  2. **`smollm2_360m` (`HuggingFaceTB/SmolLM2-360M`, `362M` params, Llama/SmolLM2 architecture):** Pilot on `cal_val` (`NLL(0) = 2.3563`) tested `lr ∈ {1e-5, 3e-5, 1e-4}`; `lr = 1e-4` achieved clean, wide-margin learning across all 4 pilot arms (`B=8 none -> 2.2145`, `B=128 none -> 2.2002`, `B=128 masked 0.125 -> 2.2122`, `B=128 text 0.125 -> 2.2893`).
     - **Locked settings (`smollm2_360m`):** `lr = 1e-4`, `micro_batch = 32`, fresh gated seeds `{41401, 41402, 41403, 41404, 41405}`, target NLL drop **`Delta_star = 0.055` nats** below deterministic step-0 `test_nll(0)` (`test_nll <= test_nll(0) - 0.055`), pre-registered 3-point sensitivity band **`{0.050, 0.055, 0.060}` nats**.
- **Gated grid (`105` runs per model = `210` total gated runs):** `5` fresh seeds × `B ∈ {8, 32, 128}` × `7` `(arm, alpha)` cells: `(none, 1.0)`, `(masked, 0.50/0.25/0.125)`, `(text, 0.50/0.25/0.125)`. Exact integer $k_{\text{tgt}} = B \cdot \alpha \ge 1$ in every cell.

---

## 3. Locked Statistical Estimators, Exact Log-Token Crossing Rule, and Multiple-Comparison Correction

- **Exact crossing rule (eliminating Exp 39's protocol/code mismatch):** For each run, let $D(T) = \text{test\_nll}(0) - \text{test\_nll}(T)$ and threshold $\Delta^\star$. `first_crossing_loglinear` finds the first checkpoint $i \ge 1$ with $D(T_i) \ge \Delta^\star$:
  - If $T_{i-1} > 0$, interpolate linearly in $\log T$: $\log T^\star = \log T_{i-1} + \frac{\Delta^\star - D(T_{i-1})}{D(T_i) - D(T_{i-1})} (\log T_i - \log T_{i-1})$.
  - If $T_{i-1} = 0$ (boundary crossing before first positive checkpoint $T_1$), interpolate linearly in tokens $T^\star = \max(T_1 \cdot \Delta^\star / D(T_1), 1)$ before taking $\log T^\star$ and flag `used_zero_interval = 1`.
  - If $\max_i D(T_i) < \Delta^\star$, right-censor at $\log T_{\text{cap}}$ with `cens = 1`.
  - Linear-in-tokens crossing (`first_crossing_linear`) is reported alongside as a pre-registered sensitivity check for direct comparability with Experiment 39.
- **Estimators & uncertainty:** Right-censored Gaussian Tobit MLE for all slopes $e_B(\alpha=1)$ and $e_\alpha(\text{arm}, B)$ (with OLS sensitivity). Uncertainty uses `20,000`-draw 5-seed block bootstrap (`126` distinct seed multisets; `rng_seed = 41150` for `qwen3_06b`, `41455` for `smollm2_360m`).
- **Pre-registered primary gates (`m = 6` gates per model, evaluated independently per family; `SUPPORTED` requires ALL criteria including Holm-Bonferroni step-down adjusted one-sided bootstrap $p_{\text{Holm}} < 0.05$ across the 6 primary gates per model, computed with Phipson-Smyth $(1 + \#\text{violations})/(1 + B_{\text{boot}})$):**
  - **G1 (Step-floor batch scaling at $\alpha=1$):** Tobit $e_B(\alpha=1) > 0.20$, 95% CI lower bound $> 0$, positive in `5/5` seeds, $p_{\text{Holm}} < 0.05$ (null $e_B \le 0$).
  - **G2 (Large-batch masked sub-linearity at $B=128$):** Tobit $0 < e_\alpha(\text{masked}, B=128) < 0.80$, 95% CI strictly inside $(0, 0.85)$, $p_{\text{Holm}} < 0.05$ (null $e_\alpha \le 0$ or $e_\alpha \ge 0.85$).
  - **G3 (Small-batch amplification on `masked`):** $\Delta_B(\text{masked}) = e_\alpha(\text{masked}, B=8) - e_\alpha(\text{masked}, B=128) \ge 0.10$, 95% CI lower bound $> 0$, $p_{\text{Holm}} < 0.05$ (null $\Delta_B \le 0$).
  - **G4a (Out-of-sample batch extrapolation vs. batch-blind null, `B ∈ {8, 32} -> held-out B = 128`, `masked`):** Eq. (1) cuts held-out $B=128$ log-RMSE by $\ge 25\%$ vs. $T^\star = T_0 + T_1/\alpha$, 95% CI lower bound $> 0$, positive in `5/5` seeds, $p_{\text{Holm}} < 0.05$.
  - **G4b (Pre-registered head-to-head vs. unrestricted batch-aware 2D power law, `B ∈ {8, 32} -> held-out B = 128`, `masked`):** Eq. (1) cuts held-out $B=128$ log-RMSE by $\ge 15\%$ vs. unrestricted $\log T^\star = c + \beta_B \log B - e_\alpha \log \alpha$ fitted on the exact same uncensored training runs, 95% CI lower bound $> 0$, positive in `5/5` seeds, $p_{\text{Holm}} < 0.05$.
  - **G5 (Active cross-domain interference separation):** Paired mean $\bar{e}_\alpha(\text{text}) - \bar{e}_\alpha(\text{masked}) > 0.05$ averaged across $B \in \{8, 32, 128\}$, 95% CI lower bound $> 0$, $p_{\text{Holm}} < 0.05$.
- **Pre-registered secondary checks (non-gating, reported in full):** Two-batch anchor interpolation $B \in \{8, 128\} \to B = 32$ vs. both batch-blind and 2D power-law baselines; `WikiText` $B \in \{8, 32\} \to 128$ extrapolation vs. both baselines; 3-point $\Delta$ sensitivity band; and linear-in-tokens crossing sensitivity.

---

## 4. Ready-to-Paste Anonymous OSF / AsPredicted Pre-Registration Draft & ICML 2027 Form Answer

- **ICML 2027 Submission Form — Anti-p-Hacking Question:**
  - *Question:* Does the paper include statistical analyses or hypothesis tests relying on newly collected data (human data, LLM-generated annotations/judge scores, or synthetic/simulated data)?
  - *Accurate answer:* **Yes** (the paper includes controlled synthetic/simulated neural-network studies in Tracks A–B and newly executed pretrained-LLM training/evaluation trajectories in Track D; it does **not** collect new human subject ratings or LLM-judge scores). Every prospective study freezes its protocol, zero-overlap splits, functional forms, and numerical pass/fail gates in git prior to reading held-out test outcomes (including `Exp 41/PREREG.md` with Holm-Bonferroni correction), and all `NOT_ESTABLISHED` / `NOT_SUPPORTED` gates and exploratory follow-ups are reported with equal prominence.
- **Anonymous OSF / AsPredicted Paste Block (ready for public anonymous link deposit):**
  > **Title:** Cross-Domain Multi-Family Pretrained-LLM Validation of the Step-Plus-Token Mixture Dilution Law Against Batch-Aware Power-Law Baselines
  > **Data:** `cais/mmlu` (`all` 57 subjects: `25,000` deduplicated `auxiliary_train` items; `validation` pilot-only; `128` packed 256-token `test` chunks held out strictly for gated runs) + `Salesforce/wikitext` (`wikitext-2-raw-v1` `train`) distractors.
  > **Models & Hyperparameters:** `Qwen/Qwen3-0.6B-Base` (`lr=1e-5`, `Delta*=0.050` nats, seeds `41101..41105`) and `HuggingFaceTB/SmolLM2-360M` (`lr=1e-4`, `Delta*=0.055` nats, seeds `41401..41405`), AdamW `(0.9, 0.95)`, `bf16`, `T_cap=524,288` tokens, zero early stopping, `B ∈ {8, 32, 128}` × `7` arms (`210` runs).
  > **Primary Analyses & Correction:** Exact log-linear crossing $T^\star$ at `test_nll(0) - test_nll(T) >= Delta*`, right-censored Gaussian Tobit MLE, `20,000`-draw 5-seed block bootstrap 95% CIs, and Holm-Bonferroni step-down adjusted one-sided Phipson-Smyth bootstrap p-values (`p_Holm < 0.05`) across `6` pre-registered gates per model (`G1` step-floor `e_B > 0.20`, `G2` masked `0 < e_alpha(B=128) < 0.80`, `G3` small-batch amplification `Delta_B >= 0.10`, `G4a` `B∈{8,32}->128` log-RMSE cut `>= 25%` vs. batch-blind null, `G4b` `>= 15%` cut vs. unrestricted batch-aware 2D power law, `G5` `text - masked > 0.05`). All `NOT_ESTABLISHED` gates will be reported with equal prominence.
