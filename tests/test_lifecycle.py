import json
import unittest

from seriesweave.experiment import evaluate, prepare
from seriesweave.intake import Fault, digest
from seriesweave.learning import encode
from seriesweave.lifecycle import Registry, artifact, build, load, summary


class Lifecycle(unittest.TestCase):
    def test_policy(self):
        r = Registry()
        self.assertEqual(r.active, "cascade")
        r.select("id")
        self.assertEqual(r.active, "id")
        for rejected in ("point", "pair", "e6", "unknown"):
            with self.assertRaises(Fault):
                r.select(rejected)
        self.assertEqual(r.active, "id")
        r.rollback()
        self.assertEqual(r.active, "cascade")
        self.assertEqual(len(r.events), 6)
        self.assertEqual(summary()["active"], "cascade")

    def test_artifact(self):
        blob = artifact()
        p = prepare()
        result = evaluate(p, digest(encode(p)))
        self.assertEqual(blob, build(p, result))
        self.assertEqual(load(blob)["status"]["point"], "rejected")
        for k, v in (
            ("version", 3),
            ("features", []),
            ("status", {"point": "qualified"}),
            ("weights", {}),
        ):
            data = json.loads(blob)
            data[k] = v
            with self.assertRaises(Fault):
                load(encode(data))
        for raw in (b"{}", blob + b"x", b"x" * 150000):
            with self.assertRaises(Fault):
                load(raw)
            r = Registry()
            r.select("id")
            r.inspect(raw)
            self.assertEqual(r.active, "cascade")
            self.assertEqual(r.events[-1]["reason"], "integrity")
