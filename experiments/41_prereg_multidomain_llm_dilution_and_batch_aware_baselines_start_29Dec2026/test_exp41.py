"""Deterministic pytest suite (including negative-mutation controls) for Experiment 41."""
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


def _load(name: str, fname: str):
    spec = importlib.util.spec_from_file_location(name, HERE / fname)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_exact_loglinear_crossing_and_holm():
    a41 = _load("analyze41", "analyze41.py")
    rows = [
        {"tokens": 0, "test_nll": 2.00},
        {"tokens": 100, "test_nll": 1.98},
        {"tokens": 1000, "test_nll": 1.94},
        {"tokens": 10000, "test_nll": 1.90},
    ]
    lnT, cens, uz = a41.first_crossing_loglinear(rows, 0.04)
    assert cens == 0 and uz == 0 and abs(math.exp(lnT) - math.sqrt(100_000.0)) < 1e-9
    lnT_r, cens_r, _ = a41.first_crossing_loglinear(rows, 0.20)
    assert cens_r == 1 and abs(lnT_r - math.log(524288.0)) < 1e-9
    hb = a41.holm_bonferroni({"a": 0.005, "b": 0.02, "c": 0.50})
    assert abs(hb["a"] - 0.015) < 1e-12 and abs(hb["b"] - 0.04) < 1e-12 and abs(hb["c"] - 0.50) < 1e-12


def test_verify41_standalone_and_negative_mutations():
    if not (HERE / "summary41.json").exists():
        pytest.skip("Gated runs not yet harvested")
    res = subprocess.run([sys.executable, str(HERE / "verify41.py")], capture_output=True, text=True, check=False)
    assert res.returncode == 0, f"verify41 failed:\n{res.stdout}\n{res.stderr}"
    assert "VERIFY41 PASS" in res.stdout

    v41 = _load("verify41", "verify41.py")
    s41 = json.loads((HERE / "summary41.json").read_text())
    v41.indep_verify(s41)
    for mut in [
        lambda d: d["models"]["qwen3_06b"]["primary"]["point"].__setitem__("e_B_tobit", 0.999),
        lambda d: d["models"]["smollm2_360m"]["primary"]["point"].__setitem__("extrap_B128_masked_cut_vs_2d_powerlaw", 0.999),
        lambda d: d["models"]["qwen3_06b"]["primary"]["ci95"].__setitem__("e_B_tobit", [-99.0, 99.0]),
        lambda d: d["models"]["smollm2_360m"]["gates"].__setitem__("G4b_extrap_B128_vs_2d_powerlaw", "SUPPORTED"),
        lambda d: d["models"]["qwen3_06b"]["primary"]["holm_p_boot"].__setitem__("G1_step_floor_eB", 1.0),
        lambda d: d["models"]["qwen3_06b"]["primary"]["holm_p_boot"].__setitem__("G1_step_floor_eB", 0.0),
    ]:
        bad = copy.deepcopy(s41)
        mut(bad)
        with pytest.raises(AssertionError):
            v41.indep_verify(bad)
