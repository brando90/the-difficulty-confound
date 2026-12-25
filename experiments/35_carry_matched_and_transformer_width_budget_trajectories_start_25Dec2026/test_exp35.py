"""Unit tests for Experiment 35 dataset invariants and Spearman rank helper."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import analyze35
import run35


def test_dataset_invariants():
    run35.check_invariants()


def test_spearman_rank_monotone():
    assert abs(analyze35.spearman_rank([32, 64, 96, 128, 384], [2000, 1000, 600, 300, 100]) - (-1.0)) < 1e-12
    assert abs(analyze35.spearman_rank([32, 64, 96, 128, 384], [100, 200, 300, 400, 500]) - 1.0) < 1e-12
