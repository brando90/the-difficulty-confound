# Experiment 30 · Wave 4 checkpoint (12-30-2026)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/CKPT_wave4.md>

Created: 12-30-2026 22:08 CST
Last updated: 12-30-2026 22:08 CST

## Goal
Measure cross-domain transfer at fixed training budget, preserving all frozen gates.
## What ran
Codex (personal-codex / codexd), sole writer and notifier. Sherlock arrays 57067274 and 57067278 already submitted at a119c5d9. No new training, paid spend cap $0.00. Temporary checkout ~/.worktrees/the-difficulty-confound/wave4-12302026 from ~/the-difficulty-confound, cleanup by Codex.
## Results
[Existing 21/49](results.md). [Wave 4 ledger](wave4/results.md).
## Stuck / blocked
27 tasks pending priority at 22:05 CST. Poll cutoff 22:49 CST. No duplicate submissions.
## Next steps
[p 8/10] Check registry and harvest completed runs. See [original final commands](CKPT_exp30.md).
Registry status at 22:08 CST showed 22/49 DONE and zero claims without DONE. Check with

    sherlockctl exec 'cd "$SCRATCH/tdc_gpu" && venv_py312_torch260/bin/python the-difficulty-confound/experiments/gpu/common/runs.py status --tier main --plans g1,g2,g3 --out-root runs'

## Brando to-do
None.
## Log
12-30-2026 22:08 CST -- Froze the new harvest analysis before reading new metric rows.
