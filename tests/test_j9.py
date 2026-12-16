import sqlite3
import unittest
from contextlib import closing

from seriesweave.alignment import snapshot
from seriesweave.classify import compare_controls
from seriesweave.desk import Desk
from seriesweave.intake import Fault


class IntegratedReview(unittest.TestCase):
    def test_end_to_end(self):
        with closing(sqlite3.connect(":memory:", isolation_level=None)) as db:
            desk = Desk(db)
            initial = snapshot([])
            original = compare_controls()

            def states(view):
                return {row["id"]: row["state"] for row in view["rows"]}

            expected = {"01-10", "01-11", "02-30", "03-30", "04-04"}
            self.assertEqual(
                {k for k, v in states(initial).items() if v == "proposed"}, expected
            )

            def decision(scope, choice):
                view = snapshot(desk.log())
                return {
                    "scope": scope,
                    "source": "lumen",
                    "edition": 2,
                    "choice": choice,
                    "op": "try-" + scope,
                    "revision": view["revision"],
                    "feedback": {
                        "view": view["view"],
                        "version": 1,
                        "reason": "identity" if choice == "approve" else "inconsistent",
                    },
                }

            stale = decision("05-50", "approve")
            desk.record(decision("05-51", "reject"))
            middle = snapshot(desk.log())
            self.assertEqual(states(middle)["05-50"], "proposed")
            with self.assertRaises(Fault):
                desk.record(stale)
            for scope in sorted(expected | {"05-50"}):
                desk.record(decision(scope, "approve"))
            self.assertTrue(desk.rehearse()["rollback"])
            log = desk.log()
            self.assertEqual(snapshot(log, 0)["view"], initial["view"])
            self.assertEqual(snapshot(log, 1)["view"], middle["view"])
            self.assertEqual(list(states(snapshot(log)).values()).count("approve"), 6)
            self.assertEqual(compare_controls(), original)

    def test_replay_hash_seed(self):
        self.assertEqual(
            snapshot([])["view"],
            "43ae33f066db05449a4e037b90421f197d57a02b0ab6ec5729e702a0ae4db3cc",
        )
