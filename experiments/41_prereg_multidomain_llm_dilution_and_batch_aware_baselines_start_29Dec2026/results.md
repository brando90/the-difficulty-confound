# Results: Experiment 41 — Pre-Registered Cross-Domain (`MMLU`) Multi-Family Pretrained-LLM Dilution & Batch-Aware Baseline Comparison

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/results.md>

- **Date:** 12-29-2026 (`1h38m` on SNAP `skampere2` NVIDIA H200 GPUs `2`, `3`, `4`; `/tmp/tdc_exp41` deleted and GPUs verified freed; `$0.00` paid API spend)
- **Pre-Registration Freeze Commit (Scientific Rigor 12):** [`eb8a48ed`](https://github.com/brando90/the-difficulty-confound/commit/eb8a48ed) (`PREREG.md`, `PROTOCOL.md`, `run41.py`, `analyze41.py`, `verify41.py` committed and pushed strictly prior to launching any gated run on `heldout_test`; `210/210` runs completed, `0` failures, `0` OOMs, `0` early stopping)
- **Verification:** Standalone [`verify41.py`](verify41.py) (zero imports from `analyze41.py`) `VERIFY41 PASS` (`210/210` CSVs, zero-overlap `MMLU` SHA-256 metadata, exact log-linear crossings, Tobit MLE slopes, `G4a`/`G4b` batch-blind & 2D power-law extrapolation, and Holm-Bonferroni monotonicity verified to `1e-8`); `pytest test_exp41.py` `2/2 PASS` (incl. negative-mutation controls); pinned in [`ARTIFACT_SHA256.json`](ARTIFACT_SHA256.json).

## 1. Pre-Registered Gate Verdicts (Equal Prominence; `9/12 SUPPORTED`: `5/6` `Qwen3-0.6B-Base`, `4/6` `SmolLM2-360M`)

Evaluated strictly on `128` packed `256`-token chunks (`32,640` next-token predictions/checkpoint) from the official `cais/mmlu` `test` split (`14,042` items, `0` exact SHA-256 overlap with `auxiliary_train` or `validation`, never loaded during `--mode pilot`, zero early stopping; `5` fresh seeds per model = `126` distinct bootstrap multisets; `20,000`-draw 5-seed block bootstrap 95% CIs; right-censored Gaussian Tobit MLE; exact log-linear crossing at `test_nll(0) - test_nll(T) >= Delta*`; Holm-Bonferroni step-down adjusted one-sided Phipson-Smyth bootstrap `p_Holm < 0.05` across `m = 6` primary gates per model):

| Pre-Registered Gate (Holm-Bonferroni `m = 6` per model) | `Qwen/Qwen3-0.6B-Base` (`596M`, `lr=1e-5`, $\Delta^\star=0.050$, `0/105` cens., `0` zero-int) | `HuggingFaceTB/SmolLM2-360M` (`362M`, `lr=1e-4`, $\Delta^\star=0.055$, `0/105` cens., `0` zero-int) |
|---|---|---|
| **G1:** Step-floor batch scaling $e_B(\alpha=1) > 0.20$ | **`SUPPORTED`**: `0.670 [0.631, 0.692]` (`5/5` $>0$, `p_Holm=0.0003`) | **`SUPPORTED`**: `0.719 [0.671, 0.748]` (`5/5` $>0$, `p_Holm=0.0003`) |
| **G2:** Masked sub-linearity at $B=128$ ($0 < e_\alpha < 0.80$) | **`SUPPORTED`**: `0.272 [0.215, 0.330]` (`p_Holm=0.0003`) | **`SUPPORTED`**: `0.245 [0.217, 0.274]` (`p_Holm=0.0003`) |
| **G3:** Small-batch amplification $\Delta_B(\text{masked}) \ge 0.10$ | **`SUPPORTED`**: **`+0.227 [+0.133, +0.379]`** (`B=8`: `0.499`, `B=32`: `0.391`, `B=128`: `0.272`; `p_Holm=0.0003`) | **`NOT_ESTABLISHED`**: `+0.073 [-0.113, +0.248]` (`B=8`: `0.319`, `B=32`: `0.317`, `B=128`: `0.245`; `p_Holm=0.4852`) |
| **G4a:** Extrap. $B{\in}\{8,32\} \to 128$ (`masked`) vs. batch-blind ($\ge 25\%$) | **`SUPPORTED`**: **`+81.1% [+77.5%, +86.1%]`** (`RMSE 1.2926 -> 0.2437`; vs. token `+82.6%`; `p_Holm=0.0003`) | **`SUPPORTED`**: **`+80.1% [+77.3%, +82.0%]`** (`RMSE 1.4730 -> 0.2932`; vs. token `+81.5%`; `p_Holm=0.0003`) |
| **G4b:** Extrap. $B{\in}\{8,32\} \to 128$ (`masked`) vs. **batch-aware 2D power law** ($\ge 15\%$) | **`NOT_ESTABLISHED`**: `+19.8% [-75.9%, +61.5%]` (`RMSE 0.3040 -> 0.2437`; `p_Holm=0.2850`) | **`NOT_ESTABLISHED`**: **`-149.6% [-502.2%, -18.6%]`** (`RMSE 0.1175 -> 0.2932`; 2D power law wins; `p_Holm=0.9950`) |
| **G5:** Active interference $\bar{e}_\alpha(\text{text}) - \bar{e}_\alpha(\text{masked}) > 0.05$ | **`SUPPORTED`**: **`+0.577 [+0.499, +0.662]`** (`text`: `1.052 / 0.916 / 0.927`; `p_Holm=0.0003`) | **`SUPPORTED`**: **`+0.523 [+0.475, +0.590]`** (`text`: `0.835 / 0.831 / 0.783`; `p_Holm=0.0003`) |

**Pre-registered secondary checks (non-gating, reported in full):**
- **Two-batch interpolation $B \in \{8, 128\} \to$ held-out $B = 32$ (`masked`):** `Qwen3-0.6B-Base` `+11.2% [-34.5%, +34.3%]` vs. batch-blind / `+7.7% [-34.8%, +30.7%]` vs. 2D power law; `SmolLM2-360M` `-23.8% [-57.2%, +12.2%]` vs. batch-blind / `-20.0% [-50.2%, +8.2%]` vs. 2D power law.
- **`WikiText` $B \in \{8, 32\} \to 128$ extrapolation:** `Qwen3-0.6B-Base` `+45.4% [+39.4%, +49.8%]` vs. batch-blind / `-86.4% [-121.2%, -48.8%]` vs. 2D power law; `SmolLM2-360M` `+61.8% [+59.1%, +65.8%]` vs. batch-blind / `-157.2% [-438.7%, -74.1%]` vs. 2D power law.
- **Linear-in-tokens crossing sensitivity (Exp 39 convention):** Yields **identical** `5/6` (`Qwen3-0.6B-Base`) and `4/6` (`SmolLM2-360M`) gate verdicts.

## 2. Pre-Registered Threshold Sensitivity Band (`100%` Gate Stability Across All 6 Thresholds)

| Model | Drop $\Delta$ (nats) | Cens. (`/105`) | $e_B(\alpha{=}1)$ | $e_\alpha(\text{masked}, 128)$ | $\Delta_B(\text{masked})$ | Cut vs. Blind | Cut vs. 2D-PL | $\text{text}-\text{masked}$ | Passing Gates |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `Qwen3-0.6B-Base` | `0.045` | `0` | `0.675` | `0.259` | `+0.227` | `+81.2%` | `+19.4%` | `+0.587` | `G1, G2, G3, G4a, G5` (`5/6`) |
| **`Qwen3-0.6B-Base` (primary)** | **`0.050`** | **`0`** | **`0.670`** | **`0.272`** | **`+0.227`** | **`+81.1%`** | **`+19.8%`** | **`+0.577`** | **`G1, G2, G3, G4a, G5` (`5/6`)** |
| `Qwen3-0.6B-Base` | `0.055` | `1` | `0.662` | `0.281` | `+0.223` | `+80.8%` | `+16.8%` | `+0.576` | `G1, G2, G3, G4a, G5` (`5/6`) |
| `SmolLM2-360M` | `0.050` | `0` | `0.715` | `0.249` | `+0.060` | `+79.7%` | `-159.1%` | `+0.463` | `G1, G2, G4a, G5` (`4/6`) |
| **`SmolLM2-360M` (primary)** | **`0.055`** | **`0`** | **`0.719`** | **`0.245`** | **`+0.073`** | **`+80.1%`** | **`-149.6%`** | **`+0.523`** | **`G1, G2, G4a, G5` (`4/6`)** |
| `SmolLM2-360M` | `0.060` | `0` | `0.723` | `0.240` | `+0.088` | `+80.9%` | `-121.3%` | `+0.612` | `G1, G2, G4a, G5` (`4/6`) |

## 3. Scientific Takeaway (Cross-Domain Replication & Sharp `G4b` Parametric Boundary)
1. **Cross-domain & 4-family invariance:** Combining `Exp 39` (`GSM8K`, `Qwen2.5-3B` & `Granite-3B-Code`) and `Exp 41` (`MMLU`, `Qwen3-0.6B-Base` & `SmolLM2-360M`) across **`420` pre-registered runs (`1/420` censored)** establishes **`G1` (`e_B = 0.619–0.719`), `G2` (masked `e_α(B=128) = 0.079–0.272`), and `G4a` (`+80.1%` to `+86.4%` vs. batch-blind)** on **`4/4` independent pretrained LLM families across `2` disjoint domains**.
2. **First real-LLM `SUPPORTED` proofs of `G3` and `G5` (`p_Holm = 0.0003`):** On `MMLU`, active `WikiText` cross-domain interference (`G5`) separates sharply from zero-gradient masking on **both** families (`+0.577` and `+0.523`), and `Qwen3-0.6B-Base` passes small-batch amplification (`G3`: `0.499 -> 0.391 -> 0.272`, $\Delta_B = +0.227\,[+0.133, +0.379]$) cleanly across every threshold in its sensitivity band.
3. **Honest `G4b` boundary against the unrestricted 3-parameter batch-aware 2D power law:** While Eq. (1) beat the 2D power law post-hoc on both 3B `GSM8K` families (`+70.6%` / `+47.2%`, `Exp 39`) and holds a `+19.8%` point edge (`[-75.9%, +61.5%]`, `NE`) on `Qwen3-0.6B-Base`, it **loses (`-149.6% [-502.2%, -18.6%]`, `RMSE 0.1175` vs. `0.2932`)** on `SmolLM2-360M` (and on `WikiText` prose for both models), where weak batch curvature ($\Delta_B = +0.073$) and sub-unity batch scaling ($e_B = 0.719 < 1$) favor a free batch exponent $\beta_B < 1$ over rigid linear-in-$B$ scaling $S_0 L B + T_1/\alpha$.

![Experiment 41 MMLU Multi-Family Dilution](exp41_mmlu_multifamily_dilution.png)
