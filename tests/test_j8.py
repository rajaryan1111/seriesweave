import json
import sqlite3
import tempfile
import threading
import unittest
from contextlib import closing
from http.client import HTTPConnection
from pathlib import Path

from seriesweave.alignment import snapshot
from seriesweave.desk import Desk
from seriesweave.flow import reconcile
from seriesweave.intake import Fault
from seriesweave.web import Server


class AlignmentBoundary(unittest.TestCase):
    def test_payload(self):
        with (
            tempfile.TemporaryDirectory() as root,
            Server(Path(root).resolve()) as server,
        ):
            thread = threading.Thread(target=server.serve_forever, args=(0.02,))
            thread.start()
            try:

                def send(body: bytes, token: str):
                    with closing(
                        HTTPConnection("127.0.0.1", server.server_port, timeout=4)
                    ) as conn:
                        conn.request(
                            "POST",
                            "/api/classification",
                            body,
                            {
                                "Origin": server.origin,
                                "X-Review": token,
                                "Content-Type": "application/json",
                            },
                        )
                        r = conn.getresponse()
                        reply = r.read()
                        self.assertNotIn(server.key.encode(), reply)
                        return r.status, json.loads(reply)

                self.assertEqual(send(b"{}", "invalid")[0], 403)
                for raw in (
                    b'{"at":true}',
                    b'{"at":null}',
                    b'{"at":0,"at":1}',
                    b'{"at":1}',
                    b'{"scores":[]}',
                    b'{"model":"../other"}',
                    b"[]",
                    b"{}" + b" " * 9000,
                ):
                    self.assertTrue(400 <= send(raw, server.key)[0] < 500)
                self.assertEqual(send(b"{}", server.key), (200, snapshot([])))
            finally:
                server.shutdown()
                thread.join()

    def test_feedback_boundary(self):
        with closing(sqlite3.connect(":memory:", isolation_level=None)) as db:
            desk = Desk(db)
            request = {
                "source": "lumen",
                "edition": 2,
                "scope": "05-50",
                "choice": "approve",
                "revision": 0,
                "op": "test",
                "feedback": {
                    "reason": "identity",
                    "version": 1,
                    "view": snapshot([])["view"],
                },
            }
            for changes in (
                {"scope": "x' OR 'x'='x"},
                {"op": "../../other"},
                {"model": "rejected"},
                {"score": 10000},
                {"feedback": None},
                {"revision": True},
                {"scope": "05-11"},
            ):
                with self.assertRaises(Fault):
                    desk.record({**request, **changes})
            self.assertEqual(desk.log(), [])
            desk.record(request)
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("UPDATE decisions SET body=?", (b"{}",))
            self.assertEqual(desk.log(), [request])
            # Simulate damaged storage on this disposable in-memory connection.
            db.execute("DROP TRIGGER fixed")
            db.execute("UPDATE decisions SET body=?", (b"{}",))
            with self.assertRaises(Fault):
                desk.log()

    def test_edge_budget(self):
        side = {str(i): 2 for i in range(9)}
        cases: list[dict[tuple[str, str], int]] = [
            {(x, y): 1 for x in side for y in side},
            {("0", "1"): True},
            {("0", "1"): 10001},
        ]
        for values in cases:
            with self.assertRaises(Fault):
                reconcile(side, side, values)
