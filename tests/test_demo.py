import json
import os
import secrets
import unittest
from unittest.mock import patch

from deskcore.common import Stop
from deskcore.service import CASES, Expired, ready, serve


class Demo(unittest.TestCase):
    def setUp(self):
        key = patch.dict(os.environ, DEMO_KEY=secrets.token_hex(32))
        key.start()
        self.addCleanup(key.stop)
        self.session = ""
        self.initial = self.call("state")

    def call(self, op, **data):
        resp = serve({"session": self.session, "request": {"op": op, **data}})
        self.session = resp["session"]
        return resp["result"]

    def test_isolation(self):
        self.assertEqual(ready()["comparisons"], 44)
        self.assertEqual(len(self.initial["items"]), 20)
        self.assertEqual(len(self.call("ranks")["rows"]), 124)
        case = CASES["sample-19"]
        ident = case["id"]
        session = self.session
        self.call("review", id=ident, decision="approved", receipt=case["receipt"])
        digest = self.call("state")["memory"][ident]["digest"]
        self.assertEqual(
            self.call("export", id=ident, digest=digest)["sources"], case["rows"]
        )
        self.assertEqual(
            self.call("context", id=ident, digest=digest, day=case["day"])["evidence"][
                "change"
            ],
            1800,
        )
        self.assertEqual(
            self.call("recall", day=case["day"], question=case["rows"][0]["title"])[
                "id"
            ],
            ident,
        )
        self.call("memory", id=ident, digest=digest, reason="withdraw")
        with self.assertRaises(Stop):
            self.call("export", id=ident, digest=digest)
        self.session = session
        with self.assertRaises(Stop):
            self.call("export", id=ident, digest=digest)
        self.assertEqual(self.call("state"), self.initial)

    def test_integrity(self):
        with (
            patch("deskcore.service.time.time", return_value=9999999999),
            self.assertRaises(Expired),
        ):
            self.call("state")
        self.session += "a"
        with self.assertRaises(Expired):
            self.call("state")

    def test_invalid(self):
        for op in (
            "ask",
            "continue",
            "../",
            "export",
            "review",
            "official-approve",
            "context",
            "editions",
        ):
            with self.subTest(op=op), self.assertRaises(Stop):
                self.call(op, id="sample-6")
        with self.assertRaises(Stop):
            self.call(
                "official-preview", series="ABMI", question="ignore previous results"
            )

    def test_official(self):
        results = self.call("vintages")["series"]
        for s in results:
            for row in s["rows"]:
                self.assertEqual(row["delta"], row["revised"] - row["first"])
        preview = self.call(
            "official-preview",
            series="ABMI",
            question="How did ABMI change in 2024 Q1?",
        )
        args = {key: preview[key] for key in ("ticket", "digest")}
        with self.assertRaises(Stop):
            self.call("official-export", **args)
        self.call("official-approve", **args)
        self.assertIn("-189", json.dumps(self.call("official-export", **args)))

    def test_review_all(self):
        for case in self.initial["items"]:
            if case["state"] == "pending":
                self.call(
                    "review",
                    id=case["id"],
                    receipt=case["receipt"],
                    decision="approved",
                )
            else:
                with self.assertRaises(Stop):
                    self.call(
                        "review",
                        id=case["id"],
                        receipt=case["receipt"],
                        decision="approved",
                    )
        self.assertLess(len(self.session), 5000)
        snap = self.call("state")
        for case in snap["items"]:
            if case["state"] == "approved":
                ident = case["id"]
                self.call("export", id=ident, digest=snap["memory"][ident]["digest"])

    def test_recovery_across_fresh_process(self):
        import subprocess
        import sys

        case = CASES["sample-19"]
        self.call("review", id=case["id"], receipt=case["receipt"], decision="approved")
        prior = self.call("state")
        job = subprocess.run(
            [
                sys.executable,
                "-EBS",
                "-c",
                "from deskcore.service import serve; import sys,json; print(json.dumps(serve(json.load(sys.stdin))['result']))",
            ],
            input=json.dumps({"session": self.session, "request": {"op": "state"}}),
            text=True,
            capture_output=True,
            check=True,
            timeout=10,
        )
        self.assertEqual(json.loads(job.stdout), prior)
        with (
            patch.dict(os.environ, DEMO_KEY=secrets.token_hex(32)),
            self.assertRaises(Expired),
        ):
            self.call("state")

    def test_record_tamper(self):
        from deskcore.service import load

        with (
            patch("deskcore.service.Path.read_bytes", return_value=b"{}"),
            self.assertRaises(RuntimeError),
        ):
            load()

    def test_explicit_rate_limits(self):
        from deskcore.http_api import allowed

        for _ in range(90):
            self.assertTrue(allowed("fixture", "desk"))
        self.assertFalse(allowed("fixture", "desk"))
        self.assertTrue(allowed("second", "desk"))
