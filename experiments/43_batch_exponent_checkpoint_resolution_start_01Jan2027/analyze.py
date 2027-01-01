"""Replay the published aggregate trajectories using only local Git objects."""

import argparse
from collections import Counter
import csv
from dataclasses import asdict, dataclass
import hashlib
import io
import json
import math
import os
from pathlib import Path
import random
import subprocess
import sys

SOURCE = "00e8adbad36e7e3887d08cdd143d40fb8a65ab7c"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FOLDERS = {
    41: "41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026",
    42: "42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026",
}
SEEDS = {41: tuple(range(41401, 41406)), 42: tuple(range(42101, 42106))}
BATCHES = (8, 32, 128)
ARMS = (("none", "1.0"),) + tuple(("masked", a) for a in ("0.125", "0.25", "0.5"))
GRID = (0, 2048, 4096, 8192, 16384, 32768, 65536, 98304, 131072,
        196608, 262144, 393216, 524288)
DELTA = 0.055
DRAWS = 20_000
BOOTSTRAP_SEED = 43001
CENSOR_KINDS = ("left", "interval", "right")


@dataclass(frozen=True)
class Crossing:
    lower_tokens: int
    upper_tokens: int | None
    interpolated_log_tokens: float | None = None
    observed_rebound: bool = False

    @property
    def kind(self):
        if self.upper_tokens is None:
            return "right"
        return "interval" if self.lower_tokens else "left"


@dataclass(frozen=True)
class Estimate:
    lower: float
    upper: float
    interpolated: float | None

    @property
    def sign(self):
        if self.lower > 0:
            return "positive"
        if self.upper < 0:
            return "negative"
        return "unresolved"


def crossing(points, delta=DELTA):
    """Locate the first detected hit on the supplied, ordered checkpoint grid."""
    if len(points) < 2 or points[0][0] != 0 or not math.isfinite(delta) or delta <= 0:
        raise ValueError("Need step zero, a later checkpoint, and a positive threshold")
    if any(t >= u for (t, _), (u, _) in zip(points, points[1:])):
        raise ValueError("Checkpoint tokens must strictly increase")
    if any(not math.isfinite(loss) for _, loss in points):
        raise ValueError("Checkpoint losses must be finite")
    base = points[0][1]
    drops = [base - loss for _, loss in points]
    for i, drop in enumerate(drops[1:], start=1):
        if drop >= delta:
            lo, hi = points[i - 1][0], points[i][0]
            change = drop - drops[i - 1]
            frac = (delta - drops[i - 1]) / change
            if change <= 1e-12:
                point = math.log(hi)
            elif lo:
                point = math.log(lo) + frac * (math.log(hi) - math.log(lo))
            else:
                point = math.log(max(1.0, frac * hi))
            return Crossing(lo, hi, point, any(d < delta for d in drops[i + 1:]))
    return Crossing(points[-1][0], None)


def project_onto_grid(hit, grid):
    """Widen the native bracket to common checkpoint times."""
    lo = max(token for token in grid if token <= hit.lower_tokens)
    hi = None if hit.upper_tokens is None else min(
        token for token in grid if token >= hit.upper_tokens)
    return Crossing(lo, hi)


def contains(outer, inner):
    return outer.lower_tokens <= inner.lower_tokens and (
        outer.upper_tokens is None or
        (inner.upper_tokens is not None and outer.upper_tokens >= inner.upper_tokens)
    )


def seed_slope(by_batch):
    """Bound the balanced three-batch log slope by the two endpoint batches."""
    small, large = by_batch[BATCHES[0]], by_batch[BATCHES[-1]]
    small_lower = math.log(small.lower_tokens) if small.lower_tokens else -math.inf
    small_upper = math.log(small.upper_tokens) if small.upper_tokens else math.inf
    large_lower = math.log(large.lower_tokens) if large.lower_tokens else -math.inf
    large_upper = math.log(large.upper_tokens) if large.upper_tokens else math.inf
    scale = math.log(BATCHES[-1] / BATCHES[0])
    point = None
    if all(by_batch[b].interpolated_log_tokens is not None for b in BATCHES):
        point = (large.interpolated_log_tokens - small.interpolated_log_tokens) / scale
    return Estimate((large_lower - small_upper) / scale,
                    (large_upper - small_lower) / scale, point)


def mean_estimate(estimates):
    n = len(estimates)
    point = (sum(e.interpolated for e in estimates) / n
             if all(e.interpolated is not None for e in estimates) else None)
    return Estimate(sum(e.lower for e in estimates) / n,
                    sum(e.upper for e in estimates) / n, point)


def subtract(followup, control):
    point = (followup.interpolated - control.interpolated
             if followup.interpolated is not None and control.interpolated is not None else None)
    return Estimate(followup.lower - control.upper, followup.upper - control.lower, point)


def git_blob(path):
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1")
    return subprocess.run(["git", "show", f"{SOURCE}:{path}"], cwd=ROOT, env=env,
                          check=True, capture_output=True).stdout


def checked_blob(folder, name, manifest):
    data = git_blob(f"experiments/{folder}/{name}")
    if hashlib.sha256(data).hexdigest() != manifest.get(name):
        raise ValueError(f"Source receipt missing or mismatched for {folder}/{name}")
    return data


def parse_run(data, seed, batch, arm, fraction, rate):
    points = []
    for row in csv.DictReader(io.StringIO(data.decode("utf-8"))):
        tokens = int(row["tokens"])
        actual = (row["model_tag"], int(row["seed"]), int(row["B"]), row["arm"],
                  float(row["alpha"]), float(row["lr"]), int(row["step"]))
        expected = ("smollm2_360m", seed, batch, arm, float(fraction), rate,
                    tokens // (batch * 256))
        if actual != expected:
            raise ValueError(f"Unexpected run metadata for {(seed, batch, arm, fraction)}")
        points.append((tokens, float(row["test_nll"])))
    expected_grid = tuple(t for t in GRID if t % (batch * 256) == 0)
    if tuple(t for t, _ in points) != expected_grid:
        raise ValueError(f"Incomplete or misaligned checkpoints for {(seed, batch, arm, fraction)}")
    return points


def load_experiment(exp):
    folder = FOLDERS[exp]
    manifest = json.loads(git_blob(f"experiments/{folder}/ARTIFACT_SHA256.json"))
    summary_name = f"summary{exp}.json"
    names = ("PROTOCOL.md", "PREREG.md", "results.md", f"run{exp}.py",
             f"analyze{exp}.py", summary_name)
    docs = {name: checked_blob(folder, name, manifest) for name in names}
    summary = json.loads(docs[summary_name])
    if exp == 41:
        summary = summary["models"]["smollm2_360m"]
    primary = summary["primary"]
    if (primary["delta_nats"] != DELTA or primary["n_censored"] != 0
            or primary["crossing_mode"] != "loglinear"):
        raise ValueError(f"Unexpected frozen crossing metadata in Experiment {exp}")
    arms = ARMS
    if exp == 41:
        arms += tuple(("text", a) for a in ("0.125", "0.25", "0.5"))
    runs = {}
    for seed in SEEDS[exp]:
        for batch in BATCHES:
            for arm, fraction in arms:
                path = f"raw/run_smollm2_360m_s{seed}_B{batch}_{arm}_a{fraction}.csv"
                rate = 1e-4 if exp == 41 else 1e-4 * math.sqrt(batch / 32)
                data = checked_blob(folder, path, manifest)
                runs[seed, batch, arm, fraction] = parse_run(data, seed, batch, arm, fraction, rate)
    return runs, {
        "source_csvs_verified": len(runs),
        "source_checkpoints": sum(len(row) for row in runs.values()),
        "source_supporting_files_verified": list(names),
        "original_e_B": primary["point"]["e_B_tobit"],
        "original_e_B_ci95": primary["ci95"]["e_B_tobit"],
        "original_zero_intervals_all_arms": primary["n_zero_interval_crossings"],
        "frozen_gates": summary["gates"],
    }


def count_intervals(hits):
    counts = Counter(hit.kind for hit in hits)
    return {kind: counts[kind] for kind in CENSOR_KINDS}


def estimate_by_seed(hits, seeds):
    return {seed: seed_slope({b: hits[seed, b, "none", "1.0"] for b in BATCHES})
            for seed in seeds}


def describe(estimate):
    return asdict(estimate) | {"sign": estimate.sign}


def empirical_quantile(values, q):
    """Use order statistics to retain possibly infinite censoring endpoints."""
    return sorted(values)[max(0, math.ceil(q * len(values)) - 1)]


def bootstrap_interval(estimates):
    points = [e.interpolated for e in estimates]
    return {
        "bounds_outer_percentiles_95": [
            empirical_quantile([e.lower for e in estimates], 0.025),
            empirical_quantile([e.upper for e in estimates], 0.975),
        ],
        "interpolated_percentiles_95": (
            [empirical_quantile(points, q) for q in (0.025, 0.975)]
            if all(point is not None for point in points) else None
        ),
    }


def describe_view(hits, seed_draws):
    by_seed = {exp: estimate_by_seed(hits[exp], SEEDS[exp]) for exp in FOLDERS}
    full = {exp: mean_estimate(list(estimates.values())) for exp, estimates in by_seed.items()}
    samples = {
        exp: [mean_estimate([by_seed[exp][seed] for seed in draw]) for draw in seed_draws[exp]]
        for exp in FOLDERS
    }
    removals = []
    for exp, estimates in by_seed.items():
        for omitted in estimates:
            reduced = mean_estimate([e for seed, e in estimates.items() if seed != omitted])
            pair = full | {exp: reduced}
            removals.append({
                "experiment": exp, "omitted_seed": omitted,
                "remaining_run_count": 3 * (len(estimates) - 1),
                "remaining_e_B": describe(reduced),
                "exp42_minus_exp41": describe(subtract(pair[42], pair[41])),
            })
    return {
        "experiments": {
            exp: {
                "e_B": describe(full[exp]),
                "bootstrap": bootstrap_interval(samples[exp]),
                "by_seed": {seed: describe(e) for seed, e in by_seed[exp].items()},
                "all_arms_counts": count_intervals(hits[exp].values()),
                "all_target_counts": count_intervals(
                    hit for (_, _, arm, _), hit in hits[exp].items() if arm == "none"),
                "all_target_counts_by_batch": {
                    batch: count_intervals(hits[exp][seed, batch, "none", "1.0"]
                                           for seed in SEEDS[exp])
                    for batch in BATCHES
                },
            } for exp in FOLDERS
        },
        "exp42_minus_exp41": describe(subtract(full[42], full[41])),
        "difference_bootstrap": bootstrap_interval(
            [subtract(new, old) for new, old in zip(samples[42], samples[41])]),
        "leave_one_seed_out": removals,
    }


def finite_json(value):
    """Serialize unbounded limits explicitly; round platform-dependent last bits."""
    if isinstance(value, dict):
        return {k: finite_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [finite_json(x) for x in value]
    if isinstance(value, float):
        if value == math.inf:
            return "+inf"
        if value == -math.inf:
            return "-inf"
        return round(value, 12)
    return value


def analyze():
    loaded = {exp: load_experiment(exp) for exp in FOLDERS}
    runs = {exp: bundle[0] for exp, bundle in loaded.items()}
    receipts = {exp: bundle[1] for exp, bundle in loaded.items()}
    native = {exp: {key: crossing(points) for key, points in trajectories.items()}
              for exp, trajectories in runs.items()}
    for exp, hits in native.items():
        counts = count_intervals(hits.values())
        point = mean_estimate(list(estimate_by_seed(hits, SEEDS[exp]).values())).interpolated
        receipt = receipts[exp]
        if (counts["left"] != receipt["original_zero_intervals_all_arms"]
                or counts["right"] or point is None
                or not math.isclose(point, receipt["original_e_B"], abs_tol=1e-10, rel_tol=0)):
            raise ValueError(f"Native interpolation does not replay Experiment {exp}")

    rng = random.Random(BOOTSTRAP_SEED)
    seed_draws = {exp: [rng.choices(seeds, k=len(seeds)) for _ in range(DRAWS)]
                  for exp, seeds in SEEDS.items()}
    common = set.intersection(*({t for t, _ in points}
                                for exp_runs in runs.values() for points in exp_runs.values()))
    report = {
        "source_commit": SOURCE,
        "threshold_nats_per_token": DELTA,
        "seed_block_bootstrap": {"draws": DRAWS, "rng_seed": BOOTSTRAP_SEED},
        "source_receipts": receipts,
        "grids": {
            "native": {
                "checkpoints_by_batch": {b: [t for t in GRID if t % (b * 256) == 0] for b in BATCHES},
                "re_detected": describe_view(native, seed_draws),
            },
        },
    }
    all_hits = {"native": native}
    for first in (32768, 65536, 131072):
        grid = sorted(t for t in common if t == 0 or t >= first)
        if grid[:2] != [0, first] or grid[-1] != GRID[-1]:
            raise ValueError(f"Shared grid lacks the prescribed start or horizon ({first})")
        observed = {
            exp: {key: crossing([p for p in points if p[0] in grid])
                  for key, points in exp_runs.items()}
            for exp, exp_runs in runs.items()
        }
        projected = {exp: {key: project_onto_grid(hit, grid) for key, hit in hits.items()}
                     for exp, hits in native.items()}
        label = f"common_start_{first}"
        all_hits[label] = observed
        all_hits[f"{label}_projected"] = projected
        violations = {exp: [list(key) for key, hit in hits.items()
                            if not contains(observed[exp][key], hit)] for exp, hits in native.items()}
        report["grids"][label] = {
            "checkpoints": grid,
            "re_detected": describe_view(observed, seed_draws),
            "native_brackets_not_contained": violations,
            "native_projected": describe_view(projected, seed_draws),
        }

    report["trajectories"] = {
        exp: [{
            "seed": key[0], "batch": key[1], "arm": key[2], "target_fraction": float(key[3]),
            "views": {label: asdict(hits[exp][key]) | {"kind": hits[exp][key].kind}
                      for label, hits in all_hits.items()},
        } for key in exp_runs]
        for exp, exp_runs in runs.items()
    }
    return finite_json(report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--write", action="store_true", help="replace the local analysis.json")
    modes.add_argument("--check", action="store_true", help="verify the committed analysis.json")
    args = parser.parse_args()
    try:
        content = json.dumps(analyze(), indent=2, allow_nan=False) + "\n"
    except subprocess.CalledProcessError as error:
        parser.exit(2, f"Required archived Git object unavailable locally: {error.cmd[-1]}\n")
    path = HERE / "analysis.json"
    if args.check:
        if path.read_text() != content:
            parser.exit(1, "analysis.json differs from the offline replay\n")
        print("Verified analysis.json: 165 trajectories, 7 interval views")
    elif args.write:
        path.write_text(content)
    else:
        sys.stdout.write(content)


if __name__ == "__main__":
    main()
