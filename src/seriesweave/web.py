"""Single-user loopback review. Trusted local processes only."""

import json
import secrets
import sqlite3
import sys
import tempfile
import time
from contextlib import closing
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import cast

from .desk import Desk, benchmark, review
from .intake import Fault, digest, require
from .learning import encode
from .ledger import connect
from .lifecycle import summary

ASSETS = {
    "/icon.svg": ("icon.svg", "image/svg+xml"),
    "/": ("index.html", "text/html"),
    "/desk.js": ("desk.js", "text/javascript"),
    "/desk.css": ("desk.css", "text/css"),
}


class Server(HTTPServer):
    def __init__(self, root: Path, port: int = 0, *, pilot_dir: Path | None = None):
        self.pilot = None
        self.pilot_sha = None
        if pilot_dir is not None:
            from .controls import controls, eligibility
            from .pilot import isolated

            raw = isolated(pilot_dir)
            self.pilot_sha = digest(raw)
            comparison = controls(raw)
            self.pilot = {
                "series": json.loads(raw),
                "comparison": comparison,
                "gate": eligibility(comparison),
                "sha": self.pilot_sha,
            }
        super().__init__(("127.0.0.1", port), Handler)
        self.root = root
        self.origin = f"http://127.0.0.1:{self.server_port}"
        self.key = secrets.token_hex(32)
        self.last_bench = -10.0
        self.file = root / "live.db"
        with closing(connect(root)) as db:
            self.witness = Desk(db, pilot_sha=self.pilot_sha).checkpoint()
            self.identity = self.file.stat()
        self.recovery: list[dict] = []

    def handle_error(self, request, client_address):
        print("Request interrupted", flush=True)


def pairs(items):
    obj = dict(items)
    if len(items) != len(obj):
        raise Fault("duplicate")
    return obj


class Handler(BaseHTTPRequestHandler):
    timeout = 3
    server_version = "Review"
    sys_version = ""

    def log_message(self, format, *args):
        pass

    def reply(self, status: int, body: bytes, kind: str = "application/json"):
        self.close_connection = True
        self.send_response(status)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header(
            "Permissions-Policy", "camera=(), microphone=(), geolocation=()"
        )
        self.send_header("Connection", "close")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; img-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'",
        )
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def send_error(self, code, message=None, explain=None):
        self.reply(code, encode({"error": "request_denied"}))

    def valid(self):
        s = cast(Server, self.server)
        return (
            self.headers.get_all("Host") == [s.origin[7:]]
            and self.headers.get_all("Sec-Fetch-Site")
            in (None, ["none"], ["same-origin"])
            and not self.headers.get_all("Content-Encoding")
            and not self.headers.get_all("Expect")
            and not self.headers.get_all("Upgrade")
            and sum(len(k) + len(v) for k, v in self.headers.items()) <= 8192
            and len(self.headers) <= 32
            and not self.headers.get_all("Transfer-Encoding")
        )

    def do_GET(self):
        if not self.valid():
            return self.send_error(403)
        if self.path not in ASSETS:
            return self.send_error(404)
        name, kind = ASSETS[self.path]
        p = Path(__file__).with_name("ui") / name
        if p.is_symlink() or p.parent.is_symlink() or not p.is_file():
            return self.send_error(404)
        self.reply(
            200,
            p.read_bytes().replace(
                b"SESSION_KEY", cast(Server, self.server).key.encode()
            ),
            kind,
        )

    def do_POST(self):
        server = cast(Server, self.server)
        if (
            not self.valid()
            or self.headers.get_all("Origin") != [server.origin]
            or self.headers.get_all("X-Review") != [server.key]
        ):
            return self.send_error(403)
        if self.headers.get_all("Content-Type") != ["application/json"]:
            return self.send_error(415)
        length = self.headers.get("Content-Length", "")
        if (
            not length.isascii()
            or not length.isdecimal()
            or len(length) > 4
            or self.headers.get_all("Content-Length") != [length]
            or int(length) > 2048
        ):
            return self.send_error(413)
        if self.path not in (
            "/api/review",
            "/api/decision",
            "/api/models",
            "/api/pilot",
            "/api/classification",
            "/api/recover",
            "/api/benchmark",
        ):
            return self.send_error(404)
        try:
            body = self.rfile.read(int(length))
            if len(body) != int(length):
                raise Fault("length")
            data = json.loads(body.decode("utf8"), object_pairs_hook=pairs)
            if type(data) is not dict:
                raise Fault("request")
            if (
                not server.file.is_file()
                or server.file.is_symlink()
                or server.file.stat().st_ino != server.identity.st_ino
                or server.file.stat().st_dev != server.identity.st_dev
            ):
                return self.send_error(503)
            with closing(connect(server.root)) as db:
                desk = Desk(db, pilot_sha=server.pilot_sha)
                try:
                    current = desk.checkpoint()
                except (Fault, ValueError, RecursionError):
                    return self.send_error(503)
                if current != server.witness:
                    return self.send_error(503)
                if self.path == "/api/decision":
                    seq, server.witness = desk.record_at(data, server.witness)
                    out = {"seq": seq}
                elif self.path == "/api/review" and set(data) == {"source", "edition"}:
                    view = review(data["source"], data["edition"])
                    out = {
                        **view,
                        "view": digest(encode(view)),
                        "events": desk.log(),
                        "recovery": server.recovery,
                    }
                elif self.path == "/api/classification":
                    from .alignment import snapshot

                    require(
                        not data or (set(data) == {"at"} and type(data["at"]) is int),
                        "request",
                    )
                    out = snapshot(desk.log(), data.get("at"))
                elif data:
                    raise Fault("request")
                elif self.path == "/api/pilot":
                    out = {"evidence": server.pilot, "events": desk.log()}
                elif self.path == "/api/models":
                    out = summary()
                elif self.path == "/api/recover":
                    out = desk.rehearse()
                    server.recovery.append(out)
                    del server.recovery[:-16]
                elif self.path == "/api/benchmark":
                    now = time.monotonic()
                    if now - server.last_bench < 3:
                        return self.send_error(429)
                    server.last_bench = now
                    out = benchmark()
                else:
                    raise Fault("request")
            self.reply(200, encode(out))
        except Fault as exc:
            if str(exc) == "witness":
                return self.send_error(503)
            self.reply(
                409
                if str(exc)
                in (
                    "stale",
                    "conflict",
                    "already_decided",
                    "unresolved",
                    "rejected_mapping",
                )
                else 400,
                encode({"error": str(exc)}),
            )
        except (ValueError, RecursionError):
            self.send_error(400)
        except (OSError, sqlite3.Error):
            self.send_error(503)


def main():
    args = sys.argv[1:]
    if args and (len(args) != 2 or args[0] != "--pilot"):
        raise SystemExit("Expected --pilot and an absolute private directory")
    try:
        serve(Path(args[1]) if args else None)
    except (OSError, Fault):
        raise SystemExit("Cannot verify local session. Service stopped.") from None


def serve(pilot_dir: Path | None):
    with (
        tempfile.TemporaryDirectory() as folder,
        Server(Path(folder).resolve(), pilot_dir=pilot_dir) as server,
    ):
        print(server.origin, flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
