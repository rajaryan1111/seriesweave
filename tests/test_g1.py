import unittest

from seriesweave.taxonomy import diagnose


class Audit(unittest.TestCase):
    def test_accounting(self):
        r = diagnose()
        for key, n, accepted, wrong in (
            ("e6", 48, 0, 0),
            ("point", 72, 7, 0),
            ("pair", 72, 48, 7),
        ):
            v = r[key]
            self.assertEqual(len(v["cases"]), n)
            self.assertEqual(sum(v["causes"].values()), n - accepted + wrong)
            self.assertEqual(v["candidate_recall"], 1)
            self.assertLess(v["gradient"], 1e-7)
        self.assertEqual(r["e6"]["max_bp"], 6928)
        self.assertTrue(r["pair"]["causes"]["indistinguishable"])
