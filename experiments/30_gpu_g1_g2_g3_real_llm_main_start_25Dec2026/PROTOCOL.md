# Protocol: Experiment 30 — Real-LLM Main-Tier Suite (`g1` Hard-to-Easy, `g2` Cross-Domain Math→Poetry, `g3` Complexity vs. Alignment Elasticity)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/PROTOCOL.md>

**Pre-registration & consolidation provenance:** This file is a retrospective consolidation (created `12-28-2026`, Wave 5) of the three original experimental plans (`g1`, `g2`, `g3`), shared registry (`experiments/gpu/common/runs.py`), training loop (`experiments/gpu/common/train.py`), evaluation suite (`experiments/gpu/common/evals.py`), and numerical pass/fail gates pre-registered at commit `7c1f2195` on `10-18-2026` prior to any GPU run ([`experiments/gpu/README.md`](../gpu/README.md), [`g1/PLAN.md`](../gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/PLAN.md), [`g2/PLAN.md`](../gpu/g2_cross_domain_math_vs_poetry/PLAN.md), [`g3/PLAN.md`](../gpu/g3_llm_complexity_vs_alignment_elasticity/PLAN.md)), followed by the pilot learning-rate selection (`lr = 5e-6` for `Qwen/Qwen2.5-0.5B`) disclosed at commit `688944ea` on `10-19-2026` and executed from frozen checkout `a119c5d9d1bb18ec7b1f36d9928a9464486e80fd` (`11-29-2026`, [`experiments/gpu/CKPT.md`](../gpu/CKPT.md)).

## 1. Locked Experimental Setup

- **Base model:** `Qwen/Qwen2.5-0.5B` (`494M` parameters, Apache-2.0), full fine-tuning (`bf16` autocast with `fp32` master weights, gradient checkpointing).
- **Training budget & optimizer:** `610` steps × `32` sequences × `2,048` tokens = `39,976,960` (`40.0M`) tokens per trained run (`micro_batch = 8`, `grad_accum = 4`); AdamW ($\beta = (0.9, 0.95)$, weight decay `0.0`, gradient clip `1.0`), `10`-step linear warmup then constant `lr = 5e-6`.
- **Seeds, shared 49-run registry, & pilot calibration disclosure:** Seeds `0, 1, 2` plus `1` untrained `base` evaluation (`49` unique runs across `g1` [`16` runs], `g2` [`13` runs], and `g3` [`37` runs]; shared arms `E`, `H`, `N`, and `base` run once). **Calibration conditioning disclosure:** Per the `10-18-2026` shared-registry design (`experiments/gpu/common/suite.json` and `runs.py select-lr`), the `10M`-token `g1` pilot ran on `seed 0` and selected `lr = 5e-6` using step-`152` byte-weighted bits per byte (`bpb`) on `L1_heldout` and `L3_heldout` (`0.1344` and `0.3468`, mean `0.2406` vs `0.2408` at `1e-5`), and the `10M`-token `seeds3` check also trained `seeds 0, 1, 2`. Consequently, main-tier `seed 0` reuses the pilot's data-order seed index, and `L1_heldout` / `L3_heldout` readouts (`g3`) are conditional on that one-time `3`-candidate learning-rate selection (`GSM8K`, `MATH-500`, `HellaSwag`, `L2_heldout`, and `poetry_heldout` were not used by `select-lr`).
- **Decontaminated data manifest (`v1`):** SHA-256 `168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997` (exact filtering matrix per `experiments/gpu/common/prep_data.py`, archived in [`raw/data_manifest.json`](raw/data_manifest.json)):
  - `L1_gradeschool`: `134,422` train docs (`25,234` removed by `13`-word n-gram decontamination against all five math evaluation sets: `L1_heldout`, `L2_heldout`, `L3_heldout`, `gsm8k`, `math500`), held-out median solution length $K_{L_1} = 258.0$ tokens.
  - `L2_competition`: `155,050` train docs (`19,301` removed by `13`-word n-gram decontamination against the five math evaluation sets), $K_{L_2} = 286.5$ tokens.
  - `L3_olympiad`: `173,428` train docs (`10,397` removed by `13`-word n-gram decontamination against the five math evaluation sets), $K_{L_3} = 716.5$ tokens.
  - `web` (`FineWeb-Edu`): `149,000` train docs (exact-prefix hash decontaminated against `web_heldout`; `HellaSwag` is not `13`-word filtered against `web`).
  - `poetry` (`Gutenberg Poetry Corpus`): `95,748` 32-line train docs (`15` whole books held out for `poetry_heldout` plus exact-prefix hash decontamination).
- **Held-out evaluation splits (zero train/eval overlap):**
  - Generative accuracy (`steps 40, 160, 610` on `g1`/`g2` arms; `step 0` on `base`): `gsm8k` official `test` (`n = 1,319`), `math500` `test` (`n = 500` total; `n = 262` at Levels 4–5), greedy decoding up to `768` new tokens graded with `Math-Verify`; plus `hellaswag` `validation` (`n = 2,000`, length-normalized accuracy).
  - Byte-weighted bits per byte (`steps 5, 10, 20, 40, 80, 160, 320, 610` on all trained arms; `step 0` on `base`): `L1_heldout`, `L2_heldout`, `L3_heldout`, `poetry_heldout`, `web_heldout` (`n = 1,000` each), plus `gsm8k` and `math500`.
- **Hardware:** Stanford Sherlock `gpu` partition, `1 × NVIDIA H100 80GB HBM3` per run (`peak_gpu_gb = 39.72` GB), Python `3.12.1`, PyTorch `2.6.0+cu124`, `transformers 4.57.6`.

## 2. Frozen Pre-Registered Gates (Require `49/49` Completed Runs)

1. **`g1` Hard-to-Easy (`16` runs: `base` + `3` seeds × `{E, H, M, N, Hrep}`):**
   - **A1 (`E - H` on GSM8K at 40M):** `SUPPORTED` if $\ge +3.0$ pp, 95% item-bootstrap CI lower bound $> 0$, and all 3 seeds $> 0$; `FALSIFIED` if CI upper bound $< +1.0$ pp.
   - **A2 (`H - E` on MATH-500 L4–5 at 40M):** `SUPPORTED` if CI lower bound $> 0$ and all 3 seeds $> 0$; `FALSIFIED` if CI upper bound $< 0$.
   - **A_crossover:** Combines `A1` and `A2` (`NOT A LADDER` if both `SUPPORTED`; `LADDER` if `A1 FALSIFIED` and `A2 SUPPORTED`).
   - **A3a (`H` at best earlier checkpoint [steps `40, 160`] minus `H` at 40M [step `610`] on GSM8K; upward-biased by best-checkpoint selection per `g1/PLAN.md`):** `SUPPORTED` if $\ge +2.0$ pp, CI lower bound $> 0$, and all 3 seeds $> 0$; `FALSIFIED` if CI upper bound $< 0$.
   - **A3b (`H - Hrep` on GSM8K at 40M; jointly contrasts `15×` repetition and `2.5M`-token unique-pool cap vs. `40M` fresh `L3`):** `SUPPORTED` if $\ge +3.0$ pp, CI lower bound $> 0$, and all 3 seeds $> 0$; `FALSIFIED` if CI upper bound $< 0$.
2. **`g2` Cross-Domain Math→Poetry (`13` runs: `base` + `3` seeds × `{E, H, N, P}`):**
   - Transfer ratio $R_X = (\text{bpb}_{\text{base}} - \text{bpb}_X) / (\text{bpb}_{\text{base}} - \text{bpb}_P)$ on `poetry_heldout` (`n = 1,000`).
   - **B1 (`R_H`):** `SUPPORTED` if $R_H \le 0.10$ and 95% CI upper bound $< 0.25$; `FALSIFIED` if CI lower bound $> 0.25$.
   - **B2 (`R_H - R_E`):** `SUPPORTED` if 95% CI upper bound $\le 0.05$; `FALSIFIED` if CI lower bound $> 0.05$ and all 3 seeds $> 0.05$.
3. **`g3` LLM Complexity vs. Alignment Elasticity (`37` runs: `base` + `3` seeds × `3` levels × `4` shares $\alpha \in \{0.03, 0.10, 0.30, 1.00\}$):**
   - Tokens-to-half-gain $T^\star(k, \alpha, s)$ where $D(T) = \text{bpb}_{\text{base}}(k) - \text{bpb}(k, \alpha, s, T)$ first reaches $0.5 D_{\max}(k)$ (log-linear in $T$); OLS fit $\log T^\star = c + e_K \log K - e_\alpha \log \alpha$, $E = e_\alpha / e_K$.
   - **C1 (`M_K = T^\star(L_3, 1) / T^\star(L_1, 1)`):** `SUPPORTED` if $M_K \ge 2.0$ in every seed; `FALSIFIED` if $M_K \le 1.0$ in every seed.
   - **C2 (`E = e_\alpha / e_K`):** Read only if `C1 SUPPORTED` and censored fraction $\le 1/3$; `SUPPORTED` if $E > 1$ pooled and in every seed; `REVERSED` if $E < 1$ pooled and in every seed.

## 3. Interim Harvest & Non-Gating Rule (`18/49` Baseline on `12-28-2026`; Superseded by `21/49` on `12-29-2026`)

Per `experiments/gpu/README.md` (*"`analyze.py` warns and labels its output 'monitoring only' while runs are missing"*):
- While `< 49/49` runs are `DONE`, **every official plan-level 3-seed gate verdict (`A1`, `A2`, `A_crossover`, `A3a`, `A3b`, `B1`, `B2`, `C1`, `C2`) stays strictly `NOT_ESTABLISHED`** (`NOT_ESTABLISHED_PENDING_31_OF_49` at the `12-28-2026` `18/49` harvest in commit [`f0835577`](https://github.com/brando90/the-difficulty-confound/commit/f0835577); `NOT_ESTABLISHED_PENDING_28_OF_49` at the `12-29-2026` `21/49` harvest in [`raw/metrics_21of49.tar.xz`](raw/metrics_21of49.tar.xz)).
- Harvested runs are verified against all unique metric rows by [`verify30.py`](verify30.py) (`1,061` rows in the historical `18/49` snapshot at `f0835577`; `1,247` rows in the current [`raw/metrics_21of49.tar.xz`](raw/metrics_21of49.tar.xz)) and reported with both `10,000`-draw paired item/document-bootstrap 95% CIs (using the frozen `BOOT_SEED = 20261018` from `experiments/gpu/common/results.py`) and 3-seed Student-$t(2)$ 95% CIs (`t_{0.975, 2} = 4.302653`).
