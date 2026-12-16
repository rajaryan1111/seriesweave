import unittest

from seriesweave.hybrid import replay
from seriesweave.intake import Fault
from seriesweave.lifecycle import Registry


class HybridTests(unittest.TestCase):
    def test_no_release(self):
        reg = Registry()
        for arm in ("lookup", "neural", "linear"):
            with self.assertRaises(Fault):
                reg.select(arm)
            self.assertEqual(reg.active, "cascade")
            reg.select("id")
            reg.rollback()
            self.assertEqual(reg.active, "cascade")

    def test_oracle(self):
        for route in replay()["experiments"].values():
            self.assertEqual(route["hybrid"]["comparison_count"], 16)
            self.assertEqual(route["hybrid"]["lost"], 0)
            self.assertEqual(route["alone"]["comparison_count"], 16)

    def test_pinned_summary(self):
        from pathlib import Path

        from seriesweave.hybrid import dashboard, encode
        from seriesweave.lifecycle import residual_evidence

        raw = (
            Path(__file__).resolve().parents[1]
            / "src"
            / "seriesweave"
            / "residual-report.json"
        ).read_bytes()
        self.assertEqual(residual_evidence(raw), dashboard(replay()))
        self.assertEqual(encode(residual_evidence(raw)), raw)
        for damaged in (
            raw + b" ",
            raw.replace(b"rejected", b"accepted"),
            b"x" * 16385,
        ):
            with self.assertRaises(Fault):
                residual_evidence(damaged)
