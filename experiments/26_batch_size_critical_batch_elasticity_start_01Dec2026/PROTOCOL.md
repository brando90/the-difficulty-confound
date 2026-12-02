# Protocol: Experiment 26, Batch-Size and Extended Learning-Rate Test of Step-Limited Dilution Elasticity (`26_batch_size_critical_batch_elasticity_start_01Dec2026`)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/PROTOCOL.md>

**As of:** 12-01-2026 (written and fixed before any smoke, pilot, or gated run of Experiment 26).
**Owner:** Brando Miranda (implemented with `ub9sc`, ultimate brando9 scalable coworker).
**Prior experiments disclosed as seen:** Experiments 01–25 and `experiments/gpu/`, including an exploratory inspection of Experiment 25's committed `tstar.csv` and `analysis.json` (Section 1.2) and Experiment 13-GPU's committed `shards.json` A100-SXM4-80GB throughput logs (Section 7).

---

## 1. Scientific Question and Hypotheses

### 1.1 Locked scientific question

In [Experiment 25](../25_alpha_elasticity_diagnosis/RESULTS_alpha_elasticity.md) (`25_alpha_elasticity_diagnosis`), diluting target hidden Markov model (HMM) documents with disjoint-vocabulary distractors yielded a target-share elasticity far below 1 even when distractor tokens gave zero gradient (`e_alpha(masked) = 0.438 [0.391, 0.458]`), and an exploratory two-term fit $T^\star(\alpha) \approx T_0 + T_1 / \alpha$ placed 90%–93% of the all-target ($\alpha = 1$) token bill in a share-independent term $T_0$. However, at Experiment 25's single batch size ($B = 128$ documents per step), a fixed **optimizer-step** floor ($S_0$ steps, so $T_0(B) = S_0 L B$ tokens) and a fixed **token** floor ($T_0$ constant across $B$) are algebraically indistinguishable. At the same time, 33 of 64 tuned learning-rate settings in Experiment 25 sat at the `0.5x` or `8x` boundary of its 5-point multiplier grid (`[0.5, 1, 2, 4, 8]`), including 3 of 4 all-target ($\alpha = 1$) settings at `8x` and 1 of 4 at `0.5x`.

**Question:** Does varying the batch size $B \in \{16, 64, 128\}$ documents per optimizer step at fixed target shares $\alpha \in \{0.10, 0.25, 1.00\}$ confirm the critical-batch step-plus-target-token law
$$T^\star(B, \alpha) \approx S_0 L B + \frac{T_1}{\alpha}$$
out of sample across batch sizes, and does extending per-setting validation-selected learning rates across a $128\times$ span (`[0.25x, 4x, 8x, 16x, 32x]` at $B = 128$, plus an 8-point `[0.25x..32x]` calibration pilot across all $B$) materially steepen $e_\alpha$?

### 1.2 Disclosed prior observations from Experiment 25 (read before fixing this protocol)

Checked on 12-01-2026 (`no LLM, python on skampere1`) from `experiments/25_alpha_elasticity_diagnosis/expt_v1/results/tstar.csv` and `analysis.json`:
1. Across Experiment 25's `none`, `hmm`, and `masked` conditions at $\alpha \in \{0.10, 0.20, 0.50, 1.00\}$ ($B = 128$, tuned learning rates), **0 of 252 runs** had crossing time $\log_2 T^\star > 26.0$ (maximum $\log_2 T^\star = 25.73$ on `masked` at $\alpha = 0.10$; maximum on `hmm` at $\alpha = 0.10$ was $25.45$; maximum at $\alpha = 1.00$ was $24.61$). Thus a uniform horizon $T_{\max} = 2^{26} = 67,108,864$ tokens covers $\alpha \in \{0.10, 0.25, 1.00\}$ at $B \le 128$ without censoring at tuned rates while cutting per-run FLOPs $4\times$ relative to $2^{28}$.
2. Fitting $T^\star(128, \alpha) = T_0(128) + T_1 / \alpha$ per `(size, K)` in Experiment 25 implies critical target batch sizes $B_{\text{crit}} = 128 \cdot T_1 / T_0(128)$ between $1.9$ and $35.4$ target documents per step (`S, K=8`: $5.6$ `hmm` / $11.4$ `masked`; `S, K=32`: $35.4$ / $33.5$; `M, K=8`: $1.9$ / $6.0$; `M, K=32`: $14.7$ / $13.6$). Reducing $B$ from $128$ to $64$ and $16$ crosses directly into and below $B_{\text{crit}}$.
3. In Experiment 25's `lr_choice` dictionary (`64` total `(size, K, condition, alpha)` settings: `4` at `none` $\alpha=1$, plus `20` each for `hmm`, `iid`, `masked`), `33/64` settings hit `0.5x` or `8x` (`4/4` on `none`: `S|8` at `0.5x` and `S|32, M|8, M|32` at `8x`; `11/20` on `hmm`; `7/20` on `iid`; `11/20` on `masked`). Note: `RESULTS_alpha_elasticity.md` line 85 mislabels the per-condition count as `16` while listing counts summing to `20`, and line 80 plugs `hmm`'s $T_0 = 12.54\text{M}$ (`803` steps) into prose about `masked` ($T_0 = 12.6\text{M}$, `806` steps). Neither frozen Experiment 25 file is modified.

### 1.3 Hypotheses

| ID | Hypothesis | Testable prediction | Gate |
|---|---|---|---|
| **H1** | **All-target training at $B = 128$ is predominantly step-limited.** Shrinking batch size $B$ from $128 \to 64 \to 16$ at $\alpha = 1.00$ substantially lowers the total token bill $T^\star(B, 1)$. | Batch-size elasticity $e_B(\alpha=1) = +\partial \ln T^\star / \partial \ln B > 0.25$ | **G1** |
| **H2** | **Target-share elasticity $e_\alpha$ increases at smaller batch sizes.** Under $T^\star(B, \alpha) = S_0 L B + T_1/\alpha$, local elasticity $e_\alpha(B, \alpha) = (1 + \alpha B / B_{\text{crit}})^{-1}$ rises as $B$ shrinks. | $e_\alpha(\texttt{hmm}, B=16) - e_\alpha(\texttt{hmm}, B=128) \ge 0.10$ | **G2** |
| **H3** | **The two-term step-plus-target-token law generalizes zero-shot across batch sizes.** Fitting $(T_0(128), T_1)$ at $B = 128$ alone predicts unseen $B \in \{16, 64\}$ under $\widehat{T}^\star_{\text{step}}(B, \alpha) = T_0(128)(B/128) + T_1/\alpha$ far better than a batch-invariant token floor $\widehat{T}^\star_{\text{tok}}(B, \alpha) = T_0(128) + T_1/\alpha$. | Held-out $B \in \{16, 64\}$ log-bill RMSE reduction $R_{\text{step vs tok}} \ge 0.25$ | **G3** |
| **H4** | **Pure batch dilution (`masked`, zero distractor gradient) also steepens at small batch size.** | $e_\alpha(\texttt{masked}, B=16) - e_\alpha(\texttt{masked}, B=128) \ge 0.10$ | **G4** |
| **H5** | **Extended learning-rate test (`0.25x–32x`) at $B = 128$.** Extending per-setting validation-selected learning rates below `0.5x` (`0.25x`) and two octaves above `8x` (`16x, 32x`) tests whether Experiment 25's `G1` null was caused by grid clipping. | $\Delta_{\text{LR}} e_\alpha(\texttt{hmm}, B=128) = e_\alpha(\texttt{hmm}, \text{val-tuned}) - e_\alpha(\texttt{hmm}, 4\times) \ge 0.05$ | **G5** |

---

## 2. Experimental Design and Leak-Free Splits

### 2.1 Concepts, targets, pilot concepts, and disjoint pools (imported read-only)

- All concept generators, forward-algorithm oracle/mixture evaluators, and transformer training modules are imported **read-only** from `experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1` (`hmm.py`, `model.py`, `run.py`, `gpu_arm.py`), `experiments/24_similarity_alignment_complexity/expt_v1` (`concepts24.py`, `analyze24.py`), and `experiments/25_alpha_elasticity_diagnosis/expt_v1` (`concepts25.py`, `run25.py`).
- **Gated targets (`4` targets, `2` per complexity level $n \in \{8, 32\}$, matching Experiment 13-GPU's `targets_per_level = 2`):** `hmm_n008_t1`, `hmm_n008_t2`, `hmm_n032_t1`, `hmm_n032_t2`, each paired with its exact 4 disjoint-vocabulary HMM distractors (`tokens 150..299`, zero emission overlap with target `tokens 0..149`, certified Hankel process rank $n$) from Experiment 24/25's frozen `tasks.json`.
- **Dedicated calibration pilot concept (`1` pilot concept + `4` disjoint distractors, never used in gated runs):** `hmm_n032_p1` (`role = 'pilot'` in `concepts24.build_all`), paired with its deterministic 4 disjoint-vocabulary distractors (`make_pool(..., 'disjoint')`). Zero concept overlap between pilot and gated runs.

### 2.2 Leak-free document splits (`train` / `validation` / `test`) and seed separation

1. **Training stream (`train`):** Generated online per run via `hmm.sample_docs(h, seed, cid, j, 128)` with exact Bresenham target-share schedule $\lfloor (k+1)\alpha \rfloor - \lfloor k\alpha \rfloor = 1$.
   - **Pilot seed:** `26919` (used **only** in the calibration pilot; **never reused in any gated run**).
   - **Gated seeds:** `26101, 26202, 26303` (`3` fresh initialization and stream seeds, disjoint from Pilot `26919` and from Experiments 13, 24, and 25).
2. **Validation split (`validation`):** `256` 128-token documents per target (`32,768` tokens/target) generated with `val_seed = 20261201`. Used **exclusively** for learning-rate selection (both pilot selection of $m_{\text{pilot}}(\text{size}, B)$ and Subgrid B per-setting validation-tuned LR `choose_lr_val`). Never used to report final data bills or evaluate gates.
3. **Held-out test split (`test`):** `1,024` 128-token documents per target (`131,072` tokens/target) generated with `eval_seed = 20261020` (identical held-out test documents to Experiments 24 and 25). Used **exclusively** for final data bills $T^\star$, elasticities, zero-shot law evaluation, and all gate verdicts `G1–G5`.
4. **Preflight `--check-only` verification:** Verifies exact identity of gated targets/distractors against Experiment 24/25's `tasks.json`, verifies that every batch of $B \in \{16, 64, 128\}$ documents at $\alpha \in \{0.10, 0.25, 1.00\}$ contains $\ge 1$ target document ($\min = \lfloor 16 \times 0.10 \rfloor = 1$), and verifies **zero SHA-256 document overlap** across `train` (first $2^{16}$ docs per concept and seed across `26919, 26101, 26202, 26303`), `validation`, and `test`, as well as `validation` $\cap$ `test` $= \emptyset$.

### 2.3 Predictive-law `fit` vs `held-out` batch-size split (for H3 / G3)

- **`fit` split:** Batch size **$B = 128$** (`hmm` at $\alpha \in \{0.10, 0.25\}$ plus shared `none` at $\alpha = 1.00$; `3` shares per `(size, K)`).
- **`held-out` split:** Unseen batch sizes **$B \in \{16, 64\}$** (`2` batch sizes $\times$ `3` shares $\alpha \in \{0.10, 0.25, 1.00\}$ = `6` held-out $(B, \alpha)$ cells per `(size, K)`, `n = 144` held-out `test` runs). Zero parameters are refit on $B \in \{16, 64\}$.

### 2.4 Model architectures, optimizer, uniform token checkpoints, and non-target conditions

- **Architectures (custom PyTorch causal decoder-only transformers from `13_ginc_hmm_complexity_vs_alignment/expt_v1/model.py`, vocabulary `301`, sequence length `128`):**
  - `S`: 4 layers, $d_{\text{model}} = 256$, 4 heads, $d_{\text{mlp}} = 1024$ (`3,159,552` non-embedding parameters; `3,269,376` total). Base learning rate `1.0e-3`.
  - `M`: 8 layers, $d_{\text{model}} = 512$, 8 heads, $d_{\text{mlp}} = 2048$ (`25,220,096` non-embedding parameters; `25,439,744` total). Base learning rate `6.0e-4`.
- **Optimizer:** AdamW ($\beta = (0.9, 0.95)$, weight decay `0.1` on $\ge 2$D tensors, gradient norm clip `1.0`, linear warmup over `200` optimizer steps then constant peak rate `base_lr * lr_multiplier`), `bfloat16` CUDA autocast during training, deterministic `float64` evaluation at every checkpoint.
- **Uniform token checkpoints across all batch sizes $B \in \{16, 64, 128\}$:**
  $$T_{\text{checkpoints}} = [2^{18}, 2^{19}, 2^{20}, 2^{21}, 2^{22}, 2^{23}, 2^{24}, 2^{25}, 2^{26}] \quad (262{,}144 \text{ to } 67{,}108{,}864 \text{ tokens}).$$
  Every batch size is evaluated at the **exact same 9 token budgets**, eliminating censoring-cap asymmetry across $B$ ($32,768$ steps at $B=16$; $8,192$ steps at $B=64$; $4,096$ steps at $B=128$). Non-finite checkpoints trigger early stop (`diverged_at = T`) and right-censoring at $T_{\max} = 2^{26}$ if $\varepsilon^\star$ was not already crossed.
- **Non-target distractor conditions:**
  - `none` ($\alpha = 1.00$): 100% target documents.
  - `hmm` ($\alpha \in \{0.10, 0.25\}$): target mixed with its 4 disjoint-vocabulary HMM distractors; standard next-token cross-entropy over all documents in the batch.
  - `masked` ($\alpha \in \{0.10, 0.25\}$): identical token batches to `hmm`, with loss averaged **only** over target documents in each batch (`run25.batch_loss`), so distractor documents contribute zero gradient. Note that `(B=64, masked, alpha=0.25)` and `(B=16, none, alpha=1.00)` both have **exact 16 target documents in every batch**.

### 2.5 Smoke run, disclosed calibration pilot, and gated run registry

1. **GPU smoke check (`2` runs to $T = 2^{20}$, never analyzed):** One cheap path (`S`, `B = 128`, `none`, $\alpha = 1.00$, `0.25x`) and one masked small-batch path (`M`, `B = 16`, `masked`, $\alpha = 0.10$, `8x`), each trained on GPU and replay-verified (`verify26.py --smoke`).
2. **Disclosed calibration pilot (`48` runs to $T_{\text{pilot}} = 2^{24} = 16,777,216$ tokens; seed `26919`; concept `hmm_n032_p1`; `hmm` condition at $\alpha = 0.25$):**
   - Sweeps `2 sizes (S, M) x 3 batch sizes (16, 64, 128) x 8 learning-rate multipliers [0.25, 0.5, 1, 2, 4, 8, 16, 32]`.
   - **Frozen pilot selection rule:** For each `(size, B)`, among multipliers with finite `validation` code lengths at $T_{\text{pilot}} = 2^{24}$, pick $m_{\text{pilot}}(\text{size}, B)$ minimizing `validation` learning error $\varepsilon_{\text{learn, val}}(2^{24})$; ties within `0.005` bits/token go to the smaller multiplier. Recorded in `runs/pilot/pilot_selection.json` and `CKPT_exp26.md` before any gated shard starts.
3. **Gated grid (two subgrids sharing deduplicated `(size, target_id, B, condition, alpha, lr_multiplier, seed)` runs):**
   - **Subgrid A — Multi-Batch Critical-Batch Grid (`15` settings $\times 24$ runs = `360` runs):**
     Every `B in {16, 64, 128}` crossed with all `5` `(condition, alpha)` settings `[('none', 1.00), ('hmm', 0.25), ('hmm', 0.10), ('masked', 0.25), ('masked', 0.10)]`, run at `lr_multiplier = m_pilot(size, B)` across `2 sizes x 4 targets x 3 seeds (26101, 26202, 26303)`.
   - **Subgrid B — Extended Learning-Rate Grid at $B = 128$ (`10` settings = `240` runs before deduplication; `192` new runs when $m_{\text{pilot}}(\text{size}, 128) \in \{0.25, 4, 8, 16, 32\}$):**
     At $B = 128$, endpoint settings `('none', 1.00)` and `('hmm', 0.10)` crossed with all `5` explicit multipliers `[0.25, 4, 8, 16, 32]` (`0.25x` below Experiment 25's `0.5x` floor, `4x` Experiment 24/25 reference, `8x` Experiment 25 ceiling, and `16x, 32x` above `8x`). Deduplicating runs already in Subgrid A yields **`552` unique gated shards** (or `600` if $m_{\text{pilot}}(\text{size}, 128) \in \{0.5, 1, 2\}$, in which case $m_{\text{pilot}}$ also enters the available $B=128$ multiplier pool as reported).

---

## 3. Metrics and Measurement Contract

### 3.1 Primary and secondary metrics

- **Token-level learning error $\varepsilon_{\text{learn}}(T)$ (bits/token, range $[0, \infty)$, lower is better, reference $0$ = Bayes-optimal identification limit):**
  $$\varepsilon_{\text{learn}}(T) = \bar{\ell}_{\text{model}}(T) - \bar{\ell}_{\text{ref}}$$
  averaged over all 128 token positions on the `1,024` held-out `test` target documents (and separately on the `256` `validation` documents for $\varepsilon_{\text{learn, val}}$), where $\bar{\ell}_{\text{ref}}$ is the exact forward-algorithm oracle code length for `none` and `masked` ($\varepsilon_{\text{id}} = 0$) and the exact Bayes mixture code length under prior $(\alpha, (1-\alpha)/4, \dots)$ for `hmm`.
- **Primary metric — Data bill $T^\star$ (tokens, lower is better):** First token budget $T \in [2^{18}, 2^{26}]$ where held-out `test` $\varepsilon_{\text{learn}}(T) \le \varepsilon^\star = 0.10$ bits/token, log-log interpolated between adjacent checkpoints (`analyze24.tstar`). Status `0` = crossed, `+1` = right-censored at $2^{26}$ (including diverged runs that had not crossed), `-1` = left-censored at $2^{18}$.
- **Secondary metrics:** Optimizer step bill $S^\star = T^\star / (128 B)$; target-token bill $T^\star_{\text{target}} = \alpha T^\star$; complexity elasticity $e_K$; elasticity ratio $E = e_\alpha / e_K$; sensitivity at $\varepsilon^\star \in \{0.05, 0.20\}$; grid-edge selection counts; matched $\alpha B = 16$ difference $\ln(0.25 \cdot T^\star(64, 0.25, \texttt{masked})) - \ln T^\star(16, 1.00, \texttt{none})$; same-split vs validation-split LR selection comparison.

### 3.2 Pre-run measurement contract (`ml-research-practice.md` Step 1)

| Metric | Code path | Oracle model | Intended trained run | Degenerate uniform model ($p = 1/300$) | Masked-distractor invariance control |
|---|---|---|---|---|---|
| $\varepsilon_{\text{learn}}(T)$ (bits/tok) | `run26.py` -> `gpu_arm.code_lengths` | $0.000$ (`none`/`masked`), $0.000$ (`hmm` vs Bayes mix) | Falls from $\sim 2\text{–}6$ at $2^{18}$ to $< 0.10$ before $2^{26}$ | $\log_2(300) - h_{\text{oracle}} \approx 8.23 - 2.88 = 5.35$ bits/tok | Finite on target; $\gg 10$ bits/tok excess on distractors |
| $\ln T^\star$ (log tokens) | `analyze26.py` -> `A24.tstar` | Left-censored at $\ln 2^{18} = 12.48$ (`status = -1`) | Crosses in $[13.5, 18.0]$ (`status = 0`) | Right-censored at $\ln 2^{26} = 18.02$ (`status = +1`) | $\ln(0.25 T^\star(64, 0.25, \texttt{masked})) \approx \ln T^\star(16, 1.0, \texttt{none})$ when LR matches |
| $e_B(\alpha=1)$ | `analyze26.py` Tobit on $\ln B$ | $0$ (left-censored constant) | $\approx 0.65\text{–}0.85$ (step-limited) | $0$ (right-censored constant) | Approaches $1$ for $B \gg B_{\text{crit}}$, $0$ for $B \ll B_{\text{crit}}$ |

---

## 4. Statistical Estimators, Resampling, and Decision Gates

### 4.1 Primary estimators and independent second-fitter check

1. **Batch-size elasticity at $\alpha = 1$ (G1):** Pooled (`S` and `M` intercepts) censored-normal (Tobit) maximum likelihood (`analyze24.tobit`, BFGS from weighted least-squares start) on the `72`Subgrid A $\alpha = 1.00$ (`none`) runs across $B \in \{16, 64, 128\}$:
   $$\ln T^\star = \mu_{\text{size}} + e_B \ln B + e_K \ln n + \sigma \epsilon.$$
2. **Per-batch-size target-share elasticity $e_\alpha(\text{cond}, B)$ (G2, G4):** For each condition $\text{cond} \in \{\texttt{hmm}, \texttt{masked}\}$ and batch size $B \in \{16, 64, 128\}$, pooled (`S`, `M` intercepts) Tobit regression on Subgrid A runs of that `(cond, B)` plus shared `('none', 1.00, B)` (`72` runs per fit, $\alpha \in \{0.10, 0.25, 1.00\}$):
   $$\ln T^\star = \mu_{\text{size}} - e_\alpha \ln \alpha + e_K \ln n + \sigma \epsilon.$$
3. **Out-of-sample critical-batch law backtest (G3):** On `fit` batch size $B = 128$ (`hmm` + `none` Subgrid A runs), for each `(size, K)` (`4` strata, `18` fit runs per stratum), fit $\ln(T_0(128) + T_1 / \alpha)$ to per-share weighted mean $\ln T^\star_{\text{test}}$ via bounded nonlinear least squares (`T0, T1 > 0`). Zero-shot forecast every held-out `test` run $r$ at $B \in \{16, 64\}$ (`n = 144` held-out runs) under:
   - $\ln \widehat{T}^\star_{\text{step}}(B, \alpha) = \ln\!\big(T_0(128) \cdot (B / 128) + T_1 / \alpha\big)$
   - $\ln \widehat{T}^\star_{\text{tok}}(B, \alpha) = \ln\!\big(T_0(128) + T_1 / \alpha\big)$
   Compute censoring-aware log-residuals $e_r = \text{cens\_resid}(\ln \widehat{T}^\star_r, \ln T^\star_r, \text{status}_r)$ (`analyze24.cens_resid`), weighted root-mean-squared log-error $\text{RMSE}_{\text{step}}$ and $\text{RMSE}_{\text{tok}}$, and relative reduction $R_{\text{step vs tok}} = 1 - \text{RMSE}_{\text{step}} / \text{RMSE}_{\text{tok}}$.
4. **Extended learning-rate test at $B = 128$ (G5):** On Subgrid B (`B = 128`, `('none', 1.00)` and `('hmm', 0.10)` across `[0.25, 4, 8, 16, 32]`), inside each resample select per `(size, K, cond, alpha)` the multiplier minimizing weighted mean **validation** $\ln T^\star_{\text{val}}$ (ties to smaller multiplier), then fit pooled Tobit on **held-out test** $\ln T^\star_{\text{test}}$ for that `val-tuned` policy versus fixed `4x` reference (`48` test runs per fit), yielding $\Delta_{\text{LR}} e_\alpha(\texttt{hmm}, B=128) = e_\alpha(\texttt{hmm}, \text{val-tuned}) - e_\alpha(\texttt{hmm}, 4\times)$.
5. **Independent second-fitter parity:** Every Tobit point fit is independently refit from a zero start with `scipy.optimize.minimize(..., method='L-BFGS-B', ftol=1e-15, gtol=1e-10, maxiter=20000)` and every nonlinear $(T_0, T_1)$ fit is independently refit with Nelder-Mead; relative parameter differences must be $\le 10^{-4}$.

### 4.2 Uncertainty (`20,000` two-stage cluster bootstrap draws + every-seed rule)

- **Resampling unit:** Two-stage cluster bootstrap matching Experiments 24 and 25 — resample the `3` gated seeds (`26101, 26202, 26303`) with replacement, and independently resample the `2` targets within each complexity level ($n = 8$, $n = 32$) with replacement.
- **Draws and seed:** `20,000` bootstrap draws, deterministic PCG64 seed `26120126`. All validation-based policy choices (`choose_lr_val` in G5 and `fit` estimation of $(T_0, T_1)$ in G3) are re-executed inside every bootstrap draw using that draw's multiplicity weights. Degenerate draws are counted and reported, never silently dropped.
- **Interval type:** 95% percentile bootstrap interval (`[2.5th, 97.5th]` percentiles).

### 4.3 Pre-registered decision gates (`SUPPORTED` / `NOT_ESTABLISHED` / `NOT_SUPPORTED`)

All verdicts are reported at equal prominence. Each gate requires its point condition, 95% bootstrap CI condition, and every-seed point condition:

| Gate | Quantity (subtraction order stated) | `SUPPORTED` iff | `NOT_SUPPORTED` (falsified) iff | `NOT_ESTABLISHED` iff |
|---|---|---|---|---|
| **G1** | $e_B(\alpha=1)$ (log-token slope on $+\ln B$ at $\alpha = 1.00$) | Estimate $> 0.25$, 95% CI lower $> 0$, all 3 seeds $> 0$ | Estimate $\le 0.10$, 95% CI upper $< 0.25$, all 3 seeds $< 0.25$ | Neither `SUPPORTED` nor `NOT_SUPPORTED` |
| **G2** | $\Delta_B e_\alpha(\texttt{hmm}) = e_\alpha(\texttt{hmm}, B=16) - e_\alpha(\texttt{hmm}, B=128)$ | Estimate $\ge 0.10$, 95% CI lower $> 0$, all 3 seeds $> 0$ | Estimate $< 0.05$, 95% CI upper $< 0.10$, all 3 seeds $< 0.10$ | Neither `SUPPORTED` nor `NOT_SUPPORTED` |
| **G3** | $R_{\text{step vs tok}} = 1 - \text{RMSE}_{\text{step}} / \text{RMSE}_{\text{tok}}$ on held-out $B \in \{16, 64\}$ | Estimate $\ge 0.25$, 95% CI lower $> 0$, all 3 seeds $> 0$ | Estimate $\le 0$, 95% CI upper $< 0.10$, all 3 seeds $< 0.10$ | Neither `SUPPORTED` nor `NOT_SUPPORTED` |
| **G4** | $\Delta_B e_\alpha(\texttt{masked}) = e_\alpha(\texttt{masked}, B=16) - e_\alpha(\texttt{masked}, B=128)$ | Estimate $\ge 0.10$, 95% CI lower $> 0$, all 3 seeds $> 0$ | Estimate $< 0.05$, 95% CI upper $< 0.10$, all 3 seeds $< 0.10$ | Neither `SUPPORTED` nor `NOT_SUPPORTED` |
| **G5** | $\Delta_{\text{LR}} e_\alpha(\texttt{hmm}, 128) = e_\alpha(\texttt{hmm}, \text{val-tuned } 0.25\times\text{–}32\times) - e_\alpha(\texttt{hmm}, 4\times)$ | Estimate $\ge 0.05$, 95% CI lower $> 0$, all 3 seeds $> 0$ | 95% CI upper $< 0.05$ and all 3 seeds $< 0.05$ | Neither `SUPPORTED` nor `NOT_SUPPORTED` |

---

## 5. Predictions File

Before any smoke, pilot, or gated run executes, concrete point/range predictions and predicted gate verdicts for `G1–G5` are written to [`PREDICTIONS.md`](PREDICTIONS.md), and its SHA-256 hash is recorded in `state/PREDICTIONS_SHA256` before the launcher starts Stage 1.

---

## 6. Replay Verification (`verify26.py`)

- **Per shard (on its assigned GPU immediately after training):** Verifies all `DONE` file SHA-256 hashes, source and prep SHA-256 hashes, deterministic training-stream regeneration (`stream_sha256` and document counts), and `float64` checkpoint replay (`< 10^{-9}` bits/token max abs diff on both `test` and `validation` slices and per-position curves). Writes `VERIFIED` and retains only the final checkpoint ($2^{26}$, or last finite checkpoint if diverged) on disk to bound local scratch storage, preserving all intermediate checkpoint SHA-256s in `DONE` and `VERIFIED`.
- **Merged (CPU):** Regenerates concepts and certified ranks, verifies independent log-space forward oracle/mixture parity (`< 10^{-9}` bits), checks `VERIFIED` markers on every gated shard, reruns `analyze26.py` verifying exact point/verdict reproducibility, and verifies independent second-fitter agreement (`<= 10^{-4}`).

---

## 7. Hardware, GPU Assignment, and Budget Cap

- **Hardware:** `skampere1` (`8 x NVIDIA A100-SXM4-80GB`, `128` AMD EPYC 7543 CPU threads, `/lfs/skampere1/0` local scratch).
- **Strict GPU allowlist:** **GPUs `1, 2, 3, 4` ONLY** (`ALLOWED_GPUS="1 2 3 4"`; `SKIP_GPUS="0 5 6 7"`). GPUs `0, 5, 6, 7` carry other active jobs and are never touched; every child worker explicitly sets `CUDA_VISIBLE_DEVICES=<g>` with $g \in \{1, 2, 3, 4\}$.
- **Runtime knobs (`state/`):** `JOBS_PER_GPU=2`, `MAX_JOBS=8`, `MIN_FREE_MB=24000`, `MAX_UTIL=100` (re-read every cycle without restarting running workers; `touch state/STOP` halts new launches cleanly).
- **Hard budget cap:** **24.0 GPU-hours total** (tracked cumulatively across smoke + pilot + gated runs; expected from Experiment 13-GPU's committed A100 throughput of `1.26M tok/s` on `S` and `0.52M tok/s` on `M`: `~0.45` GPU-hours pilot + `~17.5` job-wall GPU-hours / `~11.0` card-hours across 4 GPUs = **`~2.8–3.8` wall-clock hours**, leaving $> 5$ GPU-hours headroom below the 24 GPU-hour cap). The autopilot enforces `BUDGET_CAP_GPU_HOURS=24` and halts new shard launches if cumulative GPU-hours ever reach the cap.

---

## 8. Disclosures and Deviations

*(None at protocol freeze. Pilot disclosure and any runtime deviations are recorded in `CKPT_exp26.md` and `runs/pilot/pilot_selection.json` without editing Sections 1–7 of this file.)*

**TLDR-end:** [the-difficulty-confound: Exp 26 protocol] Pre-registered protocol testing Experiment 25's step-limited dilution law $T^\star(B, \alpha) \approx S_0 L B + T_1/\alpha$ across batch sizes $B \in \{16, 64, 128\}$, target shares $\alpha \in \{0.10, 0.25, 1.00\}$, and extended learning rates `0.25x–32x` with leak-free `train`/`validation`/`test` splits, dedicated pilot seed `26919`, 20,000 two-stage bootstrap draws, and a 24 GPU-hour cap on `skampere1` GPUs 1–4.
