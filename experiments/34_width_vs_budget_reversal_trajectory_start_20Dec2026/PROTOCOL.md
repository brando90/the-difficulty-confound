# Exp 34 protocol: is the largest-width collapse of the addition reversal a capacity effect or a training-budget effect?

Written 12-20-2026 ~22:45 CT, before any new (non-frozen-checkpoint) evaluation was run. Disclosed: the committed archive 03/04/06 tables at the frozen checkpoints 300, 1000 and 3000 were inspected first (Exp 32 already reports the 3000 values); they show the width-32 lead growing from 300 to 3000 steps and widths >= 96 peaking at or before 1000. Nothing between or beyond those checkpoints has been seen.

## Setup
Exact replay of archive 03 (`03_answer_matched_alignment`): same data, split, answer matching, warm start (500 steps on q=0.5), optimizer (AdamW lr 1e-3, wd 1e-4, batch 256), same 8 seeds, same 5 widths {32, 64, 96, 128, 256}. Only endpoint mixtures q in {0.1, 0.9}. Training continues to 30,000 updates; test-split predictions are saved at updates 10, 20, 30, 50, 75, 100, 150, 200, 300, 450, 650, 1000, 1500, 2000, 3000, 4500, 6500, 10000, 15000, 20000, 30000.

Reproduction check (must pass): at updates 300, 1000, 3000 the replayed test predictions equal the committed archive-03 predictions item by item, and bits agree to <= 1e-6, for all 8 x 5 x 2 = 80 cells.

## Measures
Per seed, width, step: E_low = acc(no-carry, q=.1) - acc(two-carry, q=.1); E_high = acc(two-carry, q=.9) - acc(no-carry, q=.9), in points. Per-width gate "passes" at a step when BOTH seed means are >= 10 points and BOTH seed-block bootstrap 95% lower bounds are > 0 (20,000 draws, rng 20261220). Also report bits-per-answer leads (same contrasts on mean conditional bits) and stratum accuracies.

## Pre-stated readings
- **Budget/learning-stage reading supported** if width 256 passes the per-width gate at some step < 300, AND width 32 fails the per-width gate at 30,000 (both leads < 10 or a lower bound <= 0) after passing at 3,000. Then the width trend is mostly where each width sits on its own learning curve at the frozen 3,000-step budget.
- **Capacity reading supported** if width 256 never passes the per-width gate at any step from 10 to 30,000, AND width 32 still passes at 30,000.
- **Mixed / boundary** otherwise (e.g. large width passes early but small width keeps the reversal at 30,000: the reversal is transient only for larger widths; or large width never reaches 10 points but small width loses it).
- Secondary: step of peak mean alignment A = (E_low + E_high)/2 per width; whether peak step falls with width.

Exploratory, not a frozen gate of the paper; no paper gate is re-decided.
