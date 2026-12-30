# Honest Project State, Target Venue (ICML 2027 vs. TMLR), and Award-Paper Assessment (12-30-2026, Wave 3)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/paper_latex_and_notes/icml2027/HONEST_ICML2027_AND_AWARD_ASSESSMENT_12-30-2026.md>

**As of:** 12-30-2026 (Wave 3). Subjective judgment, not a calibrated acceptance forecast.

## Direct answer

The project is **not** ready as a unified ICML 2027 submission, and it is **not** an award paper. True best path remains **TMLR for Track A** and, after Exp 30 reaches `49/49` plus a focused rewrite, a Track B+D ICML paper. Wave 3's pre-registered Exp 42 (`60/60`, freeze `961f1350`) asked whether one batch-scaled LR schedule would rescue SmolLM2-360M G4b. It did **not**: G4b `-103.6% [-134.5%, -78.1%]` `NOT_ESTABLISHED`, G4a `-140.0%` `NOT_ESTABLISHED`. Pre-registered `e_B=-0.076 [-0.097, -0.044]` is `NOT_ESTABLISHED`; `17/20` held-out `B=128` runs cross `Δ*` inside the first optimizer step, so that negative slope is checkpoint-resolution limited and is not a resolution-matched reversal of Exp 41 `e_B=+0.719`. That is useful counterevidence, not an Oral upgrade.

| Path | Score | Award |
|---|---|---|
| Unified ICML 2027 | **5.2/10** (borderline / weak) | — |
| Split Track B+D ICML 2027 | **6.2/10** | — |
| Track A TMLR | **7.4/10** (true strongest full-paper fit) | — |
| ICML Best/Outstanding Paper | **NO** | **NO** |

**`#1` blocker for the next wave:** harvest Exp 30 to `49/49` (Sherlock arrays `57067274` / `57067278`) so g2 B1/B2 and remaining g3 can leave `NOT_ESTABLISHED_PENDING_*`. Cluster already shows P seed 0 `DONE` (`22/49`); the archived receipt is still `21/49` until `metrics.jsonl` is packed.

## What Wave 3 added
- Exp 42 pre-registration before data, 60/60 gated runs, VERIFY42 PASS.
- Negative result with equal prominence: one sqrt-batch LR schedule does not restore SmolLM2-360M G4b or G4a. The negative `e_B` is disclosed as resolution-limited because `17/20` `B=128` runs cross within one step.
- Exp 30 remains incomplete at the archived 21/49 snapshot; remaining jobs were left queued.

## Remaining sinks
1. Prospective G4b still fails on MMLU SmolLM2-360M, now under both fixed LR (Exp 41) and one batch-scaled LR schedule (Exp 42).
2. Unified 8-page draft still compresses three tracks; Exp 30 is incomplete.
3. Award bar requires a clean parametric win plus finished 40M suite; neither is in hand.
