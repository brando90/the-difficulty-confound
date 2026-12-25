# Protocol: Experiment 38 — Real-Pretrained-LLM Validation of the Step-Plus-Token Dilution Law (`Qwen2.5-0.5B`)

- **Date:** 12-25-2026
- **Study Type:** Pre-registered prospective empirical study (frozen before any gated seed runs).

## 1. Calibration Pilot Disclosure (`seed 38000`, strictly excluded from gated runs)
Five pilot runs (`seed 38000`, `T_cap = 524,288` tokens, `seq_len = 256`, `micro_batch = 2`, `bf16`, gradient checkpointing, AdamW $\beta=(0.9, 0.95)$, weight decay `0.0`, grad clip `1.0`) ran on `mercury2` RTX A4000 GPU 0 (`peak VRAM = 12,607 MiB / 16,376 MiB`):
- `lr = 2e-5` outperformed `lr = 5e-5` on `val_nll` (`0.6460 / 0.6372` vs. `0.9165 / 0.7182` nats at `524K` tokens).
- At `lr = 2e-5`, `val_nll` dropped from `0.9747` (base) to `0.6460` (`B=8, alpha=1`), `0.6372` (`B=64, alpha=1`), and `0.6760` (`B=64, alpha=0.125 masked`), crossing **`eps_star = 0.70` nats** cleanly in the interior of `[16K, 524K]` tokens.
- Accordingly, we lock **`lr = 2e-5`**, **`eps_star = 0.70` nats**, **`T_cap = 524,288` tokens**, and early stopping only after `max(val_nll, test_nll) < 0.68` nats (strictly below `eps_star`, zero effect on $T^\star(0.70)$).

## 2. Locked Experimental Design (63 Gated Runs)
- **Model:** `Qwen/Qwen2.5-0.5B` (494M parameters, Apache-2.0), full fine-tuning in `bf16` with gradient checkpointing.
- **Leak-free splits (`seq_len = 256` packed chunks, zero overlap):**
  - `train_target`: `openai/gsm8k` `train[0:6473]` (`Question: ...\nAnswer: ...`).
  - `val_target`: `openai/gsm8k` `train[6473:7473]` (`128` fixed chunks = `32,768` tokens).
  - `test_target`: official `openai/gsm8k` `test` (`1,319` items -> `128` fixed chunks = `32,768` tokens).
  - `train_dist`: `wikitext` (`wikitext-2-raw-v1` `train` split, unrelated non-math prose).
- **Grid:**
  - **3 fresh seeds:** `38101, 38202, 38303` (disjoint from pilot seed `38000`).
  - **3 batch sizes:** $B \in \{8, 32, 64\}$ sequences/step (`2,048`, `8,192`, `16,384` tokens/step via exact gradient accumulation `B // 2`).
  - **7 `(arm, alpha)` cells:** `(none, 1.0)`, `(text, 0.50)`, `(text, 0.25)`, `(text, 0.125)`, `(masked, 0.50)`, `(masked, 0.25)`, `(masked, 0.125)`. Note $B \cdot \alpha$ is an exact integer in every cell, and `masked` sets distractor labels to `-100` while preserving exact $1/(B(L-1))$ normalization.
- **Tokens-to-threshold $T^\star$:** First log-linear interpolated token count where `test_nll <= 0.70` nats (right-censored at `T_cap = 524,288` if never reached; censoring disclosed transparently).

## 3. Pre-Registered Pass/Fail Gates (20,000-Draw 3-Seed Block Bootstrap 95% CIs)
- **G1 (Step-floor batch scaling at $\alpha = 1$):** OLS/Tobit slope $e_B(\alpha=1) = \frac{\partial \log T^\star}{\partial \log B} > 0.20$, 95% CI lower bound $> 0$, positive in all 3 seeds.
- **G2 (Masked distractor sub-linearity at $B=64$):** Zero-gradient masked distractors yield $0 < e_\alpha(\text{masked}, B{=}64) < 0.80$, 95% CI strictly inside $(0, 0.85)$ in all 3 seeds.
- **G3 (Batch-size amplification on `text` and `masked`):** $\Delta e_\alpha(\text{arm}) = e_\alpha(\text{arm}, B{=}8) - e_\alpha(\text{arm}, B{=}64) \ge 0.10$ with 95% CI lower bound $> 0$ on BOTH `text` and `masked`.
- **G4 (Two-batch anchor step-plus-token law beats pure token law on held-out $B=32$):** Fitting $T^\star(B, \alpha) = S_0 L B + T_1/\alpha$ on $B \in \{8, 64\}$ cuts held-out $B=32$ log-RMSE by $\ge 20\%$ over the pure token-floor null ($T^\star = T_0 + T_1/\alpha$), with 95% CI lower bound $> 0$ and positive in all 3 seeds.
- **Counterevidence rule:** Every `NOT_ESTABLISHED` or `NOT_SUPPORTED` gate is reported with equal prominence alongside `SUPPORTED` gates.
