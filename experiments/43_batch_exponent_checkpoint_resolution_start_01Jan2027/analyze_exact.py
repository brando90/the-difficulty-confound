"""Replay Experiment 43 using the decimal losses printed in the source CSVs."""

import argparse
import csv
from fractions import Fraction
import io
import json
import subprocess
import sys
from unittest.mock import patch

import analyze as archive
from analyze import crossing as archived_crossing, parse_run as archived_parse_run


def decimal_value(value):
    """Use the displayed decimal for float callers and the source text for CSVs."""
    return Fraction(str(value)) if isinstance(value, float) else Fraction(value)


def crossing(points, delta=archive.DELTA):
    """Compare exact recorded drops, including equality and later rebounds."""
    exact = [(tokens, decimal_value(loss)) for tokens, loss in points]
    return archived_crossing(exact, decimal_value(delta))


def parse_run(data, seed, batch, arm, fraction, rate):
    """Keep the frozen metadata and grid validation, then read loss text directly."""
    checkpoints = archived_parse_run(data, seed, batch, arm, fraction, rate)
    rows = csv.DictReader(io.StringIO(data.decode("utf-8")))
    return [(tokens, Fraction(row["test_nll"]))
            for (tokens, _), row in zip(checkpoints, rows, strict=True)]


def analyze():
    # The hash-pinned module calls these two functions by name. Bind them only
    # during this offline replay, preserving its grids, estimators and checks.
    with patch.object(archive, "parse_run", parse_run), patch.object(archive, "crossing", crossing):
        return archive.analyze()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the frozen analysis.json")
    args = parser.parse_args()
    try:
        content = json.dumps(analyze(), indent=2, allow_nan=False) + "\n"
    except subprocess.CalledProcessError as error:
        parser.exit(2, f"Required archived Git object unavailable locally: {error.cmd[-1]}\n")
    if args.check:
        if (archive.HERE / "analysis.json").read_bytes() != content.encode("utf-8"):
            parser.exit(1, "analysis.json differs from the exact-decimal replay\n")
        print("Verified exact-decimal replay against analysis.json")
    else:
        sys.stdout.write(content)


if __name__ == "__main__":
    main()
