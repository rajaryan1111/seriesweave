import unittest
from datetime import date

from seriesweave import admission as a
from seriesweave.intake import Fault


class AdmissionTests(unittest.TestCase):
    def test_metadata_does_not_authorize(self):
        self.assertEqual(a.CATALOGUE.geographies, ("EU", "EA"))
        self.assertFalse(a.CATALOGUE.members())
        self.assertEqual(
            a.CATALOGUE.releases[-2:], (date(2026, 10, 20), date(2026, 10, 30))
        )
        with self.assertRaises(Fault):
            a.verify_metadata(b"<bad/>", b"<bad/>", b"<bad/>")

    def test_adjacency(self):
        with self.assertRaises(Fault):
            a.CATALOGUE.check("DE", "SCA", "CLV05_MEUR", a.CATALOGUE.releases[-2:])
        with self.assertRaises(Fault):
            a.CATALOGUE.check("EU", "SCA", "CLV05_MEUR", a.CATALOGUE.releases[-3::2])
        with self.assertRaises(Fault):
            a.CATALOGUE.check("EU", "SCA", "fake", a.CATALOGUE.releases[-2:])
