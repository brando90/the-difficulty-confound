# Results: Experiment 39 — Pre-Registered Multi-Family 3B Pretrained-LLM Step-Plus-Token Dilution (`Qwen2.5-3B` & `Granite-3B-Code`)

- **Date:** 12-27-2026 (`2h33m10s` on SNAP `skampere2` NVIDIA H200 GPU 5; `/tmp/tdc_exp39` deleted and GPU verified freed)
- **Freeze Commit:** `e0dfcd94` (frozen before any gated seed runs; `210/210` runs completed, `0` failures, `0` OOMs)
- **Verification:** Standalone `verify39.py` (zero imports from `analyze39.py`) `VERIFY39 PASS` (`210/210` CSVs, zero-overlap SHA-256 metadata, full-trajectory censoring, Tobit MLE slopes, held-out `B = 128` extrapolation, and `20,000`-draw 5-seed block bootstrap 95% CIs verified to `1e-9`); `pytest test_exp39.py` `3/3 PASS`; pinned in [ARTIFACT_SHA256.json](ARTIFACT_SHA256.json).

## 1. Pre-Registered Gate Verdicts (Equal Prominence; `6/10 SUPPORTED`, Identical `3/5` Pattern Across Both 3B Families)

Evaluated strictly on `64` packed `256`-token chunks (`16,320` next-token predictions/checkpoint) packed from the disjoint `660`-item `heldout_test` half of official GSM8K `test` (never evaluated by the `seed 39000` pilot, zero early stopping; exact represented item prefix may differ slightly across tokenizers; `5` fresh seeds per model = `126` distinct bootstrap compositions; `20,000`-draw 5-seed block bootstrap 95% CIs; right-censored Gaussian Tobit MLE):

| Pre-Registered Gate | `Qwen/Qwen2.5-3B` (`3.09B`, $\varepsilon^\star=1.41$, `1/105` cens.) | `ibm-granite/granite-3b-code-base` (`3.3B`, $\varepsilon^\star=1.22$, `0/105` cens.) |
|---|---|---|
| G1: Step-floor batch scaling $e_B(\alpha=1) > 0.20$ | `SUPPORTED`: `0.636 [0.627, 0.644]` (`5/5` seeds $>0$) | `SUPPORTED`: `0.619 [0.608, 0.631]` (`5/5` seeds $>0$) |
| G2: Masked sub-linearity at $B=128$ ($0 < e_\alpha < 0.80$) | `SUPPORTED`: `0.079 [0.052, 0.107]` | `SUPPORTED`: `0.136 [0.090, 0.182]` |
| G3: Small-batch amplification $\Delta_B(\text{masked}) \ge 0.10$ | `NOT_ESTABLISHED`: `+0.066 [-0.104, +0.266]` (`B=8`: `0.146`, `B=32`: `0.462`, `B=128`: `0.079`) | `NOT_ESTABLISHED`: `+0.111 [-0.006, +0.242]` (`B=8`: `0.247`, `B=32`: `0.255`, `B=128`: `0.136`) |
| G4: Out-of-sample batch extrap. $B{\in}\{8,32\} \to 128$ (`masked`, $\ge 25\%$ cut) | `SUPPORTED`: `+86.4% [+77.6%, +92.3%]` vs. batch-blind (`+87.6%` vs. pure token; `5/5` seeds $>0$) | `SUPPORTED`: `+80.5% [+75.5%, +86.0%]` vs. batch-blind (`+82.5%` vs. pure token; `5/5` seeds $>0$) |
| G5: Active interference $\bar{e}_\alpha(\text{text}) - \bar{e}_\alpha(\text{masked}) > 0.05$ | `NOT_ESTABLISHED`: `+0.148 [-0.050, +0.270]` (`text`: `0.361 / 0.514 / 0.255`) | `NOT_ESTABLISHED`: `+0.041 [+0.006, +0.075]` (CI $> 0$, below `0.05` bar; `text`: `0.232 / 0.377 / 0.152`) |

**Companion out-of-sample checks (pre-registered secondary):**
- Two-batch interpolation $B \in \{8, 128\} \to$ held-out $B = 32$ on `masked`: `+32.6% [+25.7%, +39.4%]` (`Qwen2.5-3B`) and `+40.2% [+25.1%, +59.8%]` (`Granite-3B-Code`) log-RMSE cut over the batch-blind null.
- Out-of-sample extrapolation $B \in \{8, 32\} \to$ held-out $B = 128$ on real `WikiText` prose: `+85.4% [+83.0%, +87.0%]` (`Qwen2.5-3B`) and `+77.9% [+71.3%, +81.4%]` (`Granite-3B-Code`) log-RMSE cut over the batch-blind null.

## 2. Pre-Registered Threshold Sensitivity Band (Stability Verification)

| Model | Threshold $\varepsilon$ (nats) | Censored (`/105`) | $e_B(\alpha{=}1)$ | $e_\alpha(\text{masked}, B{=}128)$ | $\Delta_B(\text{masked})$ | $\bar{e}_\alpha(\text{text}) - \bar{e}_\alpha(\text{masked})$ | Extrap $B{=}128$ Cut (`masked`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Qwen2.5-3B` | `1.40` | `9` | `0.698` | `0.160` | `+0.654` | `-0.181` | `+85.1%` |
| **`Qwen2.5-3B` (primary)** | **`1.41`** | **`1`** | **`0.636`** | **`0.079`** | **`+0.066`** | **`+0.148`** | **`+86.4%`** |
| `Qwen2.5-3B` | `1.42` | `0` | `0.594` | `0.078` | `+0.020` | `+0.208` | `+84.1%` |
| `Granite-3B-Code` | `1.20` | `0` | `0.685` | `0.204` | `+0.154` | `+0.116` | `+80.7%` |
| **`Granite-3B-Code` (primary)** | **`1.22`** | **`0`** | **`0.619`** | **`0.136`** | **`+0.111`** | **`+0.041`** | **`+80.5%`** |
| `Granite-3B-Code` | `1.24` | `0` | `0.554` | `0.092` | `+0.101` | `+0.053` | `+78.3%` |

## 3. Takeaway
Across **two independent 3B pretrained model families (`Qwen2.5-3B` and `IBM Granite-3B-Code`, 210 runs, 5 fresh seeds each)**, three of five pre-registered gates (`G1`, `G2`, `G4`) pass on both families with striking cross-family quantitative agreement: $e_B(\alpha=1) = 0.636$ and $0.619$ (matching synthetic HMM Exp 26's $0.619$), strongly sub-linear large-batch dilution ($e_\alpha(\text{masked}, B=128) = 0.079$ and $0.136$), and `+86.4%` / `+80.5%` out-of-sample batch-extrapolation RMSE cuts (`+32.6%` / `+40.2%` on held-out $B=32$ interpolation), with `G1`, `G2`, and `G4` remaining `SUPPORTED` across all three thresholds in each sensitivity band. Meanwhile, `G3` (small-batch `B=8` minus `B=128` amplification: `+0.066` / `+0.111`) and `G5` (`WikiText` minus `masked` excess elasticity: `+0.148` / `+0.041`) are `NOT_ESTABLISHED` at the primary thresholds and are threshold-sensitive across the sensitivity band (`Qwen` `G5` spans `-0.181` to `+0.208`; `Granite` `G3`/`G5` flip to `SUPPORTED` at `1.20` and `1.24`). Note: `first_crossing` linearly interpolates raw token counts between checkpoints before taking logarithms.

![Multi-Family 3B Pretrained LLM Dilution Elasticity](exp39_multiscale_multifamily_dilution.png)
