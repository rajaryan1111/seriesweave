import sqlite3
import unittest

from seriesweave.alignment import snapshot
from seriesweave.desk import Desk
from seriesweave.intake import Fault


class Journal(unittest.TestCase):
    def setUp(self):
        db = sqlite3.connect(":memory:", isolation_level=None)
        self.addCleanup(db.close)
        self.desk = Desk(db)

    def event(self, scope, choice="approve"):
        view = snapshot(self.desk.log())
        return {
            "source": "lumen",
            "scope": scope,
            "edition": 2,
            "revision": view["revision"],
            "choice": choice,
            "op": "review-" + scope,
            "feedback": {
                "view": view["view"],
                "version": 1,
                "reason": "identity" if choice == "approve" else "inconsistent",
            },
        }

    def test_history(self):
        first = snapshot([])
        a = self.event("05-51", "reject")
        self.assertEqual(self.desk.record(a), 1)
        self.assertEqual(self.desk.record(a), 1)
        b = self.event("05-50")
        with self.assertRaises(Fault):
            self.desk.record(
                {**b, "feedback": {**b["feedback"], "view": first["view"]}}
            )
        self.desk.record(b)
        self.assertEqual(snapshot(self.desk.log(), 0)["view"], first["view"])
        self.assertEqual(self.desk.rehearse()["count"], 2)
        self.assertEqual(snapshot(self.desk.log())["rows"][0]["source"], "01")

    def test_locks(self):
        self.desk.record(self.event("05-50"))
        for scope in ("05-51", "05-10", "05-50", "edition", "../../db"):
            with self.assertRaises(Fault):
                self.desk.record(self.event(scope))
        with self.assertRaises(Fault):
            snapshot([], True)
        self.assertEqual(len(self.desk.log()), 1)

    def test_abort(self):
        def crash():
            raise InterruptedError

        with self.assertRaises(InterruptedError):
            self.desk.record(self.event("05-50"), crash)
        self.assertEqual(self.desk.log(), [])
