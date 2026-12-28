# Results (EXPLORATORY): Experiment 40 — Unified Pre-Training, Post-Training SFT & RLVR Predictive Scaling-Law Exploration

- **Date:** 12-27-2026
- **Study Type:** **EXPLORATORY** (post-hoc cross-regime feature ablation on committed replay-verified runs; seed study for Companion Paper 2, kept outside the ICML 2027 Paper 1 main body).
- **Verification:** Standalone `verify40.py` `VERIFY40 PASS` to `1e-9`; `pytest test_exp40.py` `1/1 PASS`; pinned in [ARTIFACT_SHA256.json](ARTIFACT_SHA256.json).

## 1. Cross-Regime Held-Out Predictive Feature Ablation (`20,000`-Draw Seed-Block Bootstrap 95% CIs)

| Lifecycle Stage & Held-Out Split | Model / Feature Set | Held-Out RMSE | Held-Out $R^2$ | RMSE Cut vs. Base [95% CI] |
|---|---|---:|---:|---:|
| **Pre-Training** (`Exp 13-GPU`, fit `3M/25M` -> held-out `85M`, $\log\text{excess\_bits}$) | `M0: Scale (N)` | `0.8079` | `-0.133` | `+0.0%` (base) |
| | `M1: +Complexity (K)` | `0.7620` | `-0.009` | `+5.7% [+5.0%, +6.4%]` |
| | `M2: +Alignment (α)` | `0.4297` | `+0.679` | `+46.8% [+41.5%, +50.3%]` |
| | **`M3: +Mixture Diversity H(α)`** | **`0.4024`** | **`+0.719`** | **`+50.2% [+44.6%, +53.5%]`** |
| **Post-Training SFT** (`Archive 05`, held-out widths `96/384` & mixtures `0.2/0.8`, bits/answer) | `M0: Scale+Budget (N, T)` | `0.6758` | `+0.365` | `+0.0%` (base) |
| | `M1: +Mixture Diversity H(q_pre)` | `0.6890` | `+0.339` | `-2.0% [-2.2%, -1.7%]` |
| | `M2: +Oracle Exposure (q_pre)` | `0.6998` | `+0.319` | `-3.6% [-6.1%, -1.1%]` |
| | **`M3: +Probed Starting Difficulty (D_0)`** | **`0.5218`** | **`+0.621`** | **`+22.8% [+18.4%, +27.0%]`** |
| | `M4: +D_0 + H(q_pre)` | `0.5373` | `+0.598` | `+20.5% [+16.0%, +24.8%]` |
| **Post-Training 3B LLMs** (`Exp 39`, fit `B∈{8,32}` -> held-out `B=128`, $\log T^\star$, `masked`) | `M0: Batch-blind (T_0 + T_1/α)` (`Qwen3B` / `Granite3B`) | `1.4720 / 1.3572` | — | `+0.0% / +0.0%` (base) |
| | `M1: +Mixture Diversity H(α)` | `1.4720 / 1.3568` | — | `+0.0% / +0.0%` |
| | **`M2: Step-plus-token (S_0 L B + T_1/α)`** | **`0.2005 / 0.2650`** | — | **`+86.4% / +80.5%`** |
| | `M3: Step-plus-token + H(α)` | `0.1815 / 0.2614` | — | `+87.7% / +80.7%` |
| **Verifiable-Reward RL (RLVR)** (`Archive 09`, `800` runs, held-out `96/384` & `0.2/0.8`, utility $U$) | `M0: Additive (N, G)` | `0.1640` | `-0.308` | `+0.0%` (base) |
| | `M1: Additive + H(q_pre)` | `0.1596` | `-0.238` | `+2.7% [+2.3%, +3.1%]` |
| | `M2: Additive + D_0` | `0.1584` | `-0.220` | `+3.4% [+1.2%, +5.4%]` |
| | **`M3: Headroom-Bounded (1-Acc_0)(1-e^{-r(N,G)})`** | **`0.0842`** | **`+0.655`** | **`+48.6% [+46.6%, +50.7%]`** |
| | `M4: Headroom-Bounded + H(q_pre)` | `0.0849` | `+0.649` | `+48.2% [+46.1%, +50.3%]` |
| | `M5: Headroom-Bounded + D_0 + ρ_0` | `0.0854` | `+0.646` | `+47.9% [+45.5%, +50.3%]` |

## 2. Core Exploratory Finding (Why This Merits a Dedicated Paper 2)
The dominant predictive coordinate **flips sharply across the three training stages**:
1. **Pre-Training:** Alignment $\alpha$ (`+46.8%`) and mixture diversity $H(\alpha)$ (`+50.2%`, `R^2 = +0.719`) dominate held-out scale extrapolation (`3M/25M -> 85M`).
2. **Post-Training SFT:** Static mixture diversity $H(q_{\text{pre}})$ alone hurts (`-2.0%`), whereas **checkpoint-relative starting difficulty $D_0$** cuts held-out RMSE by **`+22.8%`** (`R^2 = +0.621`), and on 3B pretrained LLMs **batch-size step-floor structure $B$** dominates (`+86.4%` / `+80.5%`, with `H(α)` adding only `+0.2%–1.3%`).
3. **Verifiable-Reward RL (RLVR):** Additive linear diversity (`+2.7%`) and difficulty (`+3.4%`) features fail to prevent ceiling overshoot (`R^2 < 0`); **structural headroom bounding $(1 - \text{Acc}_0)$** delivers **`+48.6%` (`R^2 = +0.655`)**, saturating most of the predictable variance.

![Unified Cross-Regime Scaling Law Feature Ablation](exp40_unified_scaling_law_ablation.png)
