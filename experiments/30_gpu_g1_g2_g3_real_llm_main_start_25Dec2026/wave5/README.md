# Experiment 30 · Wave 5 offline reconciliation (12-31-2026)

**As of 12-31-2026.** The offline ledger is runnable. The live harvest and final scientific verification are **WIP**. This continues Experiment 30, which compares hard-math training with direct poetry training on fixed held-out text to separate the effect of training exposure from measured task difficulty. The [frozen protocol](../PROTOCOL.md) still governs all nine decisions.

| Evidence | Unique complete | Metric rows verified in the archive | Failed | Queued |
|---|---:|---:|---:|---:|
| [12-29-2026 archive](../results.md) | 21/49 | 1,247 | 0 | 28 |
| [12-30-2026 Wave 4 cutoff](../CKPT_wave4.md) | 22/49 | 1,312 | 0 | 27 |
| Supplied 12-31-2026 Sherlock receipt, 13:47–13:48 Pacific | 22/49 reported | Unavailable | 0 reported | 27 reported |

The 12-31-2026 receipt gives aggregate counts only. The last available run IDs, completion digests and array states come from Wave 4. Its [first receipt](../wave4/raw/part00.tar.xz) and [cutoff receipt](../wave4/cutoff.tar.xz) agree on every field except time. The only addition between the two published archives is poetry seed 0, with 65 rows. No live harvest was run in this assignment.

| Original array | Submitted | Verified complete at cutoff | Pending at cutoff |
|---|---:|---:|---|
| `57067274` | 13 | 9, including task 43 (poetry seed 0) | 4, tasks 44–45 and 47–48 (poetry and web seeds 1–2) |
| `57067278` | 30 | 7 | 23, tasks 7–8 and 15–35 (two level-1 runs, twelve level-2 runs and nine level-3 runs) |

Six runs predate these arrays. The verified plan counts are 14/16 for hard-to-easy transfer, 9/13 for cross-domain transfer and 14/37 for complexity and training-mixture effects. The plans share runs. All nine decisions remain **NOT_ESTABLISHED**. Only seed 0 has the complete matched set of training conditions for the poetry comparison. The [published interim analysis](../wave4/results.md) found that hard-math training raised test loss relative to the base model on that seed. Its whole-book bootstrap measures variation across held-out books conditional on seed 0. The missing poetry and web seeds remain explicit in the ledger.

## Reproduce locally

Run from the [Experiment 30 folder](../README.md) in a checkout with the archives and the shared graphics processing unit plan code.

```bash
python3 -B wave5/reconcile.py
python3 -B -m pytest -q -p no:cacheprovider wave5/test_reconcile.py
```

The ledger maps each submitted task from the [original launch indices](../../gpu/CKPT.md) to the combined registry, with training arm, seed, artifact status and recorded queue state. An absent queue entry without a completion, failure or claim is marked `UNACCOUNTED`. The implementation tests use a small deterministic fixture to run the three original verifiers. Their passes are implementation checks.

## Resume with authorized artifacts

The existing owner can run the original collector once, when a new completed cell is available. From this experiment folder, use a fresh destination and retain the published archives.

```bash
WAVE5_HARVEST="$(mktemp -d ./wave5/harvest-XXXXXX)"
python3 -B wave4/harvest.py "$WAVE5_HARVEST/raw"
python3 -B wave5/reconcile.py --harvest "$WAVE5_HARVEST/raw"
```

The collector outputs the delta from the 21-run archive. The offline reader also compares all 22 known completion digests and the ordered test document IDs against Wave 4, then lists only additions beyond Wave 4. The array owner and queue positions are preserved.

Once a harvest verifies all 49 runs, point the workflow at an authorized local copy of the completed runner directory. Set `AUTHORIZED_LOCAL_OUT_ROOT` to the directory containing `runs/<run-id>/`. The workflow checks the local files against the harvest before running the three original analyzers and verifiers. It writes drafts, logs and the manifest copy in a new report directory. The `VERIFIED` marker appears only after all three verifiers pass. A directory without that marker can contain partial drafts.

```bash
python3 -B wave5/reconcile.py --harvest "$WAVE5_HARVEST/raw" \
  --verify-out-root "$AUTHORIZED_LOCAL_OUT_ROOT" --report-dir "$WAVE5_HARVEST/reports"
```
