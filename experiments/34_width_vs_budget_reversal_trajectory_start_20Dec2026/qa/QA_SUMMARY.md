# Exp 34 QA summary

Round 1 (read-only, run on Brando's Mac in `~/tdc_exp34_qa`):
- Vals Codex (`qa_vals_codex_r1.md`): **FAIL**, 3 must-fix.
- Personal Codex (`qa_personal_codex_r1.md`): **PASS WITH FIXES**, 6 must-fix.
- Cursor Agent (`qa_cursor_r1.md`): stalled, output file empty (0 bytes).
- Stanford Claude and Vals Claude: hit their 5-hour / spend limits, no review.

Must-fix items and how they were handled:
1. **Raw-file provenance / reproduction receipt (both reviewers).** The reviewers compared the `runs/` folder of the Mac rerun, which was still being written and which does not reproduce archive 03 exactly (Mac receipt: 2,544 prediction mismatches, REPRO_PASS false). The published tables come from the box run (torch 2.15.0+cpu). `verify34.py` re-reads those box `runs/` files and the committed archive-03 files: 240 cells, 0 prediction mismatches, 0.0 bits difference, 0 table mismatches, VERIFY PASS. `RUNS_SHA256.txt` pins the SHA-256 of all 1,680 box files. The Mac result is disclosed in results.md and saved in `mac_replay/`.
2. **Full archive-03 gate (both).** `extra34.py` now also requires both point gaps positive at each of the five widths. None of the 21 step decisions changed.
3. **Inconsistent width-256 peak intervals (both).** results.md now uses the main-table intervals everywhere: 9.07 [7.60, 10.36] / 8.56 [6.84, 10.26].
4. **"Transient" / "shrinks toward zero" wording (both).** Replaced: the claim is now that the 10-point reversal occurs only inside a finite window of measured checkpoints at widths 32-128 and at no measured checkpoint at width 256, while positive accuracy gaps persist at 30,000. No convergence or capacity ceiling is claimed.
5. **Pointwise intervals and post-hoc peak selection (personal Codex).** Added to Caveats; the width-256 peak is described as descriptive because its intervals include 10.
6. **Bits 8/8 seed claim (personal Codex).** `bits_seeds34.py` counts bits signs per seed from the raw files (`bits_seed_counts34.csv`): every cell from step 75 to 30,000 has 8/8 seeds positive on both bits contrasts.

Nice-to-have items adopted: peak of mean alignment vs E_low peak labelled; width-128 miss at 3,000 (8.60 / 8.27) stated; analysis conditional aligned with the protocol wording.

Verification after fixes: `python verify34.py <archive03>/expt_v1/results` -> VERIFY PASS, exit 0.
