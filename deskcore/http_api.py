import hashlib
import json
import os
import threading
import time
from collections import OrderedDict
from http.server import BaseHTTPRequestHandler

from .common import Stop, canon
from .service import Expired, ready, serve

_lock = threading.Lock()
_windows = OrderedDict()


def allowed(address, kind):
    client = (hashlib.sha256(address.encode()).digest(), kind)
    now = time.monotonic()
    with _lock:
        start, count = _windows.pop(client, (now, 0))
        if now - start >= 60:
            start, count = now, 0
        _windows[client] = (start, count + 1)
        if len(_windows) > 2048:
            _windows.popitem(last=False)
    return count < (8 if kind == "bad" else 90)


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise Stop("Duplicate field")
    return obj


class Endpoint(BaseHTTPRequestHandler):
    route = ""

    def log_message(self, format, *args):
        pass

    def reply(self, status, body):
        payload = canon(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "private, no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        if status == 429:
            self.send_header("Retry-After", "60")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(payload)

    def client(self):
        if os.environ.get("VERCEL"):
            return self.headers.get("X-Forwarded-For", "unknown").split(",")[0].strip()
        return self.client_address[0]

    def deny(self):
        if not allowed(self.client(), "bad"):
            return self.reply(429, {"error": "Wait one minute"})
        return self.reply(405, {"error": "Unsupported method"})

    do_OPTIONS = do_PUT = do_DELETE = do_PATCH = deny

    def do_GET(self):
        if self.route == "desk":
            return self.deny()
        if not allowed(self.client(), "read"):
            return self.reply(429, {"error": "Wait one minute"})
        try:
            result = ready() if self.route == "ready" else {"status": "ok"}
        except (KeyError, RuntimeError, OSError, TypeError, IndexError, ValueError):
            return self.reply(503, {"error": "Evidence unavailable"})
        self.reply(200, result)

    do_HEAD = do_GET

    def do_POST(self):
        if self.route != "desk":
            return self.deny()
        if not allowed(self.client(), "desk"):
            return self.reply(429, {"error": "Wait one minute"})
        host = self.headers.get("Host", "")
        scheme = (
            "http"
            if not os.environ.get("VERCEL") and host.startswith("127.0.0.1:")
            else "https"
        )
        if (
            not host
            or self.headers.get("Origin") != scheme + "://" + host
            or self.headers.get("X-Desk") != "workbench"
            or self.headers.get("Sec-Fetch-Site", "same-origin") != "same-origin"
        ):
            return self.reply(403, {"error": "Same origin required"})
        if self.headers.get_content_type() != "application/json" or self.headers.get(
            "Content-Encoding"
        ):
            return self.reply(415, {"error": "JSON required"})
        try:
            lengths = self.headers.get_all("Content-Length", [])
            if (
                self.headers.get("Transfer-Encoding")
                or len(lengths) != 1
                or not lengths[0].isdigit()
                or not 0 < int(lengths[0]) <= 8192
            ):
                return self.reply(413, {"error": "Invalid request size"})
            raw = self.rfile.read(int(lengths[0]))
            if len(raw) != int(lengths[0]):
                raise Stop("Incomplete request")
            result = serve(json.loads(raw.decode(), object_pairs_hook=unique))
        except Expired as error:
            return self.reply(401, {"error": str(error)})
        except Stop as error:
            return self.reply(400, {"error": str(error)})
        except (ValueError, RecursionError):
            return self.reply(400, {"error": "Malformed request"})
        except (KeyError, RuntimeError, OSError, TypeError, IndexError):
            return self.reply(503, {"error": "Workbench unavailable"})
        self.reply(200, result)
