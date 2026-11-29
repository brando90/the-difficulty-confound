# The Difficulty Confound — Doctor of Philosophy (PhD) Defense Style Deck (`11-29-2026`)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/slides/phd_defense_style_11-29-2026/README.md>

**As of:** `11-29-2026` (`main` @ [`fa1b81f3`](https://github.com/brando90/the-difficulty-confound/commit/fa1b81f39eabe8ad2037f2ee6f227cc1e5ba69d3))

**TLDR:** 18-slide Stanford PhD-defense-style summary deck (**13 main slides + 5 defense backup slides `BACKUP · 1/5`–`5/5`**) covering the archived Transactions on Machine Learning Research (TMLR) 3-digit addition series (`Archive Expts 01–11`), the follow-up complexity-versus-alignment and shared-structure series (`16` studies: `Expts 11–25` including `22b` and `archive/16`), and the real large language model (LLM) graphics processing unit (GPU) `g1` pilot/3-seed re-grade. All `NOT_ESTABLISHED` / `NOT_SUPPORTED` gates and boundary caveats are retained with equal prominence.

## Deliverables

- Editable PowerPoint deck: [`the-difficulty-confound-slides-11-29-2026.pptx`](the-difficulty-confound-slides-11-29-2026.pptx)
- Synchronized Portable Document Format (PDF) export: [`the-difficulty-confound-slides-11-29-2026.pptx.pdf`](the-difficulty-confound-slides-11-29-2026.pptx.pdf)
- Synchronized text/notes mirror: [`the-difficulty-confound-slides-11-29-2026.pptx.md`](the-difficulty-confound-slides-11-29-2026.pptx.md)
- Reproducible generator & assets: [`build_slides.py`](build_slides.py) and [`assets/`](assets/)

## Google Slides Delivery Status: `PENDING_GOOGLE_AUTH`

- Checked `gdrive readonly info 1ixidxjqOkpc2bT53rRk-DP-kBwbZMoL6` on `11-29-2026`: returned `no credentials found` (no active Google Drive / Slides OAuth session in this workspace).
- Once authenticated (`gdrive auth login` or Google Drive/Slides plugin sign-in), upload directly to Google Slides and enable link-viewer sharing:

```bash
gdrive mutate upload slides/phd_defense_style_11-29-2026/the-difficulty-confound-slides-11-29-2026.pptx \
  --mime-type "application/vnd.google-apps.presentation"
# Then capture <FILE_ID> from the JSON output and grant viewer access by link:
gdrive mutate share <FILE_ID> --type anyone --role reader
```

## Slide Index (13 Main + 5 Defense Backup)

### Main Talk (Slides 1–13)
1. **Title** — *The Difficulty Confound: Training Exposure, Complexity, and Shared Structure* (`11-29-2026`, `main @ fa1b81f3`).
2. **Part 1 · Why It Matters** — Confounding intrinsic demand with training history across 28 studies (`11` addition + `16` complexity/structure + `GPU g1`) with 0 train/test overlap.
3. **Part 2 · Ranking Reversals (`Archive Expts 03, 06, 10, 11`)** — Exposure reverses carry-stratum difficulty under answer matching, 50%/50% carry matching, and short-horizon causal transformers (`T_pre = 300`), vs. `Expt 10` saturation.
4. **Part 2 · Online MDL & 0/1 RLVR (`Archive Expts 05, 07, 08, 11`)** — Prequential online minimum description length (MDL) cost and reinforcement learning with verifiable rewards (RLVR) gain reverse in multilayer perceptrons (MLPs) while protecting mastered controls; transformer limits retained.
5. **Part 2 · Forecasting & Structural Repairs (`Archive Expts 03–09, 11`)** — Starting-loss probes cut held-out root mean squared error (RMSE) 19%–57% only under heterogeneous histories (`<4%` after shared warmup); monotone ridge and headroom cap repairs.
6. **Part 3 · Framework & Proxy Check (`Expts 11–25, archive/16`)** — Crossing computable complexity `K` with hand-set alignment `α`; negative pre-data proxy checks (`Expts 14, 15`: Task2Vec `≠ K`, `α_hat_c` flat on deterministic finite automata [DFAs]).
7. **Part 3 · Complexity vs. Alignment Scaling (`Expt 13-GPU, Expt 16b`)** — Scale cuts `M_K` (`G6`), while censoring-aware Tobit crossing and 8-digit `Expt 16b` put `E ≈ 1`.
8. **Part 4 · Non-Target Similarity Cliff (`Expt 24`, 918 Runs)** — 80% state sharing (`copy20`) cuts `e_α` and `e_K` proportionally, while `copy50` acts like `family`/`disjoint` (linear law raises `copy50` RMSE by 29%, relative cut `−29%`).
9. **Part 4 · Dilution Mechanism (`Expt 25`, 2,880 Runs)** — Masked zero-gradient distractors still give `e_α = 0.438`, revealing an optimizer-step floor `T0` plus slight real hidden Markov model (HMM) transfer and an `α = 0.2` hinge.
10. **Part 4 · Real Images & Text (`Expts 22, 22b`)** — Shuffled maps yield `~0` transfer (`P1`), structure beats gzip (`P3`), and CIFAR-100 Vision Transformer (ViT) margin `ρ ≈ 0.49` falls below `0.6` (`P2 NOT_SUPPORTED`).
11. **Part 4 · Real-LLM Pilot (`GPU g1` 3-Seed Re-Grade)** — `hard-only (H) − Base = +15.06` percentage points (`pp`) at learning rate (`LR`) `5e-6`, `easy-only (E) − H` sign flips with LR (`-0.94` vs. `+1.87 pp`), format condition `F` collapsed, `40.0M`-token `g1–g3` main tier unrun.
12. **Synthesis** — Supported claims vs. all retained `NOT_ESTABLISHED` / `NOT_SUPPORTED` gates and open gaps across all three tracks.
13. **Conclusions & Next Steps** — `Expt 26` step-floor / LR-ceiling follow-up, `GPU g1–g3` 40M-token main tier, TMLR manuscript + Paper 2.

### Defense Backup Summary (`BACKUP · 1/5`–`5/5`, Slides 14–18)
14. **Backup 1/5** — Four executive takeaways (no raw result tables).
15. **Backup 2/5** — Main Result 1: TMLR 3-digit addition reversals, probe forecasts, structural repairs, and retained failures (`Archive Expts 01–11`).
16. **Backup 3/5** — Main Result 2: Complexity vs. alignment (`Expts 13-GPU, 16b`), similarity cliff (`Expt 24`), and step floor (`Expt 25`).
17. **Backup 4/5** — Main Result 3 & Boundaries: Real-data transfer (`Expts 22, 22b`) and real-LLM `GPU g1` LR sensitivity / caveats.
18. **Backup 5/5** — Verified related work (`02_related_work.tex` / `references.bib`) & novelty separation (TMLR `Archive 01–11` vs. follow-up `11–25`).

## Rebuild & Sync Commands

```bash
uv run --with python-pptx --with matplotlib --with pillow python3 slides/phd_defense_style_11-29-2026/build_slides.py
python3 -m zipfile -t slides/phd_defense_style_11-29-2026/the-difficulty-confound-slides-11-29-2026.pptx
python3 ~/agents-config/scripts/sync_slide_decks.py slides/phd_defense_style_11-29-2026/the-difficulty-confound-slides-11-29-2026.pptx
python3 ~/agents-config/scripts/sync_slide_decks.py --check
```
