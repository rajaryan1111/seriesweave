import sqlite3
import unittest

from seriesweave.desk import Desk
from seriesweave.intake import Fault
from seriesweave.pilot import OUTPUT_SHA, SPECS


def event():
    return {
        "source": "eurostat",
        "edition": SPECS[-1].vintage,
        "scope": "edition",
        "revision": 0,
        "op": "pilot1",
        "choice": "approve",
        "feedback": {"reason": "lineage", "version": 1, "view": OUTPUT_SHA},
    }


class ReviewIntegration(unittest.TestCase):
    def test_approval_rehearsal(self):
        db = sqlite3.connect(":memory:", isolation_level=None)
        self.addCleanup(db.close)
        desk = Desk(db)
        with self.assertRaises(Fault):
            desk.record(event())
        desk = Desk(db, pilot_sha=OUTPUT_SHA)
        for change in (
            {"scope": "Bank"},
            {"feedback": None},
            {"edition": "other"},
            {"feedback": {**event()["feedback"], "view": "wrong"}},
        ):
            with self.assertRaises(Fault):
                desk.record({**event(), **change})
        with self.assertRaises(InterruptedError):
            desk.record(event(), hook=lambda: (_ for _ in ()).throw(InterruptedError()))
        self.assertEqual(desk.log(), [])
        self.assertEqual(desk.record(event()), 1)
        self.assertEqual(desk.record(event()), 1)
        self.assertEqual(desk.rehearse()["count"], 1)
        with self.assertRaises(Fault):
            Desk(db).log()
        with self.assertRaises(Fault):
            desk.record({**event(), "op": "next", "revision": 1})
