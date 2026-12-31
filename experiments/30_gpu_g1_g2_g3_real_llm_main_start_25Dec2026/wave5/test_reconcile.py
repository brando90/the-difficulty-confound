"""Offline checks for receipt continuity and eligibility for all three original verifiers."""

from pathlib import Path
import shutil
import sys

import pytest

import reconcile as wave
from reconcile import inv

sys.path.insert(0, str(inv.runs.COMMON))
import fake_runs


def test_published_reconciliation():
    report, done = wave.reconcile()
    assert len(done) == 22
    assert (report["baseline_12_29"]["done"], report["baseline_12_29"]["rows"]) == (21, 1247)
    assert (report["wave4"]["done"], report["wave4"]["rows"]) == (22, 1312)
    assert report["coordination_counts_only"]["task_ids_and_digests_supplied"] is False
    assert report["selected_snapshot"]["new_run_ids_since_wave4"] == []
    assert not report["eligible_for_plan_verifiers"]
    tasks = report["array_tasks"]
    assert len(tasks) == 43
    assert sum(task["artifact_status"] == "DONE" for task in tasks.values()) == 16
    assert sum(task["queue_state"] == "PENDING" for task in tasks.values()) == 27
    assert tasks["57067274_43"]["arms"] == ["g2:P"]
    assert tasks["57067274_43"]["artifact_status"] == "DONE"
    assert tasks["57067278_7"]["arms"] == ["g3:L1_a0.3"]
    poetry = report["selected_snapshot"]["arms_by_plan"]["g2"]["P"]
    assert poetry == {"complete_seeds": [0], "missing_seeds": [1, 2]}
    gates = report["selected_snapshot"]["frozen_plan_status"]
    assert len(gates) == 9 and set(gates.values()) == {"NOT_ESTABLISHED_PENDING_27_OF_49"}


def test_local_harvest_handoff(tmp_path):
    # Repackage the published cutoff as a separate local handoff with zero new cells.
    shutil.copyfile(inv.HERE / "cutoff.tar.xz", tmp_path / "part00.tar.xz")
    shutil.copyfile(inv.HERE / "raw/part01.tar.xz", tmp_path / "part01.tar.xz")
    report, done = wave.reconcile(tmp_path)
    assert len(done) == 22
    assert report["selected_snapshot"]["source"] == "supplied local harvest"
    assert report["selected_snapshot"]["new_run_ids_since_wave4"] == []
    with pytest.raises(ValueError, match="expected one harvest receipt"):
        wave.reconcile(tmp_path / "absent")


def test_advance_with_historical_hashes_intact():
    before = {
        "as_of_utc": "2026-12-31T04:47:11+00:00", "revision": "rev", "poetry_sha256": "poetry",
        "poetry_ids": ["doc-1", "doc-2"], "done": {"already": "sha"},
    }
    after = {**before, "as_of_utc": "2026-12-31T21:48:00+00:00", "done": {"already": "sha", "new": "sha2"}}
    assert wave.compare_receipts(before, after) == ["new"]


@pytest.mark.parametrize(("overrides", "error"), [
    ({"done": {}}, "lost or changed"),
    ({"done": {"already": "different"}}, "lost or changed"),
    ({"revision": "other"}, "revision"),
    ({"poetry_sha256": "other"}, "poetry_sha256"),
    ({"poetry_ids": ["doc-2", "doc-1"]}, "poetry_ids"),
    ({"as_of_utc": "2026-12-30T04:47:11+00:00"}, "predates"),
])
def test_reject_harvest_provenance_disagreements(overrides, error):
    before = {
        "as_of_utc": "2026-12-31T04:47:11+00:00", "revision": "rev", "poetry_sha256": "poetry",
        "poetry_ids": ["doc-1", "doc-2"], "done": {"already": "sha"},
    }
    with pytest.raises(ValueError, match=error):
        wave.compare_receipts(before, {**before, **overrides})


def test_compressed_and_individual_queue_entries():
    assert wave.queue_states([
        "57067274_[44-45,47%8] tdc_g1g2 PENDING 0:00 (Priority)",
        "57067278_7 tdc_g3 RUNNING 1:00 node1",
    ]) == {
        "57067274_44": "PENDING", "57067274_45": "PENDING",
        "57067274_47": "PENDING", "57067278_7": "RUNNING",
    }


@pytest.mark.parametrize(("line", "error"), [
    ("57067274_46 tdc_g1g2 PENDING 0:00 (Priority)", "unsubmitted"),
    ("57067274_[44,44%8] tdc_g1g2 PENDING 0:00 (Priority)", "duplicate"),
    ("57067274_[45-44%8] tdc_g1g2 PENDING 0:00 (Priority)", "reversed"),
    ("57067274_44 tdc_g3 PENDING 0:00 (Priority)", "unexpected job name"),
])
def test_reject_ambiguous_queue(line, error):
    with pytest.raises(ValueError, match=error):
        wave.queue_states([line])


def test_partial_data_never_invokes_a_verifier(tmp_path):
    out = tmp_path / "unused-input"
    reports = tmp_path / "unused-output"
    with pytest.raises(ValueError, match="all 49 verified runs"):
        wave.run_plan_verifiers(out, reports, {"seed-zero-only": "sha"})
    assert not reports.exists()


def test_changed_local_run_never_invokes_a_verifier(tmp_path):
    out = tmp_path / "synthetic-input"
    reports = tmp_path / "unused-output"
    done = {s["run_id"]: "synthetic-sha" for s in inv.runs.expand("main", inv.runs.ALL_PLANS)}
    run = inv.runs.run_dir(out, min(done))
    run.mkdir(parents=True)
    (run / "DONE").write_text("synthetic-sha  metrics.jsonl\n")
    (run / "metrics.jsonl").write_text("changed fixture")
    with pytest.raises(ValueError, match="local run differs"):
        wave.run_plan_verifiers(out, reports, done)
    assert not reports.exists()


def test_three_original_verifiers_on_complete_synthetic_fixture(tmp_path, monkeypatch):
    # Reuse the existing planted effects at smaller item counts. The fixture
    # generator fixes the MATH-500 and HellaSwag array sizes.
    out = tmp_path / "synthetic-input"
    data = tmp_path / "synthetic-manifest"
    reports = tmp_path / "synthetic-reports"
    small = {name: size if name in {"math500", "hellaswag"} else 40
             for name, size in fake_runs.N_ITEMS.items()}
    monkeypatch.setattr(fake_runs, "N_ITEMS", small)
    monkeypatch.setattr(sys, "argv", ["fake_runs", "--out-root", str(out), "--data-root", str(data)])
    fake_runs.main()
    done = {}
    for run in (out / "runs").iterdir():
        sha = inv.digest((run / "metrics.jsonl").read_bytes())
        (run / "DONE").write_text(f"{sha}  metrics.jsonl\n")
        done[run.name] = sha
    expected = {s["run_id"] for s in inv.runs.expand("main", inv.runs.ALL_PLANS)}
    done = {rid: done[rid] for rid in expected}
    assert (out / "FAKE").exists() and len(done) == 49
    manifest = data / inv.runs.load_suite()["data_version"] / "manifest.json"
    wave.run_plan_verifiers(out, reports, done, manifest)
    assert (reports / "VERIFIED").read_text().splitlines() == ["g1", "g2", "g3"]
    for plan in inv.runs.ALL_PLANS:
        lines = (reports / plan / "verify.log").read_text().splitlines()
        assert sum(line.startswith("ok  ") for line in lines) == 3
        assert lines[-1] == "VERIFY PASS"
    assert sum(p.stat().st_size for p in Path(tmp_path).rglob("*") if p.is_file()) < 12 * 1024**2
