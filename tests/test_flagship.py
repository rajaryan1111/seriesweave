import json
import unittest

from test_product import cli


class Flagship(unittest.TestCase):
    def test_session_replay(self):
        a = cli("flagship", "--json")
        self.assertEqual((a.returncode, a.stderr), (0, b""))
        self.assertEqual(a.stdout, cli("flagship", "--json").stdout)
        r = json.loads(a.stdout)
        self.assertTrue(r["rollback"])
        self.assertEqual(r["recovery"]["count"], 2)
        self.assertEqual(r["decisions"], ["approve", "reject"])
        self.assertEqual(r["network"]["delta"], "0")
        self.assertTrue(r["network"]["reachable"])
        self.assertEqual(r["model"]["active"], "cascade")
        self.assertEqual(r["holds"], 2)
        self.assertIn(b"unresolved", cli("flagship").stdout)
