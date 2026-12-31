# Experiment 30 · Wave 4 checkpoint (12-30-2026)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/CKPT_wave4.md>

Created: 12-30-2026 22:08 CST
Last updated: 12-30-2026 23:03 CST

## Goal
Measure cross-domain transfer at fixed training budget, preserving all frozen gates.
## What ran
Codex (personal-codex / codexd), sole writer and notifier. Sherlock arrays 57067274 and 57067278 already submitted at a119c5d9. No new training, paid spend cap $0.00. Temporary checkout ~/.worktrees/the-difficulty-confound/wave4-12302026 from ~/the-difficulty-confound, cleanup by Codex.
## Results
[22/49 verified](wave4/inventory.json), 1,312 unique rows, no failed runs. [Wave 4 ledger](wave4/results.md).
## Stuck / blocked
At 22:47:11 CST the final receipt showed 27 tasks pending priority on Sherlock arrays `57067274_[44-45,47-48%8]` and `57067278_[7-8,15-35%8]`. Poll cutoff 22:49 CST. No duplicate submissions.
## Next steps
[p 8/10] Harvest every newly completed run into an unused directory with `python3 wave4/harvest.py "$(mktemp -d)/raw"` from this experiment folder. See [original final commands](CKPT_exp30.md).
Registry status at 22:47 CST showed 22/49 DONE and zero claims without DONE. Check with

    sherlockctl exec 'cd "$SCRATCH/tdc_gpu" && venv_py312_torch260/bin/python the-difficulty-confound/experiments/gpu/common/runs.py status --tier main --plans g1,g2,g3 --out-root runs'

## Brando to-do
None.
## Log
12-30-2026 22:08 CST -- Froze the new harvest analysis before reading new metric rows.
12-30-2026 22:13 CST -- Verified all 65 new rows after freeze f81b80f2. Restored the transfer from its raw runner log after the log viewer truncated one line.
12-30-2026 22:21 CST -- Independent archive reader agrees with the registry. Combined suite 15/15 after isolating the verifier import. Analysis scripts ready for the final check.
12-30-2026 22:47 CST -- Final check within 45 minutes, 22/49 complete. Hard math increased loss by 0.02404 bits per byte on the sole matched seed. All nine decisions remain NOT_ESTABLISHED. See [intervals](wave4/results.md).
12-30-2026 22:50 CST -- Verified both final snapshot parts and removed only our temporary remote copies. No new jobs or servers. Independent recomputation passed.
12-30-2026 22:56 CST -- Pushed the paper, ranked evidence and report at 2a3fbb07 after the measured results at 905b58dd.
12-30-2026 23:03 CST -- [Light QA](qa/qa_wave4.md) found no critical issues. Fixed four reporting issues. All 26 tests, 680 checksums, 94 paper checks and 18 negative controls passed. Private Drive PDF checksums match. No further cluster polls.
