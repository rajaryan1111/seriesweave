import json
import tempfile
import threading
import unittest
from contextlib import closing
from http.client import HTTPConnection
from pathlib import Path

from seriesweave.desk import Desk, review
from seriesweave.intake import Fault
from seriesweave.ledger import connect
from seriesweave.web import Server


def action(scope="edition", choice="approve", edition=2, revision=0):
    return {
        "source": "transit",
        "edition": edition,
        "scope": scope,
        "choice": choice,
        "revision": revision,
        "op": f"op{revision:02}",
    }


class DeskTests(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name).resolve()
        self.db = connect(self.root)
        self.addCleanup(self.db.close)
        self.desk = Desk(self.db)

    def test_workflow(self):
        self.assertEqual(self.desk.record(action()), 1)
        self.assertEqual(self.desk.record(action()), 1)
        with self.assertRaises(Fault):
            self.desk.record(action(choice="reject"))
        with self.assertRaises(Fault):
            self.desk.record({**action(edition=3), "op": "stale"})
        self.assertEqual(
            self.desk.record(action(choice="reject", edition=3, revision=1)), 2
        )
        self.assertEqual(len(self.desk.log()), 2)
        with closing(connect(self.root)) as db:
            self.assertEqual(Desk(db).log(), self.desk.log())

    def test_review_holds(self):
        for key in ("transit", "grid"):
            data = review(key, 2)
            self.assertEqual(len(data["effects"]), 42)
            self.assertEqual(len(data["mappings"]), 4)
        for scope in ("edition", "Bank"):
            with self.assertRaises(Fault):
                self.desk.record({**action(scope=scope), "source": "grid"})
        self.desk.record(action("Elm", "reject"))
        with self.assertRaises(Fault):
            self.desk.record(action(revision=1))
        self.assertEqual(self.desk.rehearse()["count"], 1)
        self.assertEqual(len(self.desk.log()), 1)


class ApiTests(unittest.TestCase):
    def test_boundary(self):
        with tempfile.TemporaryDirectory() as d, Server(Path(d).resolve(), 0) as srv:
            t = threading.Thread(
                target=srv.serve_forever, kwargs={"poll_interval": 0.02}
            )
            t.start()
            try:

                def send(path="/api/review", data=None, **headers):
                    with closing(
                        HTTPConnection("127.0.0.1", srv.server_port, timeout=3)
                    ) as c:
                        body = json.dumps(
                            {"source": "transit", "edition": 2}
                            if data is None
                            else data
                        )
                        c.request(
                            "POST",
                            path,
                            body,
                            {
                                "Origin": srv.origin,
                                "X-Review": srv.key,
                                "Content-Type": "application/json",
                                **headers,
                            },
                        )
                        r = c.getresponse()
                        return r.status, json.loads(r.read())

                code, r = send()
                self.assertEqual((code, r["source"]), (200, "transit"))
                self.assertEqual(send(Origin="http://wrong")[0], 403)
                self.assertEqual(send(Host="wrong")[0], 403)
                self.assertEqual(send(**{"X-Review": "wrong"})[0], 403)
                self.assertEqual(send("/../data")[0], 404)
                self.assertEqual(send(data={"source": "x" * 3000})[0], 413)
                self.assertEqual(
                    send(data={"source": "transit", "edition": True})[0], 400
                )
                self.assertEqual(send("/api/decision", action())[0], 200)
                self.assertEqual(send()[1]["events"][0]["choice"], "approve")
                self.assertEqual(send("/api/benchmark", {})[0], 200)
                self.assertEqual(send("/api/benchmark", {})[0], 429)
                self.assertEqual(send(**{"Content-Type": "text/plain"})[0], 415)
                self.assertEqual(send(**{"Sec-Fetch-Site": "cross-site"})[0], 403)
                recovery = send("/api/recover", {})
                self.assertEqual(
                    recovery, (200, {"count": 1, "restored": True, "rollback": True})
                )
                self.assertEqual(send()[1]["recovery"], [recovery[1]])
                # Simulate losing the committed SQLite file between HTTP requests.
                (Path(d) / "live.db").rename(Path(d) / "held.db")
                self.assertEqual(send()[0], 503)
                self.assertEqual(send("/api/decision", action())[0], 503)
                self.assertFalse((Path(d) / "live.db").exists())
            finally:
                srv.shutdown()
                t.join()
