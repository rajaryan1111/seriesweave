import json
import unittest
from decimal import Decimal

from seriesweave import vintage as v
from seriesweave.intake import Fault, digest


def fixture():
    axes = {
        "freq": ["Q"],
        "revdate": ["2031-07-01"],
        "s_adj": ["SCA"],
        "unit": ["CLV05_MEUR"],
        "geo": ["XX"],
        "time": ["2030-Q4", "2031-Q1", "2031-Q2"],
    }
    return {
        "class": "dataset",
        "version": "2.0",
        "source": "TEST",
        "label": "Authored contract test",
        "updated": "2031-07-01T12:00:00Z",
        "id": list(axes),
        "size": [len(vals) for vals in axes.values()],
        "dimension": {
            k: {
                "label": k,
                "category": {
                    "index": {x: i for i, x in enumerate(vals)},
                    "label": {x: x for x in vals},
                },
            }
            for k, vals in axes.items()
        },
        "value": {"0": 4.12, "2": 13},
        "status": {"0": "p", "1": "m"},
    }


def check(data):
    raw = json.dumps(data).encode()
    return v.parse(
        raw,
        v.Spec(
            "TEST",
            "XX",
            "2031-07-01",
            "SCA",
            "CLV05_MEUR",
            ("2030-Q4", "2031-Q1", "2031-Q2"),
            digest(raw),
        ),
    )


class VintageTests(unittest.TestCase):
    def test_sparse_and_status(self):
        d = fixture()
        r = check(d)
        self.assertEqual(
            [o.amount for o in r.rows], [Decimal("4.12"), None, Decimal(13)]
        )
        self.assertEqual([o.status for o in r.rows], ["p", "m", None])
        self.assertEqual(r.rows[2].pointer, "/value/2")
        self.assertIsNone(r.rows[1].pointer)
        d["value"] = [4.12, None, 13]
        self.assertEqual(check(d).rows[1].pointer, "/value/1")
        self.assertEqual(check(d).rows[1].amount, None)

    def test_reject(self):
        for patch in (
            {"id": ["geo"] * 6},
            {"value": {"01": 2}},
            {"value": [1, 2]},
            {"value": {"3": 2}},
            {"value": {"0": True}},
            {"size": [1, 1, 1, 1, 1, 5001]},
            {"value": {"0": 1e250}},
            {"value": {"0": float("nan")}},
            {"status": {"0": "c"}},
            {"source": "elsewhere"},
            {"dimension": {}},
            {"error": "no data"},
        ):
            with self.subTest(keys=patch), self.assertRaises(Fault):
                check({**fixture(), **patch})
        for axis in ("time", "unit", "revdate", "geo", "s_adj", "freq"):
            d = fixture()
            d["dimension"][axis]["category"]["index"] = {"wrong": 0}
            with self.assertRaises(Fault):
                check(d)

    def test_bad_raw(self):
        for raw in (
            b'{"x":1,"x":2}',
            b"\xff",
            b"x" * (2**20 + 1),
            b"[" * 1000 + b"]" * 1000,
            b"[]",
            b'{"value":{"0":2,"0":3}}',
        ):
            with self.assertRaises(Fault):
                v.document(raw)
        good = check(fixture())
        with self.assertRaises(Fault):
            v.parse(b"{}", good.spec)
        self.assertEqual(check(fixture()), good)


class StorageTests(unittest.TestCase):
    def test_bad_store(self):
        import tempfile
        from pathlib import Path

        from seriesweave.pilot import private_bytes

        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            p = root / "data"
            p.write_bytes(b"x" * 3902)
            p.chmod(0o400)
            link = root / "alias"
            link.symlink_to(p)
            root.chmod(0o500)
            try:
                self.assertEqual(len(private_bytes(p)), 3902)
                with self.assertRaises(Fault):
                    private_bytes(link)
                p.chmod(0o600)
                with self.assertRaises(Fault):
                    private_bytes(p)
            finally:
                root.chmod(0o700)

    def test_bad_worker_bytes(self):
        from pathlib import Path
        from unittest.mock import patch

        from seriesweave.pilot import isolated

        with patch("seriesweave.pilot.subprocess.run") as run:
            run.return_value.stdout = b'{"changed":true}'
            with self.assertRaises(Fault):
                isolated(Path.cwd())

    def test_status_not_zero(self):
        for malformed in ({"0": "m"}, {"0": "private"}, {"3": "p"}):
            with self.assertRaises(Fault):
                check({**fixture(), "status": malformed})
        d = fixture()
        d["value"] = {"0": 0}
        self.assertEqual(check(d).rows[0].amount, Decimal(0))
