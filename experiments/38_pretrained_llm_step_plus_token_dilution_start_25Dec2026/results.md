# Results: Experiment 38 — Real-Pretrained-LLM Step-Plus-Token Dilution Test (`Qwen/Qwen2.5-0.5B`)

- **Date:** 12-25-2026 (harvested 12-26-2026 01:33 UTC after `2h09m` on SNAP `mercury2` RTX A4000 GPU 0; GPU verified freed back to `1 MiB / 0%`)
- **Freeze Commit:** `88530929` (frozen before any gated seed runs; `63/63` runs completed, `0` failures, `0` OOMs)
- **Verification:** `VERIFY38 PASS` (`63/63` runs, frozen censoring + both exploratory splits & 20,000-draw 3-seed CIs verified to `1e-9`); `pytest test_exp38.py` `2/2 PASS`; pinned in [ARTIFACT_SHA256.json](ARTIFACT_SHA256.json).

## 1. Pre-Registered Primary Verdict (`test_nll <= 0.70` nats): ALL 4 GATES `NOT_ESTABLISHED`
At the frozen threshold $\varepsilon^\star = 0.70$ nats (chosen strictly from pilot `val_nll` without peeking at `test_nll`), **`63/63` runs are right-censored** on official GSM8K `test_nll`, so **all four pre-registered gates (`G1`–`G4`) are `NOT_ESTABLISHED`**.
- **Cause (a direct empirical instance of the difficulty confound):** Base `Qwen/Qwen2.5-0.5B` starts at `val_nll = 0.9692` nats on GSM8K `train[6473:7473]`, but **`test_nll = 1.6209` nats** on official GSM8K `test`—a **`+0.6518`-nat base offset** (`final val_nll` range `[0.6331, 0.7115]` vs. `final test_nll` range `[1.4375, 1.5624]`).

## 2. Explicitly Labeled Exploratory Interior-Threshold Analysis (`20,000`-draw 3-seed block bootstrap 95% CIs)
Evaluating the same 63 harvested trajectories at interior thresholds **`test_nll <= 1.500` nats (`1/63` right-censored, cap-imputed at `524,288` tokens)**, **`test_nll <= 1.505` nats (`0/63` censored, sensitivity check)**, and **`val_nll <= 0.72` nats (`0/63` censored)**:

| Metric (3 fresh seeds, 63 runs, `Qwen2.5-0.5B`) | Expl. `test <= 1.500` (`1/63` cap-imp.) | Expl. `test <= 1.505` (`0/63` uncens.) | Expl. `val <= 0.72` (`0/63` uncens.) |
|---|---:|---:|---:|
| $e_B(\alpha = 1)$ (`none` arm) | `+0.831 [+0.783, +0.870]` | `+0.831` | `+0.461 [+0.428, +0.527]` |
| $e_\alpha(\text{masked}, B=64)$ (zero-grad) | `0.268 [0.199, 0.383]` | `0.264` | `0.445 [0.368, 0.491]` |
| $e_\alpha(\text{masked}, B=32)$ (zero-grad) | `0.318 [0.222, 0.482]` | `0.300` | `0.684 [0.637, 0.721]` |
| $e_\alpha(\text{masked}, B=8)$ (zero-grad) | `0.532 [0.455, 0.667]` | `0.522` | `0.945 [0.822, 1.042]` |
| $\Delta_B(\text{masked}) = e_\alpha(B{=}8) - e_\alpha(B{=}64)$ | `+0.264 [+0.093, +0.445]` | `+0.258` | `+0.500 [+0.347, +0.674]` |
| $e_\alpha(\text{WikiText}, B=64)$ | `0.565 [0.367, 0.695]` | `0.524` | `0.912 [0.910, 0.914]` |
| $e_\alpha(\text{WikiText}, B=32)$ | `1.158 [1.098, 1.239]` | `0.985` | `1.004 [0.974, 1.021]` |
| $e_\alpha(\text{WikiText}, B=8)$ | `1.096 [0.926, 1.261]` | `1.009` | `1.188 [1.075, 1.269]` |
| $\Delta_B(\text{WikiText}) = e_\alpha(B{=}8) - e_\alpha(B{=}64)$ | `+0.532 [+0.294, +0.894]` | `+0.485` | `+0.276 [+0.161, +0.359]` |
| Anchor $B{\in}\{8,64\} \to B{=}32$ (`masked`) RMSE cut / $R^2$ | `+16.7% [-2.0%, +27.7%]` / `0.497` | `+21.3%` / `0.598` | `-3.8% [-8.6%, -1.0%]` / `0.952` |
| Anchor $B{\in}\{8,64\} \to B{=}32$ (`WikiText`) RMSE cut / $R^2$ | `-26.0% [-35.0%, -17.5%]` / `0.565` | `-23.3%` / `0.626` | `-66.3% [-111.9%, -41.9%]` / `0.955` |

## 3. Calibrated Mechanistic Takeaway & Caveats
1. **Qualitative step-floor signature under zero-gradient `masked` distractors:** Across all three exploratory thresholds, pooled point estimates satisfy $e_B(\alpha{=}1) > 0$, $e_\alpha(\text{masked}) < 1$, and monotonic rise as $B$ shrinks ($\Delta_B = +0.264$ / $+0.258$ / $+0.500$).
2. **Steeper WikiText elasticity with explicit threshold sensitivity:** Real `WikiText` prose yields systematically steeper $e_\alpha$ than `masked` distractors, but crossing $e_\alpha > 1$ at $B=32$ on `test_nll` is threshold-sensitive (`1.158` at `1.500` where `s38303_B32_text_a0.125` is cap-imputed vs. `0.985` uncensored at `1.505`).
3. **Predictive generalization remains unestablished:** Neither exploratory masked held-out $B=32$ comparison meets the frozen `G4` predictive criterion (`+16.7% [-2.0%, +27.7%]` on `test <= 1.500`, `-3.8% [-8.6%, -1.0%]` on `val <= 0.72`). A fresh pre-registered replication with an independently calibrated reachable threshold is required to close `G1`–`G4`.

![Qwen2.5-0.5B Masked vs WikiText Dilution Elasticity](exp38_qwen_step_plus_token.png)
