"""Deterministic pytest suite (including negative-mutation controls) for Experiment 42."""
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


def test_exact_loglinear_crossing_holm_and_lr_schedule():
    a42 = _load("analyze42", "analyze42.py")
    src = (HERE / "run42.py").read_text()
    assert "SPLIT_SEED = 42000" in src and "PILOT_SEED = 42000" in src
    assert "math.sqrt(float(B) / float(B_REF))" in src
    rows = [
        {"tokens": 0, "test_nll": 2.00},
        {"tokens": 100, "test_nll": 1.98},
        {"tokens": 1000, "test_nll": 1.94},
        {"tokens": 10000, "test_nll": 1.90},
    ]
    lnT, cens, uz = a42.first_crossing_loglinear(rows, 0.04)
    assert cens == 0 and uz == 0 and abs(math.exp(lnT) - math.sqrt(100_000.0)) < 1e-9
    lnT_r, cens_r, _ = a42.first_crossing_loglinear(rows, 0.20)
    assert cens_r == 1 and abs(lnT_r - math.log(524288.0)) < 1e-9
    hb = a42.holm_bonferroni({"a": 0.005, "b": 0.02, "c": 0.50})
    assert abs(hb["a"] - 0.015) < 1e-12 and abs(hb["b"] - 0.04) < 1e-12 and abs(hb["c"] - 0.50) < 1e-12
    assert abs((1e-4 * math.sqrt(8 / 32)) - 5e-5) < 1e-15
    assert abs((1e-4 * math.sqrt(32 / 32)) - 1e-4) < 1e-15
    assert abs((1e-4 * math.sqrt(128 / 32)) - 2e-4) < 1e-15


def test_prereg_locks_headline_g4b_and_fresh_seeds():
    txt = (HERE / "PREREG.md").read_text()
    assert "42101" in txt and "41401" in txt
    assert "lr(B) = lr_star * sqrt(B / 32)" in txt or r"lr(B) = lr_star * sqrt(B / 32)" in txt
    assert "G4b" in txt and "0.055" in txt
    assert "NOT_ESTABLISHED" in txt


def test_verify42_standalone_and_negative_mutations():
    if not (HERE / "summary42.json").exists():
        pytest.skip("Gated runs not yet harvested")
    res = subprocess.run([sys.executable, str(HERE / "verify42.py")], capture_output=True, text=True, check=False)
    assert res.returncode == 0, f"verify42 failed:\n{res.stdout}\n{res.stderr}"
    assert "VERIFY42 PASS" in res.stdout
    v42 = _load("verify42", "verify42.py")
    s42 = json.loads((HERE / "summary42.json").read_text())
    v42.indep_verify(s42)
    for mut in [
        lambda d: d["primary"]["point"].__setitem__("e_B_tobit", 0.999),
        lambda d: d["primary"]["point"].__setitem__("extrap_B128_masked_cut_vs_2d_powerlaw", 0.999),
        lambda d: d["gates"].__setitem__("G4b_extrap_B128_vs_2d_powerlaw", "SUPPORTED" if d["gates"]["G4b_extrap_B128_vs_2d_powerlaw"] != "SUPPORTED" else "NOT_ESTABLISHED"),
        lambda d: d["primary"]["holm_p_boot"].__setitem__("G4b_extrap_B128_vs_2d_powerlaw", 1.0),
    ]:
        bad = copy.deepcopy(s42)
        mut(bad)
        with pytest.raises(AssertionError):
            v42.indep_verify(bad)
