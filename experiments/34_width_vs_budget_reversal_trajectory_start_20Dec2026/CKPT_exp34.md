# CKPT Experiment 34

- 12-20-2026 22:36 CT: SNAP checked read-only from Brando's Mac: skampere1/2/3 all 24 GPUs busy (none <= 2 GB and <= 10%); no GPU used.
- 22:40 CT: claim pushed to agent-sync experiment-claims.md (b14630f).
- Round-robin pick: vals-claude (clauded-vals), fallback stanford-claude (clauded-su).
- Protocol written before running; run traj34.py finished in 1,209 s; REPRO_PASS true (240 cells, 0 mismatches, 0.0 bits).
- Analysis, extras, independent verify: VERIFY PASS.
- 23:28 CT: Mac cross-platform replay finished (1,680 files): REPRO_PASS false on torch 2.7.0 arm64 (2,544 prediction mismatches over 240 frozen cells), but same MIXED / BOUNDARY reading, windows and peak steps.
- QA round 1: Vals Codex FAIL (3 must-fix), personal Codex PASS WITH FIXES (6 must-fix), Cursor Agent stalled (empty). Fixes applied; see qa/QA_SUMMARY.md. verify34.py re-run: VERIFY PASS.
- Raw runs/ (1,680 npz, ~26 MB) kept on the box at /workspace/tdc-r2-dec20/exp34/runs; SHA-256 list committed as RUNS_SHA256.txt.
