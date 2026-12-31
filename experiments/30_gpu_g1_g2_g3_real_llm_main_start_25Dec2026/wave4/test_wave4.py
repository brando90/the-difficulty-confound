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
