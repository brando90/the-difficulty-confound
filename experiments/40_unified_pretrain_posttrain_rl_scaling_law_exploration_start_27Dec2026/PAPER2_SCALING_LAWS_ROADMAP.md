# Companion Paper 2 Roadmap: Unified Predictive Scaling Laws Across Pre-Training, Post-Training, and RL

**Date:** 12-27-2026  
**Motivation:** Experiment 40's exploratory cross-regime ablation shows that a single static scaling law over `(N, T)` misses the governing predictive variable in each lifecycle stage—and that the governing variable **changes cleanly by stage**. This warrants a dedicated standalone paper rather than crowding Paper 1 (`The Difficulty Confound`, ICML 2027).

## 1. Central Thesis for Paper 2
> **Lifecycle-Conditioned Predictive Scaling Laws:** Forecasting held-out capability requires different sufficient statistics at each training stage:
> - **Pre-Training:** $(N, T, K, \alpha, H_{\text{mix}})$ — alignment and mixture diversity (`+50.2%` RMSE cut, `R^2 = 0.719` on held-out `85M` in Exp 40).
> - **Post-Training SFT:** $(N, T, B, D_{m_0})$ — checkpoint-relative starting difficulty $D_{m_0}$ (`+22.8%` on heterogeneous histories, beating diversity and oracle exposure) plus batch-size step-floor scaling $S_0 L B + T_1/\alpha$ (`+80.5%–86.4%` on 3B LLMs).
> - **Verifiable-Reward RL (RLVR):** $(1 - \text{Acc}_0)(1 - e^{-r(N, G, D_{m_0}, \rho_{m_0})})$ — bounded headroom geometry (`+48.6%`, `R^2 = 0.655`), where additive diversity/difficulty terms fail due to ceiling saturation.

## 2. Proposed Pre-Registered Experimental Suite for Paper 2
1. **Real-Data Diversity × Scale Pre-Training Matrix (`0.1B -> 1.5B`):** Cross **Task2Vec / embedding-dispersion diversity** (connecting `brando90/beyond-scale-div-coeff`) with target share $\alpha$, batch size $B$, and token budget $T$ on real web + math + code mixtures, fitting held-out scale and held-out mixture extrapolation.
2. **Real-LLM Post-Training SFT Predictor (`Qwen2.5` + `Granite` + `Llama-3.2` `0.5B -> 7B`):** Predict held-out GSM8K / MATH-500 / HumanEval accuracy & NLL from cheap `64`-item starting-checkpoint probes $D_{m_0}$, mixture entropy $H(w)$, batch size $B$, and token budget $T$.
3. **Real-LLM RLVR Utility Scaling (`GRPO` / `Dr.GRPO`, connecting `brando90/rl-4-code-verification`):** Test headroom-bounded utility laws $(1 - \text{Acc}_0)(1 - e^{-r(N, C, G, \rho_0, H_{\text{prompt}})})$ across real math and Lean-4 code-verification environments, explicitly comparing prompt-pool diversity $H_{\text{prompt}}$ against rollout signal density $\rho_0$.
4. **Unified Allocation Regret Benchmark:** Evaluate all three stages on a common decision metric—**compute-allocation regret** (how much held-out performance is lost when choosing mixtures, batch sizes, or RL environments using the predictive law vs. an oracle).
