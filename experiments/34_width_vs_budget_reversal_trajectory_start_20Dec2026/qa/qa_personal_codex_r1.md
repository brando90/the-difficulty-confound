VERDICT: PASS WITH FIXES

The reported **MIXED / BOUNDARY** conclusion follows the prespecified decision rules. The numerical tables are internally consistent, and I independently recovered the frozen results from archive 03. However, the local replay artifacts require reconciliation before publication.

## MUST-FIX

1. **Resolve the replay artifact discrepancy.** `results.md:13` claims “0 mismatches” and “0.0 bits difference.” The packaged `repro_check.json` supports this for all 240 comparisons. However, the newer local `runs/` directory contained 1,659 of 1,680 expected files at inspection. Across 237 available frozen comparisons, I found **2,542 prediction mismatches and a maximum absolute bits difference of 12.246**. These appear to be from a separate local replay. The original packaged archive contains no raw predictions. Preserve the original successful run separately, verify its files, and provide hashes. The current local files cannot substantiate the reported reproduction claim.

2. **Implement the complete archive-03 gate.** Archive 03 `PROTOCOL.md:27` additionally requires “BOTH point gaps positive at EACH of the five widths.” `extra34.py:37` omits this condition. The lead definitions and within-seed width averaging are correct. Adding the missing condition changes **zero of 21** aggregate decisions. The per-width gate is an exploratory adaptation, correctly acknowledged in `results.md:62`.

3. **Correct inconsistent peak intervals.** `results.md:17,65` reports width 256 at step 100 as:

   > 9.07 [7.61, 10.36] / 8.56 [6.81, 10.27]

   The CSV and full table at line 41 report:

   > 9.07 [7.60, 10.36] / 8.56 [6.84, 10.26]

   Both calculations are reproducible from their respective summaries. `extra34.py:7` uses bootstrap seed 20261221, whereas the protocol specifies 20261220. Use the prespecified intervals consistently. This discrepancy does not affect the verdict.

4. **Narrow the interpretation.** `results.md:19,65` overstates the evidence with “the reversal is a transient of learning” and “shrinks toward zero for every width with enough training.” At 30,000 updates, **all ten accuracy leads still have positive pointwise lower bounds**. Width 32 retains 8.91 / 8.04 points. Its bits leads increase from 1.44 / 1.04 at 15,000 to 2.03 / 1.38 at 30,000. Convergence and eventual disappearance were never established.

   Suggested paper wording:

   > On answer-matched addition, the magnitude and timing of the reversal depend on network width and training budget. Widths 32–128 exceed the practical threshold during progressively earlier training windows. Width 256 remains below that threshold at every sampled checkpoint. By 30,000 updates, all widths fall below the threshold, although positive accuracy gaps persist.

5. **Make uncertainty and checkpoint selection explicit.** The paired eight-seed percentile bootstrap is appropriate for conditional uncertainty on the fixed test set. Its intervals are pointwise. Searching 21 correlated checkpoints and choosing the maximum does not produce a confidence interval for the population maximum. The observed width-256 peak intervals include 10. The experiment therefore cannot establish that its true peak is below 10. Retain the descriptive qualification throughout the paper.

6. **Substantiate the bits sign claim.** `results.md:45` claims “8/8 seeds positive on both contrasts.” `analyze34.py:42` counts positive **accuracy** contrasts. The CSV contains no corresponding bits sign count. Save the bits counts or per-seed contrasts from the original run. Positive bootstrap lower bounds alone do not establish unanimity.

## NICE-TO-HAVE

1. **Describe replay fidelity precisely.** The frozen `run.py`, `addition.py`, and `config.json` are byte-identical to archive 03. Data construction, balanced warm start, cloned weights, fresh AdamW optimizer per intervention, generator offsets `+20000` and `+10000`, and sampling with replacement match. Differences include one versus two CPU threads, different PyTorch versions, omission of the nonfinite-loss guard, and omission of probe/calibration evaluation. I found no substantive change to the intended training algorithm.

2. **Report the accuracy ceiling.** Already at step 10, width 256 achieves approximately 88–93% across the four strata. By step 150, both underrepresented-stratum accuracies exceed 90%, making a ten-point lead mathematically impossible at that checkpoint. The shared 500-step warm start is important to interpreting the width effect.

3. **Clarify the peak definition.** Step 100 maximizes mean alignment. The width-256 low-mixture lead individually peaks at step 75 (9.21 points). The peak-step statistic was prespecified, although its location was selected from the observed trajectory.

4. **Strengthen verification.** `verify34.py` reuses CSV confidence bounds, does not independently check item identifiers or array lengths, and prints failure without returning a failing exit status. Also, the referenced `ARTIFACT_SHA256.json` was absent from the review folder.

5. **Reconcile the protocol timestamp.** The protocol states approximately 22:45 CT. Packaged timestamps and reported elapsed time imply a launch around 22:38 CT, with the protocol file timestamp shortly beforehand. Supply the original freeze receipt to remove ambiguity.

## Independently recomputed

| Width | Passing sampled steps | Peak step | Peak alignment (points) | Leads at 30,000 |
|---:|---:|---:|---:|---:|
| 32 | 450–15,000 | 2,000 | 68.92 | 8.91 / 8.04 |
| 64 | 200–6,500 | 1,000 | 63.80 | 8.63 / 7.52 |
| 96 | 150–3,000 | 650 | 51.83 | 5.68 / 4.03 |
| 128 | 75–2,000 | 450 | 39.29 | 2.98 / 3.00 |
| 256 | None | 100 | 8.81 | 1.10 / 0.36 |

- **105/105** CSV rows agree with both Markdown tables, including displayed rounding and gate formatting.
- **15/15** frozen width-checkpoint combinations independently reproduce the reported accuracy and bits estimates and bootstrap intervals from archive-03 predictions.
- **39/105** per-width gates pass. **11/21** complete width-averaged gates pass, from 150 through 6,500 updates.
- Frozen width-averaged leads at 3,000 reproduce as **25.3018 / 24.5780** points.
- Each seed has 4,680 training examples per mixture, with 936 held-out test examples per stratum and no training/test overlap.
- The budget reading fails because width 256 never passes. The capacity reading fails because width 32 fails at 30,000 after passing at 3,000. **MIXED / BOUNDARY is correct.**

**TLDR-end:** [The Difficulty Confound: Experiment 34 review] The scientific conclusion survives the numerical audit. Reconcile the raw replay artifacts, restore the complete gate, standardize the intervals, and distinguish a transient large effect from disappearance of the reversal. No files were modified.
