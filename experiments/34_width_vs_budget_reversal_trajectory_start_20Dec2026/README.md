# Experiment 34: width versus training budget in the controlled-addition reversal

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/README.md>

**TLDR:** One Reviewer-2 experiment (Brando, 12-20-2026 10:35 PM CT: "do just 1 important experiment"). It asks whether the largest-width collapse of the archive-03 reversal (Exp 32 caveat) is a capacity effect or a training-budget effect, by tracing the reversal from step 10 to 30,000 at all five widths. Result: MIXED. See [results.md](results.md).

[Protocol](PROTOCOL.md) · [Results](results.md) · [Checkpoint](CKPT_exp34.md) · [QA summary](qa/QA_SUMMARY.md)

## Reproduce

```bash
python traj34.py <repo>/experiments/archive/03_answer_matched_alignment/expt_v1/results   # ~20 min on 7 CPU workers
python analyze34.py
python extra34.py
python verify34.py <repo>/experiments/archive/03_answer_matched_alignment/expt_v1/results   # ends VERIFY PASS
```
