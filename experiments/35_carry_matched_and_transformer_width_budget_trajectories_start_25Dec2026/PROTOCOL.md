# Experiment 35 Protocol: Carry-Marginal-Matched MLP and Causal Transformer Width × Budget Reversal Trajectories

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md>

**Frozen before any measured run (12-25-2026).**

## 1. Scientific Question

Experiment 34 traced width × training budget only on Study 03 (answer-matched feedforward MLPs, widths 32–256, steps 10–30,000), finding a `MIXED / BOUNDARY` regime: widths 32–128 pass the per-width 10-point reversal bar only inside finite windows that move earlier with width, while width 256 never passes (peak mean 8.81 pp at step 100). Two critical questions remain open for Track A:

1. **Carry-marginal-matched MLPs (Arm A, Study 06 setup):** Does the same finite-window / largest-width boundary hold when per-column carry rates (50% ones, 50% tens) are matched in addition to exact answer histograms?
2. **Causal autoregressive transformers (Arm B, Studies 10–11 setup):** Does tracing widths 32–384 across steps 50–3,000 on a single trajectory mechanistically unify Study 11 (calibrated `T_pre = 300`, pooled pure reversal 15.67 / 15.70 pp `SUPPORTED`) and Study 10 (`T_pre = 1,500`, near-ceiling at widths 64–384, all 5 gates `NOT_ESTABLISHED`), and does the largest transformer width (`d_model = 384`) clear the 10-point pure reversal bar at an earlier step?

## 2. Locked Designs

### Arm A: Carry-Marginal-Matched Feedforward MLP Trajectory (Study 06 Setup)
- **Data & splits:** Identical to `experiments/archive/06_compositional_carry_marginal_matched/expt_v1/config.json` (`digits = 3`, `split_seed = 20261026`, `180` eligible sums, `7,200` train pairs/mixture with exact 50%/50% ones/tens carry rates, `2,880` held-out `test` items = `720` per cell `(0,0), (1,0), (0,1), (1,1)`). Zero train/test overlap.
- **Models & optimization:** Two-hidden-layer ReLU MLP, `widths = [32, 64, 96, 128, 384]`, `seeds = [6101, 6202, 6303, 6404, 6505, 6606, 6707, 6808]`, `warmup_steps = 500` on `q = 0.5`, then endpoint mixtures `q in {0.1, 0.9}` with AdamW (`lr = 1e-3`, `weight_decay = 1e-4`, `batch_size = 256`).
- **Checkpoints (13 steps, 80 trajectories = 8 seeds × 5 widths × 2 mixtures):**
  `[50, 100, 200, 300, 500, 750, 1000, 1500, 2000, 3000, 5000, 10000, 15000]`.
- **Reference parity check:** Compare `step = 3000` pooled pure leads against Study 06's frozen `22.35 / 17.74 pp` (note: CUDA/platform float differences are recorded transparently in `repro_check35.json`, as in Exp 34).

### Arm B: Causal Autoregressive Transformer Trajectory (Studies 10–11 Setup)
- **Data & splits:** Identical to `experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/config.json` (`digits = 3`, `split_seed = 20261111`, `180` eligible sums, `7,200` train pairs/mixture with exact 50%/50% ones/tens carry rates, `2,880` held-out `test` items). Zero train/test overlap.
- **Models & optimization:** `AdditionTransformer` (2 layers, 4 heads, causal self-attention, MSB-first greedy decoding), `widths = [32, 64, 96, 128, 384]`, `seeds = [11101, 11202, 11303, 11404, 11505, 11606, 11707, 11808]`, trained from scratch on `q_pre in {0.1, 0.9}` with AdamW (`lr = 1e-3`, `weight_decay = 1e-4`, `batch_size = 256`).
- **Checkpoints (12 steps, 80 trajectories = 8 seeds × 5 widths × 2 mixtures):**
  `[50, 100, 150, 200, 300, 450, 600, 900, 1200, 1500, 2000, 3000]`.
- **Reference parity check:** Compare `step = 300` pooled pure leads against Study 11's frozen `15.67 / 15.70 pp` and `step = 1500` against Study 10's near-ceiling behavior (`repro_check35.json`).

## 3. Metrics & Uncertainty

- **Pure compositional accuracy leads (percentage points, `pp`; higher = stronger exposure-aligned lead):**
  - `pure_low = 100 * (acc(cells {1,2}, q=0.1) - acc(cell 3, q=0.1))` (isolated single-carry minus cascading two-carry after single-carry-heavy training)
  - `pure_high = 100 * (acc(cell 3, q=0.9) - acc(cells {1,2}, q=0.9))` (cascading two-carry minus isolated single-carry after two-carry-heavy training)
- **Pure conditional-bits leads (bits/answer; positive = unfavored cell costs more bits):**
  - `bits_pure_low = bits(cell 3, q=0.1) - bits(cells {1,2}, q=0.1)`
  - `bits_pure_high = bits(cells {1,2}, q=0.9) - bits(cell 3, q=0.9)`
- **Uncertainty:** 95% percentile intervals from paired seed-block bootstrap over the `8` complete seeds (`20,000` draws, `rng = 20261225`, `p-val = n/a`).
- **Per-width 10-point gate (exploratory adaptation of frozen bar):** Both `pure_low` and `pure_high` seed means `>= 10.0 pp` AND both 95% lower bounds `> 0`.
- **Pooled width-averaged gate (matching frozen Study 06/11 rule):** Width-averaged `pure_low` and `pure_high` `>= 10.0 pp`, both 95% lower bounds `> 0`, and positive seed-mean at all 5 widths.

## 4. Pre-Registered Gates (Equal Prominence)

- **G1 (Transformer finite window unifies Studies 11 & 10):** `SUPPORTED` iff on Arm B: (a) pooled pure gate passes at `step = 300` and fails by `step = 1500`, AND (b) peak mean alignment `(pure_low + pure_high)/2` step is monotonically non-increasing with width (Spearman $\rho \le -0.80$ across the 5 widths).
- **G2 (Transformer largest-width `d_model = 384` peak):** `SUPPORTED` iff `d_model = 384` passes the per-width 10-point pure gate at `>= 1` checkpoint in `[50..3000]`; `NOT_ESTABLISHED` otherwise (separating budget-window shift from capacity attenuation on transformers).
- **G3 (Study 06 carry-matched MLP finite-window replication):** `SUPPORTED` iff on Arm A: (a) every width in `{32, 64, 96, 128}` passes the per-width 10-point pure gate at `>= 1` checkpoint, (b) peak-alignment step is monotonically non-increasing across `{32, 64, 96, 128, 384}` (Spearman $\rho \le -0.80$), AND (c) by `step = 15,000`, pooled mean alignment is strictly lower than at `step = 3,000` (95% CI of `align(3000) - align(15000)` above `0`). Width `384` per-width pass/fail is reported with equal prominence.
- **G4 (Positive-direction persistence at final step):** Evaluated separately for Arm A (`step = 15,000`) and Arm B (`step = 3,000`): `SUPPORTED` iff pooled `pure_low` and `pure_high` (and/or `bits_pure_low` and `bits_pure_high`) both have 95% lower bounds `> 0`.

## 5. Compute & Verification

- **Hardware:** SNAP `mercury2` free NVIDIA RTX A4000 GPUs (16 GB, `compel_exp06/venv/bin/python`, PyTorch `2.5.1+cu124`), working directory `/tmp/tdc_exp35` (zero writes to full `/lfs/mercury2/0`). Cap: 30 minutes wall-clock.
- **Verification:** Independent plain-Python `verify35.py` (no shared analysis code) recomputing all seed means, pooled leads, and gate verdicts from raw per-cell JSONL/CSV outputs; `test_exp35.py` unit tests; `ARTIFACT_SHA256.json`.
