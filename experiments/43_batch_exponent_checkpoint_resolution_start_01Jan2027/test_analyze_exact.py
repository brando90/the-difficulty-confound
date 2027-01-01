"""Regression and provenance checks for the post-registration E43 correction."""

from fractions import Fraction
import json
import math
import unittest

import analyze as archive
import analyze_exact as exact


class ExactCrossingTests(unittest.TestCase):
    def test_locked_decimal_equality_is_a_first_hit(self):
        for base, loss, tokens in ((2.376190, 2.321190, 32768), (2.0, 1.945, 16)):
            with self.subTest(base=base):
                points = [(0, base), (tokens, loss)]
                self.assertEqual(archive.crossing(points).kind, "right")
                hit = exact.crossing(points)
                self.assertEqual(hit, archive.Crossing(0, tokens, math.log(tokens)))
                self.assertEqual(hit.kind, "left")

    def test_either_side_of_threshold(self):
        for loss, kind in ((2.321191, "right"), (2.321189, "left"),
                           (math.nextafter(2.321190, math.inf), "right"),
                           (math.nextafter(2.321190, -math.inf), "left")):
            with self.subTest(loss=loss):
                self.assertEqual(exact.crossing([(0, 2.376190), (32768, loss)]).kind, kind)

    def test_later_equality_closes_interval_and_an_equal_repeat_is_no_rebound(self):
        points = [(0, 2.376190), (16384, 2.321191), (32768, 2.321190), (65536, 2.321190)]
        hit = exact.crossing(points)
        self.assertEqual(hit, archive.Crossing(16384, 32768, math.log(32768)))
        self.assertTrue(exact.crossing(points + [(131072, 2.321191)]).observed_rebound)

    def test_csv_precision_survives_binary_float_collision(self):
        header = "model_tag,seed,B,arm,alpha,lr,step,tokens,test_nll\n"
        grid = [t for t in archive.GRID if t % 32768 == 0]
        losses = ["2.376190", "2.32119000000000000001"] + ["2.321190"] * (len(grid) - 2)
        self.assertEqual(float(losses[1]), float(losses[2]))
        data = header + "".join(
            f"smollm2_360m,41401,128,none,1.0,0.0001,{t // 32768},{t},{loss}\n"
            for t, loss in zip(grid, losses, strict=True)
        )
        points = exact.parse_run(data.encode(), 41401, 128, "none", "1.0", 0.0001)
        self.assertEqual(points[1][1], Fraction(losses[1]))
        hit = exact.crossing(points)
        self.assertEqual((hit.kind, hit.lower_tokens, hit.upper_tokens), ("interval", 32768, 65536))


class ArchivedReplayTests(unittest.TestCase):
    def test_full_receipt_agrees_at_published_precision(self):
        result = exact.analyze()
        encoded = (json.dumps(result, indent=2, allow_nan=False) + "\n").encode()
        self.assertEqual(encoded, (archive.HERE / "analysis.json").read_bytes())
        self.assertIs(archive.crossing, exact.archived_crossing)
        self.assertIs(archive.parse_run, exact.archived_parse_run)

    def test_distinct_packing_matches_archived_summaries(self):
        hashes = set()
        for exp, folder in archive.FOLDERS.items():
            manifest = json.loads(archive.git_blob(f"experiments/{folder}/ARTIFACT_SHA256.json"))
            meta = json.loads(archive.checked_blob(folder, "raw/data_meta_smollm2_360m.json", manifest))
            summary = json.loads(archive.checked_blob(folder, f"summary{exp}.json", manifest))
            if exp == 41:
                summary = summary["models"]["smollm2_360m"]
            self.assertEqual(meta, summary["data_meta"])
            self.assertEqual(meta["split_seed"], {41: 41000, 42: 42000}[exp])
            hashes.add(meta["heldout_sha256"])
        self.assertEqual(len(hashes), 2)
