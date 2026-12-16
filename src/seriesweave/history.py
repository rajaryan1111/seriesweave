"""Whole-edition selection and full recomputation for one monthly orders target."""

import heapq
import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, localcontext
from typing import Literal

from .intake import Snapshot, decode, digest, require


@dataclass(frozen=True, slots=True)
class Event:
    action: Literal["accept", "notice", "withdraw"]
    received: int
    period: str
    snapshot: Snapshot | None = None


@dataclass(frozen=True, slots=True)
class Timeline:
    events: tuple[Event, ...] = ()

    def _add(self, event: Event) -> "Timeline":
        require(
            bool(re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", event.period))
            and not event.period.startswith("0000")
            and type(event.received) is int
            and 0 <= event.received < 2**63
            and (not self.events or event.received >= self.events[-1].received),
            "invalid_receipt_order",
        )
        require(len(self.events) < 1024, "history_limit")
        return Timeline((*self.events, event))

    def append(self, snap: Snapshot, received: int) -> "Timeline":
        require(decode(snap.raw) == snap, "invalid_evidence")
        next_state = self._add(Event("accept", received, snap.period, snap))
        for event in self.events:
            old = event.snapshot
            if old and old.key == snap.key:
                require(old.raw == snap.raw, "identity_conflict")
                return self
        return next_state

    def notice(self, received: int, period: str = "2026-01") -> "Timeline":
        return self._add(Event("notice", received, period))

    def withdraw(self, received: int, period: str = "2026-01") -> "Timeline":
        return self._add(Event("withdraw", received, period))

    def _visible(self, cutoff: int, period: str, allowed: bool) -> list[Event]:
        require(allowed is True, "denied")
        require(
            type(cutoff) is int and 0 <= cutoff <= len(self.events), "invalid_cutoff"
        )
        return [
            e
            for e in self.events[:cutoff]
            if e.period == period and e.action != "notice"
        ]

    def asof(
        self, cutoff: int, period: str = "2026-01", *, allowed: bool = True
    ) -> Snapshot | None:
        """Select a complete local snapshot. A tombstone stops the search."""
        visible = self._visible(cutoff, period, allowed)
        return visible[-1].snapshot if visible else None

    def published(
        self, on: date, known_by: int, period: str = "2026-01", *, allowed: bool = True
    ) -> Snapshot | None:
        """Latest publisher release on that day among received versions.

        A local tombstone has no independent publisher timestamp.
        """
        rows = [
            e.snapshot
            for e in self._visible(known_by, period, allowed)
            if e.snapshot and e.snapshot.release <= on
        ]
        if not rows:
            return None
        last = max(s.release for s in rows)
        matches = [s for s in rows if s.release == last]
        require(len(matches) == 1, "uncertain_release_order")
        return matches[0]


@dataclass(frozen=True, slots=True, init=False)
class Graph:
    edges: tuple[tuple[str, tuple[str, ...]], ...]
    version: str

    def __init__(self, edges: dict[str, tuple[str, ...]]):
        require(
            0 < len(edges) <= 10000 and sum(map(len, edges.values())) <= 50000,
            "graph_limit",
        )
        for key, inputs in edges.items():
            require(
                key not in ("East", "West")
                and bool(inputs)
                and len(set(inputs)) == len(inputs),
                "invalid_edge",
            )
            require(
                all(
                    re.fullmatch("[A-Za-z][A-Za-z0-9_]{0,31}", s)
                    for s in (key, *inputs)
                ),
                "invalid_name",
            )
        ordered = tuple(sorted((k, tuple(sorted(v))) for k, v in edges.items()))
        object.__setattr__(self, "edges", ordered)
        raw = "\n".join(f"{k}={','.join(v)}" for k, v in ordered)
        object.__setattr__(self, "version", digest(("sum-v1\n" + raw).encode()))

    def plan(self) -> list[str]:
        nodes = dict(self.edges)
        incoming = {k: 0 for k in nodes}
        users: dict[str, list[str]] = {k: [] for k in nodes}
        for node, deps in self.edges:
            for d in deps:
                if d in nodes:
                    incoming[node] += 1
                    users[d].append(node)
        ready = [n for n, count in incoming.items() if count == 0]
        heapq.heapify(ready)
        order = []
        while ready:
            name = heapq.heappop(ready)
            order.append(name)
            for child in users[name]:
                incoming[child] -= 1
                if incoming[child] == 0:
                    heapq.heappush(ready, child)
        require(len(order) == len(nodes), "dependency_cycle")
        return order


REGISTERED = Graph({"EastReport": ("East",), "Total": ("East", "West")})


@dataclass(frozen=True, slots=True)
class Effect:
    name: str
    dependencies: tuple[str, ...]
    graph: str
    reachable: bool | None
    status: str
    before: str | None
    after: str | None
    delta: str | None
    display_changed: bool | None
    sources: tuple[str, ...]
    reason: str


def impact(
    a: Snapshot, b: Snapshot, graph: Graph = REGISTERED, *, allowed: bool = True
) -> tuple[Effect, ...]:
    """Propagate two source identities rather than expanding every path."""
    require(allowed is True, "denied")
    require(decode(a.raw) == a and decode(b.raw) == b, "invalid_evidence")
    require(a.key != b.key or a.digest == b.digest, "identity_conflict")
    rows = [{f.region: f for f in snap.facts} for snap in (a, b)]
    private = any(f.note == "suppressed" for snap in (a, b) for f in snap.facts)
    compatible = (a.measure, a.period, a.publisher) == (
        b.measure,
        b.period,
        b.publisher,
    )
    values: dict[str, tuple[Decimal, Decimal]] = {}
    refs: dict[str, tuple[str, ...]] = {}
    for k in ("East", "West"):
        if (
            private
            or not compatible
            or not all(k in r and r[k].unit == "items" for r in rows)
        ):
            continue
        values[k] = (rows[0][k].amount, rows[1][k].amount)
        refs[k] = tuple(
            f"{snap.key}/{k}@{snap.digest}[{r[k].start},{r[k].end})"
            for snap, r in zip((a, b), rows, strict=True)
        )
    changed = {k for k, (x, y) in values.items() if x != y}
    nodes = dict(graph.edges)
    origins = {k: {k} for k in ("East", "West")}
    bad: set[str] = set()
    result = []
    with localcontext() as ctx:
        ctx.prec = 32
        for name in graph.plan():
            leaves: set[str] = set()
            for d in nodes[name]:
                if d not in origins or d in bad or leaves.intersection(origins[d]):
                    bad.add(name)
                leaves.update(origins.get(d, ()))
            origins[name] = leaves
            reach = bool(changed & leaves)
            why = ""
            if private:
                why = "suppression hold across inventory"
            elif not compatible:
                why = "incompatible edition scope"
            elif name in bad:
                why = "unregistered or overlapping dependency"
            elif not leaves <= values.keys():
                why = "missing or incompatible observation"
            if why:
                result.append(
                    Effect(
                        name,
                        nodes[name],
                        graph.version,
                        True if reach else None,
                        "unresolved",
                        None,
                        None,
                        None,
                        None,
                        (),
                        why,
                    )
                )
                continue
            x = sum((values[k][0] for k in sorted(leaves)), Decimal(0))
            y = sum((values[k][1] for k in sorted(leaves)), Decimal(0))
            proof = tuple(ref for k in sorted(leaves) for ref in refs[k])
            result.append(
                Effect(
                    name,
                    nodes[name],
                    graph.version,
                    reach,
                    "changed" if x != y else "unchanged",
                    format(x.normalize(), "f"),
                    format(y.normalize(), "f"),
                    format((y - x).normalize(), "f"),
                    round(y) != round(x),
                    proof,
                    "sum of disjoint " + ", ".join(sorted(leaves)),
                )
            )
    return tuple(sorted(result, key=lambda r: r.name))
