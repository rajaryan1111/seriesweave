import sqlite3
import tempfile
import threading
import unittest
from contextlib import closing
from http.client import HTTPConnection
from pathlib import Path

from seriesweave.desk import Desk
from seriesweave.intake import Fault
from seriesweave.ledger import connect
from seriesweave.web import Server


class SessionBoundary(unittest.TestCase):
    def test_request_envelope(self):
        with tempfile.TemporaryDirectory() as d, Server(Path(d).resolve()) as s:
            thread = threading.Thread(target=s.serve_forever, args=(0.02,))
            thread.start()
            try:

                def send(*headers, body=b"{}"):
                    with closing(
                        HTTPConnection("127.0.0.1", s.server_port, timeout=4)
                    ) as c:
                        c.putrequest("POST", "/api/models")
                        for name, v in (
                            ("X-Review", s.key),
                            ("Origin", s.origin),
                            ("Content-Length", str(len(body))),
                            ("Content-Type", "application/json"),
                            *headers,
                        ):
                            c.putheader(name, v)
                        c.endheaders(body)
                        response = c.getresponse()
                        self.assertNotIn(s.key.encode(), response.read())
                        return response.status

                self.assertEqual(
                    send(
                        ("Sec-Fetch-Site", "same-origin"),
                        ("Sec-Fetch-Site", "cross-site"),
                    ),
                    403,
                )
                self.assertEqual(send(("Content-Encoding", "gzip")), 403)
                self.assertEqual(send(("Origin", s.origin)), 403)
                self.assertEqual(send(("X-Review", s.key)), 403)
                self.assertEqual(send(("Content-Length", "2")), 413)
                self.assertEqual(send(body=b'{"x":1,"x":2}'), 400)
                self.assertEqual(send(body=b"[" * 1024 + b"]" * 1024), 400)
                self.assertEqual(send(body=b"x" * 2049), 413)
                self.assertEqual(send(), 200)
                with closing(connect(Path(d).resolve())) as db:
                    db.execute("INSERT INTO cursor_state VALUES(1,1,'x')")
                self.assertEqual(send(), 503)
            finally:
                s.shutdown()
                thread.join()

    def test_legacy_recovery_after_feedback(self):
        from seriesweave.desk import review
        from seriesweave.intake import digest
        from seriesweave.learning import encode

        with (
            tempfile.TemporaryDirectory() as folder,
            closing(connect(Path(folder).resolve())) as db,
        ):
            d = Desk(db)
            legacy = {
                "source": "transit",
                "edition": 2,
                "scope": "Elm",
                "op": "old",
                "revision": 0,
                "choice": "approve",
            }
            d.record(legacy)
            view = review("transit", 2)
            feedback = {"version": 1, "reason": "lineage", "view": digest(encode(view))}
            d.record(
                {
                    **legacy,
                    "scope": "edition",
                    "op": "new",
                    "revision": 1,
                    "feedback": feedback,
                }
            )
            self.assertEqual(d.rehearse()["count"], 2)
            self.assertEqual(d.log()[0], legacy)
            db.execute("DROP TRIGGER fixed")
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("UPDATE decisions SET body=zeroblob(2049) WHERE seq=2")
            db.execute("UPDATE decisions SET body=zeroblob(2048) WHERE seq=2")
            with self.assertRaises(Fault):
                d.rehearse()
