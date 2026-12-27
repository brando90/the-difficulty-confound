# Protocol: Experiment 39 — Pre-Registered Multi-Family 3B Pretrained-LLM Step-Plus-Token Dilution Test

- **Date:** 12-27-2026
- **Study Type:** Pre-registered prospective empirical study (frozen and committed to `origin/main` BEFORE any gated seed runs).

## 1. Zero-Leakage Split & Cache Fingerprint Design
- **Source datasets:** `openai/gsm8k` (`main`: `train` 7,473 items, `test` 1,319 items) and `wikitext` (`wikitext-2-raw-v1`, `train`, lines with `len(strip) > 40`).
- **Disjoint official test halves (`SPLIT_SEED = 39000`):** Official GSM8K `test` (`1,319` items) is deterministically permuted (`np.random.default_rng(39000)`) into:
  - `cal_test`: first `659` items -> `64` packed chunks (`SEQ_LEN = 256`). Used **exclusively** by the `seed 39000` pilot (`--mode pilot`).
  - `heldout_test`: remaining `660` items -> `64` packed chunks (`SEQ_LEN = 256`). **Never loaded or evaluated during `--mode pilot`**, and **never consulted for early stopping** during `--mode gated` (every gated run executes cleanly to `T_cap = 524,288` tokens).
- **Cryptographic leakage guards:** `prepare_data` asserts zero SHA-256 item-string overlap across `(train_tgt, cal_test, heldout_test)` and embeds a SHA-256 fingerprint over `(model_id, vocab_size, split_seed, train_sha256, cal_sha256, heldout_sha256)` in both `packed_<tag>_L256.npz` and `data_meta_<tag>.json`, refusing stale cache reuse.

## 2. Calibration Pilot Disclosure (`seed 39000`, `cal_test` ONLY, strictly excluded from gated runs)
Executed on SNAP `skampere2` NVIDIA H200 GPU 5 (`MICRO_BATCH = 8`, `bf16`, AdamW $\beta=(0.9, 0.95)$, weight decay `0.0`, grad clip `1.0`, no gradient checkpointing):
1. **`ibm-granite/granite-3b-code-base` (`granite3b`, `3.3B`, peak `37.1 GB` VRAM):** At `lr = 2e-5`, `cal_test` NLL drops smoothly and monotonically from `1.3867` across all 4 pilot arms: `B=8 none` crosses `1.22` at `~15K` tokens (`1.2136` at `16K`), `B=128 none` at `~94K` (`1.2188` at `96K`), `B=128 masked α=0.125` at `~118K` (`1.2140` at `128K`), and `B=128 text α=0.125` at `~203K` (`1.2129` at `256K`), all well inside `T_cap = 524,288` tokens (`47–71s` per `1M` run; `~25–45s` per `524K` run).
   - **Locked settings (`granite3b`):** `lr = 2e-5`, `T_cap = 524,288`, **`eps_star = 1.22` nats**, pre-registered sensitivity band `{1.20, 1.22, 1.24}` nats.
2. **`Qwen/Qwen2.5-3B` (`qwen3b`, `3.09B`, peak `37.4 GB` VRAM):** At `lr = 2e-5`, `cal_test` oscillated (`1.461 -> 1.325 -> 1.475`); at `lr = 5e-6`, `cal_test` drops smoothly and monotonically from `1.4610` across all 4 pilot arms: `B=8 none` crosses `1.41` at `~11K` (`1.3867` at `16K`), `B=128 none` at `~53K` (`1.4024` at `64K`), `B=128 masked α=0.125` at `~59K` (`1.4064` at `64K`), and `B=128 text α=0.125` at `~118K` (`1.4069` at `128K`), all well inside `T_cap = 524,288` tokens (`24–44s` per `524K` run).
   - **Locked settings (`qwen3b`):** `lr = 5e-6`, `T_cap = 524,288`, **`eps_star = 1.41` nats**, pre-registered sensitivity band `{1.40, 1.41, 1.42}` nats.
3. **`Qwen/Qwen2.5-0.5B` (`qwen05b`, excluded prior to freeze):** Oscillated at `lr = 2e-5` (`1.559 -> 1.753`) and moved negligibly on `B=128 masked α=0.125` at `lr = 5e-6` (`1.559 -> 1.552`) on `cal_test`. Excluded before freeze; `Qwen2.5-0.5B` is already reported in Experiment 38 (`63` runs).

## 3. Locked Gated Grid (`210` Total Runs = `105` per 3B Model Family)
- **`qwen3b` (`Qwen/Qwen2.5-3B`):** `5` fresh seeds `{39101, 39102, 39103, 39104, 39105}` × `B ∈ {8, 32, 128}` × `7` arms = `105` runs (`lr = 5e-6`, `T_cap = 524,288`, `eps_star = 1.41` nats).
- **`granite3b` (`ibm-granite/granite-3b-code-base`):** `5` fresh seeds `{39401, 39402, 39403, 39404, 39405}` × `B ∈ {8, 32, 128}` × `7` arms = `105` runs (`lr = 2e-5`, `T_cap = 524,288`, `eps_star = 1.22` nats).
- **7 `(arm, alpha)` cells per `(seed, B)`:** `(none, 1.0)`, `(masked, 0.50/0.25/0.125)` (non-target labels `-100` with exact `1/(B*(L-1))` normalization), `(text, 0.50/0.25/0.125)` (WikiText). Note $B \cdot \alpha$ is an exact integer in every cell (`>= 1`).
- **Deduplicated step-aligned checkpoints (`T_cap = 524,288`):** `[0, 16384, 32768, 65536, 98304, 131072, 196608, 262144, 393216, 524288]` (filtered to exact multiples of `B * 256`).

## 4. Statistical Estimators & Pre-Registered Pass/Fail Gates (Evaluated Independently Per Model)
- **Tokens-to-threshold $T^\star$:** First log-linear interpolated token count where `heldout_test` `test_nll <= eps_star` (right-censored at `T_cap = 524,288` if `min(test_nll) > eps_star`).
- **Censoring-aware estimation:** Primary slopes $e_B(\alpha=1)$ and $e_\alpha(\text{arm}, B)$ are estimated by **right-censored Gaussian Tobit MLE** on $\log T^\star$ (never silently cap-imputing censored runs as exact crossings; OLS reported alongside as sensitivity). Uncertainty uses **20,000-draw 5-seed block bootstrap** (`126` distinct unordered seed compositions) 95% CIs.
- **Five pre-registered gates per model (`SUPPORTED` requires all conditions; otherwise `NOT_ESTABLISHED` / `NOT_SUPPORTED`, reported with equal prominence):**
  - **G1 (Step-floor batch scaling at $\alpha=1$):** Tobit $e_B(\alpha=1) > 0.20$, 95% CI lower bound $> 0$, positive in all `5/5` seeds.
  - **G2 (Masked distractor sub-linearity at $B=128$):** Tobit $0 < e_\alpha(\text{masked}, B{=}128) < 0.80$, 95% CI strictly inside $(0, 0.85)$.
  - **G3 (Small-batch amplification on `masked`):** $\Delta_B(\text{masked}) = e_\alpha(\text{masked}, B{=}8) - e_\alpha(\text{masked}, B{=}128) \ge 0.10$, 95% CI lower bound $> 0$.
  - **G4 (Out-of-sample batch extrapolation `B ∈ {8, 32} -> held-out B = 128` on `masked`):** Fitting $T^\star(B,\alpha) = S_0 L B + T_1/\alpha$ strictly on `B ∈ {8, 32}` (uncensored runs) cuts held-out `B = 128` log-RMSE by `>= 25%` over the batch-blind null $T^\star = T_0 + T_1/\alpha$, with 95% CI lower bound $> 0$ and positive in all `5/5` seeds (also report vs. pure token null $T_1/\alpha$ and two-batch interpolation `B ∈ {8, 128} -> B = 32`).
  - **G5 (Active cross-domain interference separation):** Paired mean difference $\bar{e}_\alpha(\text{text}) - \bar{e}_\alpha(\text{masked}) > 0.05$ averaged across $B \in \{8, 32, 128\}$, with 95% CI lower bound $> 0$ (plus transparently report `e_alpha(text)` across the pre-registered threshold-sensitivity band).
- **Standalone verification:** `verify39.py` (no imports from `analyze39.py`) independently verifies item-hash disjointness, full-trajectory censoring counts, Tobit/OLS slopes, held-out `B=128` extrapolation RMSE cuts, and bootstrap CIs to `1e-9`.
