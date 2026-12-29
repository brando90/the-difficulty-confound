"""Deterministic pytest suite (including negative mutation controls) for Experiment 30."""
from __future__ import annotations

import copy
import importlib.util
import json
import math
import pathlib
import subprocess
import sys
import pytest

HERE = pathlib.Path(__file__).resolve().parent


def _load_mod(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_verify30_standalone_passes():
    res = subprocess.run([sys.executable, str(HERE / "verify30.py")], capture_output=True, text=True, check=False)
    assert res.returncode == 0, f"verify30.py failed:\n{res.stdout}\n{res.stderr}"
    assert "VERIFY30 PASS" in res.stdout


def test_plan_counts_impossibility_and_strict_non_gating():
    s30 = json.loads((HERE / "summary30.json").read_text())
    assert s30["n_total_registry"] == 49
    assert s30["n_done_registry"] == 18
    assert s30["n_pending_registry"] == 31
    assert s30["n_failed_registry"] == 0
    assert s30["total_unique_metric_rows"] == 1061
    assert abs(s30["seed0_only_arms"]["H"]["hellaswag_pct"] - 48.10) < 1e-9
    assert abs(s30["seed0_only_arms"]["N"]["hellaswag_pct"] - 49.00) < 1e-9
    assert s30["seed0_impossibility_constraints"]["A1_can_achieve_SUPPORTED"] is False
    assert s30["seed0_impossibility_constraints"]["A3a_can_achieve_SUPPORTED"] is False
    for gname, gobj in s30["frozen_main_tier_gates"].items():
        assert gobj["status"] == "NOT_ESTABLISHED_PENDING_31_OF_49", gname


def test_g3_l1_sublinear_dilution_and_censoring():
    s30 = json.loads((HERE / "summary30.json").read_text())
    g3 = s30["g3_L1_3seed_dilution_slice"]
    assert all(g3["cells"][k]["n_censored"] == 0 for k in ("0.03", "0.10", "1.00"))
    assert 0.0 < g3["e_alpha_L1_ols_pooled"] < 0.5
    assert all(0.0 < x < 0.5 for x in g3["e_alpha_L1_ols_per_seed"])
    assert 0.0 < g3["e_alpha_L1_own_thr_sensitivity"]["mean"] < 0.5


def test_loglinear_crossing_exact_and_censoring_edges():
    mod = _load_mod("analyze30", "analyze30.py")
    t_star_loglinear = mod.t_star_loglinear

    toks = [100, 1000, 10000]
    ts, flag = t_star_loglinear(toks, [0.1, 0.3, 0.5], 0.2)
    assert flag == "ok" and abs(ts - math.sqrt(100_000.0)) < 1e-9
    ts_l, flag_l = t_star_loglinear(toks, [0.25, 0.3, 0.5], 0.2)
    assert flag_l == "left" and ts_l == 100.0
    ts_r, flag_r = t_star_loglinear(toks, [0.05, 0.10, 0.19], 0.2)
    assert flag_r == "right" and ts_r == 10000.0


def test_verify30_rejects_deliberate_mutations():
    """Adversarial negative-control test: corrupting any scientific field must fail verify30."""
    v30 = _load_mod("verify30", "verify30.py")
    s30 = json.loads((HERE / "summary30.json").read_text())
    results_md = (HERE / "results.md").read_text()
    man_sha, tar_sha, runs, total_rows = v30.load_raw_archive()

    # Baseline passes
    v30.verify_summary_dict(s30, runs, total_rows, man_sha, tar_sha, results_md_text=results_md)

    mutations = [
        lambda d: d["seed0_only_arms"]["H"].__setitem__("hellaswag_pct", 49.10),
        lambda d: d["completed_3seed_arms"]["E"]["poetry_minus_base_bpb"].__setitem__("item_boot_ci95", [0.0, 0.1]),
        lambda d: d["g3_L1_3seed_dilution_slice"].__setitem__("e_alpha_L1_seed_t95", [0.100, 0.500]),
        lambda d: d["completed_3seed_contrasts"]["M_minus_E_gsm8k"].__setitem__("seed_t95", [0.0, 5.0]),
        lambda d: d["g3_L1_3seed_dilution_slice"]["seed0_L3_alpha1_preview"].__setitem__("M_K_seed0_preview", 9.99),
        lambda d: (d["frozen_main_tier_gates"].pop("A1_easy_not_subsumed"),
                   d["frozen_main_tier_gates"].__setitem__("A1_RENAMED", {"status": "NOT_ESTABLISHED_PENDING_31_OF_49"})),
    ]
    for mut in mutations:
        bad = copy.deepcopy(s30)
        mut(bad)
        with pytest.raises(AssertionError):
            v30.verify_summary_dict(bad, runs, total_rows, man_sha, tar_sha, results_md_text=results_md)

    # Also verify results.md stale HellaSwag corruption is caught
    with pytest.raises(AssertionError):
        v30.verify_summary_dict(s30, runs, total_rows, man_sha, tar_sha,
                                results_md_text=results_md.replace("`48.10%`", "`49.10%`"))
