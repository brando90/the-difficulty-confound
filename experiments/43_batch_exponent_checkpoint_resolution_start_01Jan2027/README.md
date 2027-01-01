# Experiment 43: Checkpoint resolution and SmolLM2 batch scaling

**As of 01-01-2027.** This Wave 6 secondary analysis tests whether checkpoint spacing changes the apparent training-token cost of reaching the same loss improvement, a measurement issue for the project's study of training exposure and task difficulty.

[Results](results.md) · [Analysis protocol](PROTOCOL.md) · [Machine-readable receipt](analysis.json) · [Artifact checksums](ARTIFACT_SHA256.json)

## Reproduce offline

From the repository root, use Python 3.11 or newer and a local Git clone with the source commit and its blobs. The archive reader uses Git objects, so a sparse checkout needs only the Experiment 43 files. It checks every source trajectory against the original artifact manifest. A missing local object stops the replay and names the required Git path. The analysis uses the standard library.

```bash
exp=experiments/43_batch_exponent_checkpoint_resolution_start_01Jan2027
python3 -B "$exp/analyze.py" --check
python3 -B -m unittest discover -s "$exp" -p 'test_*.py' -v
```

For a new copy of the computed receipt, run `python3 -B "$exp/analyze.py" > /tmp/tdc-exp43-analysis.json`. The output contains run-level crossing brackets for each observation grid, the full set of seed omissions, and the frozen source verdicts. Crossing bounds use token counts. A null upper token limit means right censoring, and a null interpolated value means the point comparison is unavailable or inapplicable for that view. The strings `"-inf"` and `"+inf"` denote unbounded exponent limits. Original model outputs, benchmark text, and per-item data are absent from the receipt.
