"""Replay the frozen inputs and fail closed on damaged or ambiguous data."""
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inventory as inv


def test_coverage():
    progress, specs, rows, books = inv.load()
    assert len(specs) == 49
    assert set(progress["missing"]) == set(specs) - set(rows)
    assert [p["n_total"] for p in progress["plan_progress"].values()] == [16, 13, 37]
    assert len(books) == 1000 and len(set(books)) == 15
    assert len(progress["gates"]) == 9
    assert all(v.startswith("NOT_ESTABLISHED") for v in progress["gates"].values())


@pytest.mark.parametrize("error", ["sha", "repeat", "drop", "spec", "value"])
def test_corruption(error):
    files = inv.files_from(inv.HERE / "raw/part01.tar.xz")
    rid = next(iter(files)).split("/")[1]
    spec = next(s for s in inv.runs.expand("main", inv.runs.ALL_PLANS) if s["run_id"] == rid)
    payload = {k: files[f"runs/{rid}/{k}"] for k in inv.NAMES}
    evals = json.loads(inv.MANIFEST.read_bytes())["evals"]
    lines = payload["metrics.jsonl"].splitlines(keepends=True)
    if error == "repeat":
        lines.append(lines[0])
    if error == "drop":
        lines.pop()
    if error == "spec":
        payload["spec.json"] = json.dumps({**spec, "lr": .1}).encode()
    if error == "value":
        lines[0] = json.dumps({**json.loads(lines[0]), "bpb": -1}).encode() + b"\n"
    payload["metrics.jsonl"] = b"".join(lines)
    sha = inv.digest(payload["metrics.jsonl"])
    payload["DONE"] = (("0" * 64 if error == "sha" else sha) + "  metrics.jsonl\n").encode()
    with pytest.raises(ValueError):
        inv.validate(spec, payload, sha, evals)


def test_zero_denominator_and_one_bad_draw():
    import numpy as np
    import analyze_wave4 as analyze
    # At D = 1, a loss increase of .5 gives -.5 and E-H = .25 gives +.25.
    points = analyze.summarize(np.array([2., 2.5, 2.75, 1.]))
    assert points == {"D": 1., "B1": -.5, "B2": .25}
    boot = analyze.intervals(np.array([[2., 2.5, 2.75, 1.], [2., 2.5, 2.75, 2.]]))
    assert boot["nonpositive_D"] == 1 and boot["B1"] is None and boot["B2"] is None


def test_paired_whole_books_and_seeds():
    import numpy as np
    import analyze_wave4 as analyze
    # Identical book-level improvements despite extreme within-book differences.
    unit = np.array([0, 0, 1, 1])
    sizes = np.array([1, 2, 1, 2])
    loss = np.array([[4., 4., 4., 4.], [3., 6., 7., 4.], [4., 7., 8., 5.], [3., 3., 3., 3.]])
    bits = np.stack([loss, loss + 2]) * sizes
    ci = analyze.bootstrap(bits, sizes, unit, 200, 7, True)
    assert ci["B1"]["ci97.5"] == [-1., -1.]
    assert ci["B2"]["ci97.5"] == [1., 1.]


def test_transfer_recovery_requires_matching_job_and_digest():
    import base64
    import io
    import zipfile
    from harvest import recover
    data = b"test archive part"
    message = ("SHERLOCK_OUTPUT_BEGIN_sample\n" + base64.b64encode(data).decode() +
               '\nSHERLOCK_OUTPUT_END_sample\nSHERLOCK_RECEIPT_sample={"exit_code":0}\n')
    log = io.BytesIO()
    with zipfile.ZipFile(log, "w") as archive:
        archive.writestr("0_command.txt", message)
    assert recover(log.getvalue(), "sample", inv.digest(data)) == data
    with pytest.raises((ValueError, IndexError)):
        recover(log.getvalue(), "other", inv.digest(data))
    with pytest.raises(ValueError):
        recover(log.getvalue(), "sample", "0" * 64)


def test_independent_inventory():
    import verify_wave4 as verify
    assert inv.load()[0] == verify.read_inputs()[0]


def test_last_receipt_preserves_all_done_cells_before_cutoff():
    from datetime import datetime
    def receipt(path):
        data = json.loads(inv.files_from(inv.HERE / path)["receipt.json"])
        return datetime.fromisoformat(data.pop("as_of_utc")), data

    early, snapshot = receipt("raw/part00.tar.xz")
    final, last = receipt("cutoff.tar.xz")
    assert early < final < datetime.fromisoformat("2026-12-31T04:49:10+00:00")
    assert snapshot == last
