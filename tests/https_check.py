"""Small, read-only production smoke plus guest-only simulated review."""

import hashlib
import json
import sys
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

URL = "https://seriesweave-ultimate.vercel.app"


def request(path, body=None, origin=URL, expected=200):
    headers = {
        "Content-Type": "application/json",
        "X-Desk": "workbench",
        "Origin": origin,
    }
    t = time.monotonic()
    try:
        res = urlopen(Request(URL + path, data=body, headers=headers), timeout=15)
    except HTTPError as err:
        res = err
    with res:
        raw = res.read()
        print(
            path,
            res.status,
            round(1000 * (time.monotonic() - t)),
            "ms",
            len(raw),
            "bytes",
            flush=True,
        )
        assert res.status == expected
        assert "frame-ancestors 'none'" in res.headers["Content-Security-Policy"]
        assert res.headers["X-Content-Type-Options"] == "nosniff"
        assert res.headers["X-Frame-Options"] == "DENY"
        assert res.headers["Strict-Transport-Security"]
        assert res.headers.get("Access-Control-Allow-Origin") in (None, URL)
        if path.startswith("/api"):
            assert "no-store" in res.headers["Cache-Control"]
            json.loads(raw)
        return raw


def api(path, *args, **kwargs) -> dict:
    obj = json.loads(request(path, *args, **kwargs))
    assert isinstance(obj, dict)
    return obj


def post(op, session="", **args):
    return api(
        "/api/desk",
        json.dumps({"request": {"op": op, **args}, "session": session}).encode(),
    )


def main():
    for f in ["index.html", "app.css", "app.js"]:
        raw = request("/" + (f if f != "index.html" else ""))
        assert raw == Path("public", f).read_bytes()
        print(f, hashlib.sha256(raw).hexdigest())
    assert api("/api")["ai"] == "Recorded only"
    assert api("/api/")["ai"] == "Recorded only"
    assert api("/api/health") == {"status": "ok"}
    assert api("/api/ready")["comparisons"] == 44
    session = post("state")["session"]
    snap = post("vintages", session)["result"]["series"]
    row = snap[0]["rows"][0]
    assert row["delta"] == row["revised"] - row["first"] == -189
    edition = post("editions", session, series="rail", day="2026-08-14")["result"]
    assert len(edition["rows"]) == 2
    for payload, code in [
        (b"{", 400),
        (b'{"request":{},"request":{},"session":""}', 400),
        (b'{"request":{"op":"ask"},"session":"x"}', 401),
        (b"{}", 400),
        (b"a" * 8193, 413),
    ]:
        assert "error" in api("/api/desk", payload, expected=code)
    api("/api/desk", b"{}", origin="https://invalid.example", expected=403)
    if "--limit" in sys.argv:
        for _ in range(8):
            api("/api/desk", expected=405)
        api("/api/desk", expected=429)
    print("PASS HTTPS smoke")


if __name__ == "__main__":
    main()
