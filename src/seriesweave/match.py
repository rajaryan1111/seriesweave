"""Bounded exact assignment with a zero-utility unmatched option."""

import math
import re
import unicodedata
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from functools import cache

from .intake import require

LIMIT = 10
conventional = ("direct", "template", "id", "path", "lexical", "cascade")


def assign(
    weights: Sequence[Sequence[int]], budget: int = 120000
) -> tuple[int, tuple[tuple[int, ...], ...]]:
    """Return optimum and support of each decision across ALL optimal plans.

    A mask marks occupied targets. Positive utility only. -1 denotes unmatched.
    """
    n = len(weights)
    m = len(weights[0]) if n else 0
    require(
        n <= LIMIT
        and m <= LIMIT
        and all(
            len(r) == m and all(type(w) is int and abs(w) <= 10000 for w in r)
            for r in weights
        ),
        "assignment_limit",
    )

    def edges(i: int, used: int):
        nonlocal budget
        budget -= m + 1
        require(budget >= 0, "assignment_budget")
        yield -1, 0, used
        for j, w in enumerate(weights[i]):
            bit = 1 << j
            if w > 0 and not used & bit:
                yield j, w, used | bit

    @cache
    def best(i: int, used: int) -> int:
        if i == n:
            return 0
        return max(gain + best(i + 1, nxt) for _, gain, nxt in edges(i, used))

    score = best(0, 0)
    masks = {0}
    support = []
    for i in range(n):
        options: set[int] = set()
        reachable: set[int] = set()
        for mask in masks:
            for j, gain, nxt in edges(i, mask):
                if gain + best(i + 1, nxt) == best(i, mask):
                    options.add(j)
                    reachable.add(nxt)
        masks = reachable
        support.append(tuple(sorted(options)))
    best.cache_clear()
    return score, tuple(support)


@dataclass(frozen=True, slots=True)
class Field:
    key: str
    label: str
    unit: str = "items"
    period: str = "2026-01"
    grain: str = "month"
    definition: str = "orders"
    identifier: str = ""
    description: str = ""


@dataclass(frozen=True, slots=True)
class Decision:
    source: str
    target: str | None
    status: str
    reason: str
    scores: tuple[tuple[str, int], ...]
    vetoes: tuple[tuple[str, str], ...]
    optimal: tuple[str, ...]


def normalize(text: str) -> str:
    return " ".join(
        re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", text).casefold())
    )


def veto(a: Field, b: Field) -> str:
    for axis in ("unit", "period", "grain", "definition"):
        left, right = getattr(a, axis), getattr(b, axis)
        if not left.strip() or not right.strip():
            return "missing_" + axis
        if left != right:
            return "incompatible_" + axis
    return ""


def lexical(a: str, b: str) -> int:
    """Mean token Jaccard and distinct character-trigram cosine, in basis points."""
    x, y = normalize(a), normalize(b)

    def grams(s: str) -> set[str]:
        return {s[i : i + 3] for i in range(len(s) - 2)}

    u, v = set(x.split()), set(y.split())
    g, h = grams(x), grams(y)
    jac = len(u & v) / max(1, len(u | v))
    cos = len(g & h) / math.sqrt(len(g) * len(h)) if g and h else float(x == y)
    return round(5000 * (jac + cos))


def score(a: Field, b: Field, route: str) -> int:
    return explain_score(a, b, route)[0]


def explain_score(a: Field, b: Field, route: str) -> tuple[int, str]:
    direct = a.key == b.key
    template = {"e": "east", "w": "west"}.get(a.key) == b.key
    stable = bool(a.identifier) and a.identifier == b.identifier
    path = normalize(a.label) == normalize(b.label)
    flags = {"direct": direct, "template": template, "id": stable, "path": path}
    if route in flags:
        return 10000 * int(flags[route]), route
    if route == "cascade":
        for i, (rule, hit) in enumerate(flags.items()):
            if hit:
                return 10000 - i * 100, rule
    return lexical(a.label, b.label), "lexical"


def _ordered(fields: Sequence[Field]) -> list[Field]:
    require(len(fields) <= LIMIT, "assignment_limit")
    for f in fields:
        require(
            re.fullmatch("[A-Za-z0-9_-]{1,40}", f.key) is not None, "invalid_identifier"
        )
        for text in (
            f.label,
            f.unit,
            f.period,
            f.grain,
            f.definition,
            f.identifier,
            f.description,
        ):
            require(len(text) <= 128 and text.isprintable(), "invalid_metadata")
        require(bool(normalize(f.label)), "empty_label")
    require(len({f.key for f in fields}) == len(fields), "duplicate_field")
    return sorted(fields, key=lambda f: f.key)


def reconcile(
    sources: Sequence[Field],
    targets: Sequence[Field],
    route: str = "cascade",
    *,
    scorer: Callable[[Field, Field], int] | None = None,
    cutoff: int = 7000,
    rank_only: bool = False,
) -> list[Decision]:
    """Scores and cutoff are integer basis points, not calibrated probabilities."""
    require(
        route in conventional and type(cutoff) is int and 0 <= cutoff <= 10000,
        "invalid_policy",
    )
    src, dst = _ordered(sources), _ordered(targets)
    weights = []
    evidence = []
    for a in src:
        blocked = []
        scores = []
        row = []
        for b in dst:
            reason = veto(a, b)
            if reason:
                blocked.append((b.key, reason))
                row.append(-1)
            else:
                value = scorer(a, b) if scorer else score(a, b, route)
                require(type(value) is int and 0 <= value <= 10000, "invalid_score")
                scores.append((b.key, value))
                row.append(value - cutoff)
        top_tie = False
        if rank_only and scores:
            top = max(row[j] for j, b in enumerate(dst) if not veto(a, b))
            eligible = [
                j for j, b in enumerate(dst) if not veto(a, b) and row[j] == top
            ]
            top_tie = len(eligible) != 1
            row = [int(not top_tie and j in eligible) for j in range(len(dst))]
        weights.append(row)
        evidence.append((tuple(scores), tuple(blocked), top_tie))
    _, options = assign(weights)
    result = []
    for a, choices, (points, vetoes, tie) in zip(src, options, evidence, strict=True):
        support = tuple(dst[j].key if j >= 0 else "(unmatched)" for j in choices)
        target = None
        if not points and vetoes:
            status, why = "hold", "no compatible evidence"
        elif tie or len(choices) != 1:
            status, why = "ambiguous", "tied rank or alternative optimal plans"
        elif choices == (-1,):
            status, why = "unmatched", "no positive available assignment"
        else:
            target = support[0]
            status, why = "matched", "unique across all optimal plans"
        result.append(Decision(a.key, target, status, why, points, vetoes, support))
    return result
