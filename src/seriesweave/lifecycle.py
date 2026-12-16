"""Closed review registry. The two learned candidates can never dispatch."""

import json
from pathlib import Path

from .experiment import FEATURES
from .intake import Fault, digest, require
from .learning import encode

PLAN = "3fb186843c80aed5516e7a7faba9eb3cb1250e0fc85b384d47e5f04d2df0a120"
RESULT = "8fc50ec1840722e90a72c9f219615511abdf53a1a2c07fe43c758a97900f42fe"
ARTIFACT = "372b2b894bf26a42896b5249c682413323b291904fdc2140c904861ba0624a8e"
STATUS = {
    "e6": "rejected",
    "pair": "rejected",
    "point": "rejected",
    "cascade": "default",
    "id": "control",
}


def build(plan: dict, result: dict) -> bytes:
    require(
        digest(encode(plan)) == PLAN
        and digest(encode(result)) == RESULT
        and result["plan"] == PLAN
        and not result["eligible"],
        "evidence",
    )
    reports = {
        k: {a: b for a, b in v.items() if a != "ledger"}
        for k, v in result["reports"].items()
    }
    return encode(
        {
            **{
                k: plan[k]
                for k in (
                    "version",
                    "features",
                    "seed",
                    "pins",
                    "weights",
                    "cuts",
                    "calibration",
                )
            },
            "status": STATUS,
            "config": {
                "l2": 1,
                "max_steps": 60,
                "gradient": 1e-7,
                "intercept_penalty": 0,
                "bins": 5,
            },
            "plan": PLAN,
            "evaluation": RESULT,
            "gates": result["gates"],
            "reports": reports,
        }
    )


def artifact() -> bytes:
    path = Path(__file__).with_name("comparison.json")
    require(path.is_file() and not path.is_symlink(), "artifact_path")
    with path.open("rb") as stream:
        return stream.read(131073)


def load(blob: bytes) -> dict:
    require(
        type(blob) is bytes and len(blob) <= 131072 and digest(blob) == ARTIFACT,
        "integrity",
    )
    obj = json.loads(blob)
    require(
        obj["version"] == 1
        and tuple(obj["features"]) == FEATURES
        and obj["status"] == STATUS
        and obj["evaluation"] == RESULT
        and encode(obj) == blob,
        "schema",
    )
    return obj


class Registry:
    """No caller may install a model. Changes here simulate local replay only."""

    def __init__(self):
        self._active = "cascade"
        self.events: list[dict[str, str]] = []

    @property
    def active(self):
        return self._active

    def _record(self, target: str, reason: str):
        self.events.append({"before": self._active, "after": target, "reason": reason})
        del self.events[:-64]
        self._active = target

    def select(self, name: str):
        if name not in ("cascade", "id"):
            self._record(self.active, "not_qualified")
            raise Fault("not_qualified")
        self._record(name, "select")

    def rollback(self):
        self._record("cascade", "rollback")

    def inspect(self, blob: bytes):
        try:
            return load(blob)
        except Fault:
            self._record("cascade", "integrity")
            return None


def summary() -> dict:
    reg = Registry()
    try:
        obj = reg.inspect(artifact())
    except (Fault, OSError):
        obj = reg.inspect(b"")
    if obj is None:
        return {"active": reg.active, "events": reg.events, "available": False}
    residual = None
    report = Path(__file__).with_name("residual-report.json")
    try:
        if not report.is_symlink() and report.is_file():
            with report.open("rb") as stream:
                residual = residual_evidence(stream.read(16385))
    except (OSError, Fault):
        residual = None
    reg.select("id")
    try:
        reg.select("point")
    except Fault:
        reg.rollback()
    return {
        "active": reg.active,
        "events": reg.events,
        "available": True,
        "residual": residual,
        "artifact": ARTIFACT,
        "gates": obj["gates"],
        "reports": obj["reports"],
        "status": obj["status"],
    }


def residual_evidence(raw: bytes) -> dict:
    """Display only. The pin covers the precise offline evidence, never executable data."""
    require(
        len(raw) <= 16384
        and digest(raw)
        == "aa0061ef76da2341b392f0b7b4b1c3fc417c41836685144adf586b0b8a48bdb5",
        "integrity",
    )
    return json.loads(raw)
