import sqlite3
import unittest

from seriesweave.desk import Desk, review
from seriesweave.intake import Fault, digest
from seriesweave.learning import encode
from seriesweave.lifecycle import summary


class FeedbackTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:", isolation_level=None)
        self.addCleanup(self.db.close)
        self.desk = Desk(self.db)
        self.feedback = {
            "version": 1,
            "reason": "identity",
            "view": digest(encode(review("transit", 2))),
        }
        self.event = {
            "source": "transit",
            "edition": 2,
            "choice": "approve",
            "scope": "Elm",
            "op": "elm",
            "revision": 0,
            "feedback": self.feedback,
        }

    def test_feedback_and_replay(self):
        prior = summary()
        self.assertEqual(self.desk.record(self.event), 1)
        self.assertEqual(self.desk.record(self.event), 1)
        self.assertEqual(self.desk.log(), [self.event])
        self.assertTrue(self.desk.rehearse()["rollback"])
        self.assertEqual(prior, summary())
        self.assertEqual(prior["residual"]["summary"]["linear"]["status"], "rejected")
        with self.assertRaises(Fault):
            self.desk.record(
                {**self.event, "feedback": {**self.feedback, "reason": "other"}}
            )

    def test_strict_and_bound(self):
        for patch in (
            {"view": "0" * 64},
            {"version": True},
            {"version": 2},
            {"train": True},
            {"reason": "<a>"},
            {"reason": {}},
            {"reason": "ambiguous"},
        ):
            with self.assertRaises(Fault):
                self.desk.record({**self.event, "feedback": {**self.feedback, **patch}})
        self.assertEqual(self.desk.log(), [])

    def test_ambiguous_rejection_only(self):
        event = {
            **self.event,
            "source": "grid",
            "scope": "Bank",
            "feedback": {
                "version": 1,
                "reason": "ambiguous",
                "view": digest(encode(review("grid", 2))),
            },
        }
        with self.assertRaises(Fault):
            self.desk.record(event)
        self.assertEqual(self.desk.record({**event, "choice": "reject"}), 1)
