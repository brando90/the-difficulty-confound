#!/usr/bin/env python3
"""Deterministic unit tests for Experiment 40."""
import importlib.util
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("analyze40", HERE / "analyze40.py")
A40 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(A40)


def test_binary_entropy_symmetry_and_maximum():
    assert abs(A40.bin_entropy(0.5) - math.log(2.0)) < 1e-12
    assert abs(A40.bin_entropy(0.2) - A40.bin_entropy(0.8)) < 1e-12
    assert A40.bin_entropy(0.1) < A40.bin_entropy(0.5)
    assert A40.bin_entropy(1.0) < 1e-7
