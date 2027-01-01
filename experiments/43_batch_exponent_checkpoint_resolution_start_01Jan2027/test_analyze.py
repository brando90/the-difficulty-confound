"""Deterministic tests with known synthetic crossings and archived shape checks."""

import hashlib
from itertools import product
import json
import math
import unittest

from analyze import (
    Crossing, Estimate, HERE, bootstrap_interval, contains, crossing,
    empirical_quantile, finite_json, mean_estimate, project_onto_grid,
    seed_slope, subtract,
)


class CrossingTests(unittest.TestCase):
    def test_first_post_zero_hit_is_left_censored(self):
        hit = crossing([(0, 2.0), (16, 1.5), (32, 1.25)], delta=0.25)
        self.assertEqual((hit.kind, hit.lower_tokens, hit.upper_tokens), ("left", 0, 16))
        self.assertAlmostEqual(math.exp(hit.interpolated_log_tokens), 8)

    def test_later_hit_is_interval_censored(self):
        hit = crossing([(0, 2.0), (16, 1.875), (64, 1.625)], delta=0.25)
        self.assertEqual((hit.kind, hit.lower_tokens, hit.upper_tokens), ("interval", 16, 64))
        self.assertAlmostEqual(math.exp(hit.interpolated_log_tokens), 32)

    def test_equality_at_checkpoint_is_a_hit(self):
        hit = crossing([(0, 2.0), (16, 1.875), (32, 1.75)], delta=0.25)
        self.assertEqual((hit.lower_tokens, hit.upper_tokens), (16, 32))
        self.assertAlmostEqual(math.exp(hit.interpolated_log_tokens), 32)

    def test_near_flat_legacy_hit_keeps_interval(self):
        width = 2 ** -44
        hit = crossing([(0, 2.0), (16, 1.75 + width), (32, 1.75)], delta=0.25)
        self.assertEqual((hit.lower_tokens, hit.upper_tokens), (16, 32))
        self.assertEqual(hit.interpolated_log_tokens, math.log(32))

    def test_no_hit_uses_last_observation_not_nominal_budget(self):
        hit = crossing([(0, 2.0), (16, 1.875), (40, 1.8125)], delta=0.25)
        self.assertEqual(hit, Crossing(40, None))
        self.assertEqual(hit.kind, "right")

    def test_rebound_can_hide_first_hit_on_thinned_grid(self):
        points = [(0, 2.0), (16, 1.5), (32, 1.875), (64, 1.5)]
        native = crossing(points, delta=0.25)
        thinned = crossing([points[i] for i in (0, 2, 3)], delta=0.25)
        projected = project_onto_grid(native, [0, 32, 64])
        self.assertTrue(native.observed_rebound)
        self.assertFalse(contains(thinned, native))
        self.assertTrue(contains(projected, native))
        self.assertEqual(projected, Crossing(0, 32))

    def test_rounding_a_right_bound_outward_remains_right_censored(self):
        native = Crossing(24, None)
        projected = project_onto_grid(native, [0, 16, 48])
        self.assertEqual(projected, Crossing(16, None))
        self.assertTrue(contains(projected, native))
        self.assertFalse(contains(Crossing(0, 48), native))

    def test_invalid_trajectories_fail_closed(self):
        for points in ([(16, 2.0), (32, 1.0)],
                       [(0, 2.0), (0, 1.0)],
                       [(0, 2.0), (16, math.nan)],
                       [(0, 2.0), (16, 1.8), (12, 1.5)],
                       [(0, 2.0)]):
            with self.subTest(points=points):
                with self.assertRaises(ValueError):
                    crossing(points)
        with self.assertRaises(ValueError):
            crossing([(0, 2.0), (16, 1.5)], delta=0.0)


class SlopeTests(unittest.TestCase):
    def test_finite_bounds_match_all_least_squares_corners(self):
        ranges = [Crossing(10, 20), Crossing(40, 80), Crossing(160, 320)]
        bound = seed_slope(dict(zip((8, 32, 128), ranges)))
        log_batches = [math.log(b) for b in (8, 32, 128)]
        deviations = [x - sum(log_batches) / 3 for x in log_batches]
        corners = product(*[(r.lower_tokens, r.upper_tokens) for r in ranges])
        slopes = [sum(d * math.log(t) for d, t in zip(deviations, times)) /
                  sum(d * d for d in deviations) for times in corners]
        self.assertAlmostEqual(bound.lower, min(slopes))
        self.assertAlmostEqual(bound.upper, max(slopes))
        self.assertEqual(bound.sign, "positive")

    def test_left_censor_at_large_batch_allows_negative_and_positive_slopes(self):
        bound = seed_slope({8: Crossing(16, 32), 32: Crossing(8, 32),
                            128: Crossing(0, 32)})
        self.assertEqual(bound.lower, -math.inf)
        self.assertAlmostEqual(bound.upper, 0.25)
        self.assertEqual(bound.sign, "unresolved")

    def test_both_endpoint_batches_left_censored_leave_both_ends_unbounded(self):
        bound = seed_slope({8: Crossing(0, 32), 32: Crossing(0, 32),
                            128: Crossing(0, 32)})
        self.assertEqual(bound, Estimate(-math.inf, math.inf, None))

    def test_right_censor_at_large_batch_does_not_impute_a_point(self):
        hit = Crossing(16, 32, math.log(24))
        bound = seed_slope({8: hit, 32: hit, 128: Crossing(64, None)})
        self.assertAlmostEqual(bound.lower, 0.25)
        self.assertEqual(bound.upper, math.inf)
        self.assertIsNone(bound.interpolated)

    def test_middle_batch_has_zero_weight_but_point_requires_complete_grid(self):
        small, large = Crossing(8, 16, math.log(12)), Crossing(128, 256, math.log(192))
        hit = seed_slope({8: small, 32: Crossing(0, 32, math.log(1)), 128: large})
        omitted = seed_slope({8: small, 32: Crossing(32, None), 128: large})
        self.assertAlmostEqual(hit.interpolated, 1)
        self.assertIsNone(omitted.interpolated)
        self.assertEqual((hit.lower, hit.upper), (omitted.lower, omitted.upper))

    def test_seed_mean_and_difference_keep_unbounded_endpoints(self):
        pooled = mean_estimate([Estimate(-math.inf, 0.2, -0.3), Estimate(0, 0.4, 0.1)])
        self.assertEqual(pooled.lower, -math.inf)
        self.assertAlmostEqual(pooled.upper, 0.3)
        self.assertAlmostEqual(pooled.interpolated, -0.1)
        change = subtract(pooled, Estimate(0.45, 0.95, 0.7))
        self.assertAlmostEqual(change.upper, -0.15)
        self.assertEqual(change.sign, "negative")
        self.assertEqual(change.lower, -math.inf)

    def test_empirical_summary_never_interpolates_infinite_bounds(self):
        self.assertEqual(empirical_quantile([-math.inf, 0, 2, math.inf], 0.25), -math.inf)
        summary = bootstrap_interval([Estimate(-math.inf, 0.2, None),
                                      Estimate(0, math.inf, None)])
        self.assertEqual(finite_json(summary), {
            "bounds_outer_percentiles_95": ["-inf", "+inf"],
            "interpolated_percentiles_95": None,
        })


class ReceiptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = json.loads((HERE / "analysis.json").read_text())

    def test_artifact_integrity(self):
        receipt = json.loads((HERE / "ARTIFACT_SHA256.json").read_text())
        self.assertEqual(set(receipt), {"analyze.py", "analysis.json", "test_analyze.py",
                                        "PROTOCOL.md", "README.md", "results.md"})
        for name, expected in receipt.items():
            with self.subTest(filename=name):
                self.assertEqual(hashlib.sha256((HERE / name).read_bytes()).hexdigest(),
                                 expected)

    def test_archive_denominators_and_unmatched_seeds(self):
        old, new = (self.receipt["trajectories"][key] for key in ("41", "42"))
        self.assertEqual((len(old), len(new)), (105, 60))
        old_seeds = {r["seed"] for r in old if r["arm"] == "none"}
        new_seeds = {r["seed"] for r in new if r["arm"] == "none"}
        self.assertEqual((len(old_seeds), len(new_seeds)), (5, 5))
        self.assertFalse(old_seeds & new_seeds)

    def test_native_and_shared_slope_signs_and_seed_removals(self):
        grids = self.receipt["grids"]
        native = grids["native"]["re_detected"]
        self.assertEqual(native["experiments"]["42"]["all_target_counts"]["left"], 5)
        self.assertEqual(native["experiments"]["42"]["e_B"]["sign"], "unresolved")
        self.assertEqual(native["exp42_minus_exp41"]["sign"], "negative")
        self.assertEqual(len(native["leave_one_seed_out"]), 10)
        self.assertEqual({r["exp42_minus_exp41"]["sign"] for r in native["leave_one_seed_out"]},
                         {"negative"})
        for name in ("common_start_32768", "common_start_65536", "common_start_131072"):
            with self.subTest(name=name):
                for view in ("re_detected", "native_projected"):
                    self.assertEqual(grids[name][view]["exp42_minus_exp41"]["sign"], "unresolved")
