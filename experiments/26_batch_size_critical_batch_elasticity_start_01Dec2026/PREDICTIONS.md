# Pre-Run Predictions: Experiment 26 (`26_batch_size_critical_batch_elasticity_start_01Dec2026`)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/PREDICTIONS.md>

**As of:** 12-01-2026 (written immediately after `PROTOCOL.md` and **before** any smoke, pilot, or gated run of Experiment 26).
**Provenance:** Analytical projections computed (`no LLM, python on skampere1`) from Experiment 25's committed `tstar.csv` (`25_alpha_elasticity_diagnosis`) under the critical-batch step-plus-target-token model $T^\star(B, \alpha) = S_0 L B + T_1 / \alpha$.

---

## 1. Gate Verdict and Quantitative Predictions (`G1`–`G5`)

All quantities are evaluated on the held-out `test` split (`1,024` documents per target, `eval_seed = 20261020`), pooled over `S` (`3.16M` non-embedding params) and `M` (`25.22M` non-embedding params) across `3` fresh gated seeds (`26101, 26202, 26303`) and `4` targets (`hmm_n008_t1, t2`, `hmm_n032_t1, t2`), with 95% two-stage seed/target bootstrap intervals (`20,000` draws).

| Gate | Quantity (subtraction order in words) | Predicted point estimate | Predicted plausible range | Predicted verdict | Reasoning |
|---|---|---|---|---|---|
| **G1** | $e_B(\alpha=1.00)$: log-token slope on $+\ln B$ across $B \in \{16, 64, 128\}$ at $\alpha = 1.00$ | **+0.72** | `[+0.55, +0.88]` | **`SUPPORTED`** | At $\alpha = 1$, ~88%–95% of the $B=128$ token bill in Exp 25 is step-limited ($S_0 \approx 500\text{–}1250$ steps), so shrinking $B$ by $8\times$ ($128 \to 16$) should cut $T^\star(B, 1)$ by $\sim 4\times\text{–}5.5\times$. |
| **G2** | $\Delta_B e_\alpha(\texttt{hmm}) = e_\alpha(\texttt{hmm}, B=16) - e_\alpha(\texttt{hmm}, B=128)$ (`B=16` minus `B=128`) | **+0.38** | `[+0.22, +0.52]` | **`SUPPORTED`** | Over $\alpha \in \{0.10, 0.25, 1.00\}$, predicted $e_\alpha(\texttt{hmm})$ rises from $\approx 0.21$ at $B=128$ to $\approx 0.59\text{–}0.64$ at $B=16$ as $\alpha B$ drops below $B_{\text{crit}}$. |
| **G3** | $R_{\text{step vs tok}} = 1 - \text{RMSE}_{\text{step}} / \text{RMSE}_{\text{tok}}$ on held-out $B \in \{16, 64\}$ from $B = 128$ fit | **+0.68** | `[+0.45, +0.82]` | **`SUPPORTED`** | A fixed-token-floor null ($\widehat{T}^\star_{\text{tok}}$) overpredicts $B=16$ all-target bills by $\sim 5\times$ ($\Delta \ln T^\star \approx 1.6$), whereas scaling $T_0 \propto B$ ($\widehat{T}^\star_{\text{step}}$) removes that systematic offset zero-shot. |
| **G4** | $\Delta_B e_\alpha(\texttt{masked}) = e_\alpha(\texttt{masked}, B=16) - e_\alpha(\texttt{masked}, B=128)$ (`B=16` minus `B=128`) | **+0.40** | `[+0.25, +0.55]` | **`SUPPORTED`** | With zero distractor gradient, `masked` is governed purely by target documents per step $\alpha B$; predicted $e_\alpha(\texttt{masked})$ rises from $\approx 0.27$ ($B=128$) to $\approx 0.67\text{–}0.71$ ($B=16$). |
| **G5** | $\Delta_{\text{LR}} e_\alpha(\texttt{hmm}, B=128) = e_\alpha(\texttt{hmm}, \text{val-tuned } 0.25\times\text{–}32\times) - e_\alpha(\texttt{hmm}, 4\times)$ | **+0.03** | `[-0.03, +0.09]` | **`NOT_ESTABLISHED`** | `16x` should slightly speed up $\alpha = 1$ on `S` (and possibly `M`, whereas `32x` is expected to diverge or degrade on `M`), nudging $e_\alpha$ up modestly ($\sim +0.02\text{ to }+0.06$), likely straddling zero or staying near `0.05` rather than overturning the step-limited mechanism. |

---

## 2. Secondary Sanity and Control Predictions

1. **Pilot learning-rate behavior (`seed = 26919`, `hmm_n032_p1`, $\alpha = 0.25$, $T_{\text{pilot}} = 2^{24}$):**
   - Smaller batches ($B = 16$) will select equal or smaller multipliers ($1\times\text{–}4\times$) than $B = 128$ ($4\times\text{–}16\times$).
   - `32x` (`1.92e-2` peak LR on `M`, `3.20e-2` on `S`) is expected to diverge or show elevated loss on `M` and place the optimum strictly inside `[0.25x..32x]` (`< 32x`).
2. **Disjoint-HMM structure benefit across batch sizes:**
   - $e_\alpha(\texttt{masked}, B) - e_\alpha(\texttt{hmm}, B) > 0$ (~`+0.05` to `+0.10`) at all three batch sizes $B \in \{16, 64, 128\}$.
3. **Censoring at pilot-calibrated rates:**
   - Fewer than `5%` of Subgrid A runs will be right-censored at $T_{\max} = 2^{26}$, and `0%` will be left-censored at $T_{\min} = 2^{18}$.

**TLDR-end:** [the-difficulty-confound: Exp 26 predictions] Pre-registered calls recorded before any run: `G1, G2, G3, G4 SUPPORTED` ($e_B(\alpha=1) \approx +0.72$, $\Delta_B e_\alpha(\texttt{hmm}) \approx +0.38$, held-out $B$ law RMSE reduction $\approx 68\%$, $\Delta_B e_\alpha(\texttt{masked}) \approx +0.40$) and `G5 NOT_ESTABLISHED` ($\Delta_{\text{LR}} e_\alpha \approx +0.03$ across `0.25x–32x`).
