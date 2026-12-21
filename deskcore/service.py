"""Stateless guest demo. Only the signed browser snapshot can change."""

import base64
import hashlib
import hmac
import json
import os
import secrets
import time
from pathlib import Path

from .common import Stop, canon, sha
from .official import OfficialReview
from .pin import PIN
from .revisions import investigation


def load():
    raw = Path(__file__).with_name("records.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != PIN:
        raise RuntimeError("Recording unavailable")
    return json.loads(raw)


DATA = load()
CASES = {c["id"]: c for c in DATA["state"]["items"]}


class Expired(Stop):
    pass


def key():
    secret = os.environ.get("DEMO_KEY", "").strip()
    if len(secret) != 64 or any(c not in "0123456789abcdef" for c in secret):
        raise RuntimeError("Unavailable")
    return bytes.fromhex(secret)


def ready():
    key()
    series = investigation()
    if len(CASES) != 20 or sum(len(s["rows"]) for s in series) != 44:
        raise RuntimeError("Incomplete evidence")
    return {
        "status": "ready",
        "mode": "recorded",
        "series": len(series),
        "comparisons": 44,
    }


def sign(body):
    return hmac.new(
        key(), ("desk-v1:" + PIN + body).encode(), hashlib.sha256
    ).hexdigest()


def open_tab(token, op):
    now = int(time.time())
    if token == "" and op == "state":
        return {
            "nonce": secrets.token_hex(16),
            "start": now,
            "changes": {},
            "official": None,
        }
    if isinstance(token, str) and token.isascii() and len(token) <= 6000:
        body, _, mac = token.partition(".")
        if hmac.compare_digest(sign(body), mac):
            tab = json.loads(base64.urlsafe_b64decode(body))
            if 0 <= now - tab["start"] < 3600:
                return tab
    raise Expired("Demo expired. Reload for a fresh session.")


def snapshot(tab, ident):
    item = CASES[ident]
    born = tab["start"] * 1000
    state, reason, modified, rev = tab["changes"].get(
        ident, [item["state"], "", born, 1]
    )
    if state == "forgotten":
        raise Stop("Case removed")
    receipt = (
        item["receipt"]
        if state == item["state"]
        else sha([item["receipt"], state, reason])
    )
    info = {
        "parent": None,
        "action": "",
        "created": born * 10**6,
        "modified": modified * 10**6,
        "revision": rev,
        "correction": reason,
        "digest": sha([tab["nonce"], receipt, modified, rev]),
    }
    return {**item, "receipt": receipt, "state": state}, info


def dispatch(tab, r):
    op = r["op"]
    if op == "state" and len(r) == 1:
        items = []
        memory = {}
        for ident in CASES:
            if tab["changes"].get(ident, [None])[0] == "forgotten":
                continue
            item, memory[ident] = snapshot(tab, ident)
            items.append(item)
        return {**DATA["state"], "items": items, "memory": memory}
    if op == "vintages" and len(r) == 1:
        return {"series": investigation()}
    if op == "ranks" and len(r) == 1:
        return DATA["ranks"]
    if op.startswith("official-"):
        desk = OfficialReview()
        desk.slot = tab["official"]
        result = desk.apply(r)
        tab["official"] = desk.slot
        return result
    day = r.get("day", "")
    if op in ("editions", "context", "recall") and day not in DATA["state"]["days"]:
        raise Stop("Unknown cutoff")
    if (
        op == "editions"
        and set(r) == {"op", "series", "day"}
        and r["series"] in DATA["editions"]
    ):
        return DATA["editions"][r["series"]][day]
    if op == "recall" and set(r) == {"op", "question", "day"}:
        for ident in reversed(CASES):
            if tab["changes"].get(ident, [None])[0] != "approved":
                continue
            case, meta = snapshot(tab, ident)
            if (
                not meta["correction"]
                and case["day"] <= day
                and case["rows"][0]["title"].casefold()
                == r["question"].strip().casefold()
            ):
                return {"id": ident}
        raise Stop("No approved exact title at this cutoff")
    ident = r.get("id", "")
    if ident not in CASES:
        raise Stop("Unsupported operation or investigation")
    case, meta = snapshot(tab, ident)
    current = case["state"]
    approved = current == "approved" and not meta["correction"]

    def save(state, reason=""):
        tab["changes"][ident] = [
            state,
            reason,
            int(time.time() * 1000),
            meta["revision"] + 1,
        ]
        return {"state": state}

    if op == "review" and set(r) == {"op", "id", "receipt", "decision"}:
        decision = r["decision"]
        if (
            decision not in ("approved", "declined")
            or ident not in DATA["verified"]
            or CASES[ident]["receipt"] != r["receipt"]
        ):
            raise Stop("Invalid review")
        if current == decision and not meta["correction"]:
            return {"state": current}
        if current != "pending":
            raise Stop("Review already decided")
        return save(decision)
    if meta["digest"] != r.get("digest"):
        raise Stop("Stale case")
    if op == "memory" and set(r) == {"op", "id", "digest", "reason"}:
        reason = r["reason"]
        if reason == "reset":
            tab.update(nonce=secrets.token_hex(16), changes={}, official=None)
            return {"reset": True}
        if reason == "forget":
            return save("forgotten")
        if approved and reason in {"dispute amount", "dispute definition", "withdraw"}:
            return save("declined", reason)
    if approved:
        verified = DATA["verified"][ident]
        if (
            op == "context"
            and set(r) == {"op", "id", "digest", "day"}
            and day == case["day"]
        ):
            return {
                **verified["context"],
                "chain": [{"id": ident, "digest": meta["digest"]}],
            }
        if op == "export" and set(r) == {"op", "id", "digest"}:
            evidence = verified["export"]
            if (
                evidence["verification"] != case["proof"]
                or evidence["sources"] != case["rows"]
                or evidence["math"] != case["calculation"]
            ):
                raise Stop("Invalid evidence")
            return {**evidence, "demo_review": meta["digest"]}
    raise Stop("Request requires a current approval or valid action")


def serve(envelope):
    if type(envelope) != dict or set(envelope) != {"session", "request"}:
        raise Stop("Invalid envelope")
    r = envelope["request"]
    if (
        type(r) != dict
        or "op" not in r
        or not all(
            isinstance(v, str) and len(v) <= 180 and v.isprintable() for v in r.values()
        )
    ):
        raise Stop("Invalid fields")
    tab = open_tab(envelope["session"], r["op"])
    result = dispatch(tab, r)
    body = base64.urlsafe_b64encode(canon(tab).encode()).decode()
    return {"result": result, "session": body + "." + sign(body)}
