# Experiment 35 results: Carry-Marginal-Matched MLP and Causal Transformer Width × Budget Reversal Trajectories

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md>

**As of:** 12-25-2026. **Status:** COMPLETE (`VERIFY35 PASS`, 125/125 cells recomputed to `1e-9`; `test_exp35.py` 2/2 pass; 0 SHA-256 mismatches).
**Freeze commit:** `2a2939022ed729f92ecc443ab99a006a307a3669` (committed before any measured run).
**Data & splits:** Held-out `test` split (`n = 2,880` items = `720` per carry cell `(0,0), (1,0), (0,1), (1,1)` across `180` answer-matched sums; zero overlap with `7,200`-pair `train` sets; exact 50%/50% ones/tens carry marginals).
**Metric:** Pure compositional accuracy leads (`pure_low = acc({1,2}, q=0.1) - acc(3, q=0.1)`, `pure_high = acc(3, q=0.9) - acc({1,2}, q=0.9)`, in percentage points `pp`, higher = stronger exposure-aligned lead) and pure conditional-bits leads (`bits_pure_low`, `bits_pure_high`, bits/answer).
**Uncertainty:** 95% percentile intervals from paired seed-block bootstrap over `8` complete seeds (`20,000` draws, `rng = 20261225`, `p-val = n/a`).
**Models, harness & hardware:** Custom PyTorch `2.5.1+cu124` runner (`run35.py`, no LLM) on 4 SNAP `mercury2` NVIDIA RTX A4000 GPUs (`0, 3, 4, 5`; `13m47s` wall-clock; GPUs verified back at `1 MiB / 0%` afterward).

## Bottom Line

All four pre-registered gates (**G1, G2, G3, G4**) are **`SUPPORTED`**:

1. **Causal autoregressive transformers show a pure budget-window shift with NO amplitude collapse at large width (`G1` & `G2` `SUPPORTED`):** Across `d_model in {32, 64, 96, 128, 384}`, peak mean pure compositional alignment stays flat at **`45.36, 52.85, 57.62, 57.55, 57.32 pp`**, while peak step shifts monotonically earlier (`450, 200, 150, 150, 100`; Spearman $\rho = -0.975$). Even the largest transformer (`d_model = 384`) strongly clears the 10-point bar at steps `50–150`, peaking at step `100` with **`46.44 [39.73, 54.13]` / `68.20 [59.42, 76.43]` pp**. Pooled across widths, the frozen 10-point gate passes at steps `150–450` (step `300`: **`15.24 [12.78, 18.00]` / `15.18 [13.18, 17.41]` pp**, matching Study 11's frozen `15.67 / 15.70 pp`) and fails from step `600` onward (step `1,500`: **`4.06 [1.47, 7.43]` / `0.85 [0.48, 1.27]` pp**, mechanistically explaining Study 10's near-ceiling null!).
2. **Carry-marginal-matched MLPs (Study 06, Arm A) replicate the width-shifted finite window — and width `384` clears 10 pp early (`G3` `SUPPORTED`):** Peak step falls strictly monotonically across widths `32, 64, 96, 128, 384`: **`3000, 1500, 1000, 500, 100`** (Spearman $\rho = -1.000$). Unlike Exp 34's answer-matched width 256 (peak `8.81 pp`), carry-matched width `384` passes the 10-point bar at steps `50–300`, peaking at step `100` with **`25.08 [21.56, 28.54]` / `23.45 [20.91, 25.83]` pp** (`align = 24.26 pp`). Pooled alignment drops sharply from step `3,000` (`22.19 / 17.44 pp`, matching Study 06's frozen `22.35 / 17.74 pp`) to step `15,000` (`4.47 / 1.92 pp`; difference `align(3000) - align(15000) = +16.62 [+14.20, +18.74]` pp).
3. **Positive-direction persistence at final step (`G4` `SUPPORTED` on both arms, accuracy and bits):** At step `15,000` (Arm A), pooled pure leads remain strictly positive (`4.47 [3.61, 5.24]` / `1.92 [1.59, 2.28]` pp; bits `0.643 [0.536, 0.741]` / `0.156 [0.120, 0.193]`). At step `3,000` (Arm B), pooled pure leads also stay strictly positive (`1.60 [1.12, 2.08]` / `0.45 [0.27, 0.65]` pp; bits `0.117 [0.085, 0.154]` / `0.023 [0.014, 0.033]`).

![Experiment 35 width x budget trajectories](exp35_width_budget_trajectories.png)

## Pre-Registered Gates (Equal Prominence)

| Gate | Arm & Criterion | Measured Result [95% CI] | Verdict |
|---|---|---|---|
| **G1** | Arm B (Transformer): pooled gate passes at step 300, fails at step 1500, peak-step Spearman $\rho \le -0.80$ | Step 300: `15.24 / 15.18` pp (PASS); Step 1500: `4.06 / 0.85` pp (FAIL); $\rho = -0.975$ | **SUPPORTED** |
| **G2** | Arm B (Transformer `d_model=384`): passes per-width 10-pp gate at $\ge 1$ checkpoint | Passes at steps `[50, 100, 150]`; peak at step `100`: `46.44 [39.73, 54.13]` / `68.20 [59.42, 76.43]` pp | **SUPPORTED** |
| **G3** | Arm A (Study 06 MLP): widths `32..128` pass $\ge 1$ step, $\rho \le -0.80$, `align(3000) - align(15000)` lower CI $>0$ | All 5 widths pass (incl. `384` at steps `50–300`); $\rho = -1.000$; diff `+16.62 [+14.20, +18.74]` pp | **SUPPORTED** |
| **G4** | Final-step positive direction (95% lower CI $>0$ on both mixtures) | Arm A (15,000): acc `4.47 / 1.92` pp, bits `0.643 / 0.156`; Arm B (3,000): acc `1.60 / 0.45` pp, bits `0.117 / 0.023` | **SUPPORTED** |

## Peak Reversal by Width (Descriptive Peaks; 95% Seed-Block Bootstrap CIs)

| Arm | Width | Peak Step | Mean Align (pp) | `pure_low` [95% CI] (pp) | `pure_high` [95% CI] (pp) | Passing Steps ($\ge 10$ pp) |
|---|---:|---:|---:|---|---|---|
| **A (MLP)** | 32 | 3,000 | 48.34 | 52.58 [42.50, 61.84] | 44.10 [37.02, 49.61] | 750–5,000 |
| **A (MLP)** | 64 | 1,500 | 55.32 | 53.98 [49.76, 57.58] | 56.65 [50.57, 61.88] | 200–3,000 |
| **A (MLP)** | 96 | 1,000 | 55.52 | 52.89 [47.66, 58.60] | 58.15 [53.51, 63.02] | 100–2,000 |
| **A (MLP)** | 128 | 500 | 50.20 | 45.67 [42.51, 48.62] | 54.73 [50.79, 58.03] | 100–2,000 |
| **A (MLP)** | 384 | 100 | 24.26 | 25.08 [21.56, 28.54] | 23.45 [20.91, 25.83] | 50–300 |
| **B (Transf.)** | 32 | 450 | 45.36 | 48.46 [37.65, 59.47] | 42.27 [30.13, 54.03] | 450–600 |
| **B (Transf.)** | 64 | 200 | 52.85 | 54.10 [48.53, 59.25] | 51.61 [42.60, 61.90] | 150–300 |
| **B (Transf.)** | 96 | 150 | 57.62 | 60.77 [56.17, 65.27] | 54.47 [45.58, 63.06] | 150–200 |
| **B (Transf.)** | 128 | 150 | 57.55 | 53.42 [44.71, 61.30] | 61.68 [53.53, 69.38] | 100–200 |
| **B (Transf.)** | 384 | 100 | 57.32 | 46.44 [39.73, 54.13] | 68.20 [59.42, 76.43] | 50–150 |

## Caveats

- Runs executed on CUDA (`torch 2.5.1+cu124`, RTX A4000) and used a distinct per-width minibatch generator seed offset (`seed + 30000 + int(round(q * 1000)) + width`) relative to Studies 06 and 11, causing small ~0.2–0.5 pp parity differences at reference steps (`22.19/17.44` vs `22.35/17.74` pp in Study 06; `15.24/15.18` vs `15.67/15.70` pp in Study 11; recorded in [repro_check35.json](repro_check35.json)); all qualitative and gate verdicts agree.
- Scope remains exact 3-digit addition on small MLPs and 2-layer causal transformers; real-LLM behavior is tested separately in Experiment 30 (`experiments/gpu/`).
- Peak steps are read on a fixed discrete checkpoint grid with pointwise 8-seed block intervals.

**TLDR-end:** [the-difficulty-confound: Exp 35] All four pre-registered gates (G1–G4) SUPPORTED (`VERIFY35 PASS`, 125/125 cells to `1e-9`): on causal transformers, peak pure reversal amplitude does not shrink with width (`57.32 pp` at `d_model=384`, step `100`), only its finite training window shifts earlier (`rho = -0.975`), unifying Study 11 (`step 300`) and Study 10 (`step 1500`); carry-matched MLPs show the same strict window shift (`rho = -1.000`) with width `384` clearing 10 pp at steps `50–300`.
