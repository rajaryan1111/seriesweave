"""Offline, authored engineering challenge. Never authorizes a mapping."""

import itertools
import json
import math
import random
from collections import Counter
from dataclasses import asdict, dataclass, replace
from functools import cache

from .intake import Fault, digest, require
from .match import Decision, Field, conventional, lexical, normalize, reconcile

SEED = 1729
CONTROLS = (*conventional, "combined", "strong")


@dataclass(frozen=True)
class Group:
    publisher: str
    layout: str
    period: str
    entities: tuple[str, ...]
    left: tuple[Field, ...]
    right: tuple[Field, ...]
    truth: dict[str, str | None]


def groups() -> list[Group]:
    rng = random.Random(SEED)
    result = []
    for i, order in enumerate(itertools.permutations(range(4))):
        period = f"{2024 + i // 12}-{1 + i % 12:02}"
        names = ["Atlantic", "West", "Hill", "Lake", "Bay", "Plain"]
        other = ["Eastern", "West", "Ridge", "Lake", "Harbor", "Steppe"]
        rng.shuffle(names_copy := list(range(6)))
        entities = tuple(f"place{i}_{j}" for j in range(6))
        left = []
        right = []
        truth: dict[str, str | None] = {}
        absent = names_copy[-1]
        for j in names_copy:
            identity = entities[j] if rng.random() < 0.2 else ""
            parts = [other[j], rng.choice(["Purchases", "Orders"]), "monthly", "net"]
            label = " ".join(parts[k] for k in order)
            desc = f"Count of confirmed shipments to {names[j]} district"
            hint = rng.choice(
                [
                    desc,
                    desc.replace("confirmed", "paid"),
                    "",
                    "Count of confirmed shipments",
                ]
            )
            a = Field(
                f"src{i}_{j}",
                label,
                period=period,
                description=hint,
                identifier=identity,
            )
            b = Field(
                f"dst{i}_{names_copy.index(j)}",
                f"Orders {names[j]} net monthly",
                period=period,
                description=desc,
                identifier=identity,
            )
            left.append(a)
            if j != absent:
                right.append(b)
            truth[a.key] = None if j == absent else b.key
        rng.shuffle(right)
        result.append(
            Group(
                f"Fiction{i}",
                "".join(map(str, order)),
                period,
                entities,
                tuple(left),
                tuple(right),
                truth,
            )
        )
    return result


def validate(data: list[Group]) -> None:
    require(len(data) == 24 and data == groups(), "split_mismatch")
    for attr in ("publisher", "layout", "period"):
        require(len({getattr(g, attr) for g in data}) == 24, "overlap")
    require(len({e for g in data for e in g.entities}) == 144, "entity_overlap")
    require(
        all(x.period < y.period for x, y in itertools.pairwise(data)), "time_overlap"
    )


def encode(obj: object) -> bytes:
    return json.dumps(
        obj, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode()


def fingerprint(data: list[Group]) -> str:
    return digest(encode([asdict(g) for g in data]))


def grams(text: str) -> Counter[str]:
    s = normalize(text)
    return Counter(s[j : j + n] for n in range(3, 6) for j in range(len(s) - n + 1))


def vocabulary(data: list[Group]) -> dict[str, float]:
    docs = [
        grams(s)
        for g in data
        for f in g.left + g.right
        for s in (f.label, f.description)
    ]
    df = Counter(k for d in docs for k in d)
    return {k: 1 + math.log((1 + len(docs)) / (1 + df[k])) for k in sorted(df)}


def extractor(idf: dict[str, float]):
    @cache
    def vector(s: str):
        v = {k: n * idf[k] for k, n in grams(s).items() if k in idf}
        return v, math.sqrt(math.fsum(x * x for x in v.values())), math.fsum(v.values())

    def pair(s: str, t: str):
        a, b = set(normalize(s).split()), set(normalize(t).split())
        x, x2, x1 = vector(s)
        y, y2, y1 = vector(t)
        if not a or not b:
            return (0.0, 0.0, 0.0)
        cos = (
            math.fsum(v * y.get(k, 0.0) for k, v in x.items()) / (x2 * y2)
            if x2 * y2
            else 0.0
        )
        diff = math.fsum(
            abs(x.get(k, 0.0) - y.get(k, 0.0)) for k in sorted(x.keys() | y.keys())
        ) / (x1 + y1 or 1.0)
        return len(a & b) / len(a | b), cos, diff

    def features(a: Field, b: Field):
        return (
            *pair(a.label, b.label),
            *pair(a.description, b.description),
            float(bool(a.identifier) and a.identifier == b.identifier),
        )

    return features


def solve(h: list[list[float]], g: list[float]) -> list[float]:
    """Tiny pivoted system H d = g."""
    rows = [r + [v] for r, v in zip(h, g, strict=True)]
    for j in range(len(rows)):
        p = max(range(j, len(rows)), key=lambda i: abs(rows[i][j]))
        rows[j], rows[p] = rows[p], rows[j]
        pivot = rows[j][j]
        require(abs(pivot) > 1e-12, "singular")
        rows[j] = [x / pivot for x in rows[j]]
        for i, r in enumerate(rows):
            if i != j:
                rows[i] = [x - r[j] * y for x, y in zip(r, rows[j], strict=True)]
    return [r[-1] for r in rows]


def sigmoid(z: float) -> float:
    e = math.exp(-abs(z))
    return 1 / (1 + e) if z >= 0 else e / (1 + e)


def fit_logit(samples: list[tuple[tuple[float, ...], int]]) -> tuple[float, ...]:
    require({y for _, y in samples} == {0, 1}, "missing_class")
    n = len(samples[0][0]) + 1
    require(
        1 <= n <= 8
        and all(
            len(x) == n - 1 and all(abs(v) <= 1.00001 for v in x) for x, _ in samples
        ),
        "features",
    )
    data = [((1.0, *x), y) for x, y in samples]

    def loss(w: list[float]):
        total = sum(v * v for v in w[1:]) / 2
        for x, y in data:
            z = math.sumprod(w, x)
            total += max(z, 0) - y * z + math.log1p(math.exp(-abs(z)))
        return total

    w = [0.0] * n
    for _ in range(60):
        g = [0.0, *w[1:]]
        h = [[float(i == j and i > 0) for j in range(n)] for i in range(n)]
        for x, y in data:
            p = sigmoid(math.sumprod(w, x))
            for i, u in enumerate(x):
                g[i] += (p - y) * u
                for j, v in enumerate(x):
                    h[i][j] += p * (1 - p) * u * v
        if max(map(abs, g)) < 1e-7:
            return tuple(w)
        d = solve(h, g)
        old = loss(w)
        for k in range(25):
            trial = [w[i] - d[i] * 2**-k for i in range(n)]
            if loss(trial) <= old + 1e-12:
                w = trial
                break
        else:
            raise Fault("line_search")
    raise Fault("nonconvergence")


@dataclass(frozen=True)
class Model:
    training: str
    idf: dict[str, float]
    weights: tuple[float, ...]
    version: int = 1

    def dump(self) -> bytes:
        return encode(asdict(self))


def train(data: list[Group]) -> Model:
    require(data == groups()[:12], "training_split")
    idf = vocabulary(data)
    features = extractor(idf)
    samples = [
        (features(a, b), int(g.truth[a.key] == b.key))
        for g in data
        for a in g.left
        for b in g.right
    ]
    return Model(fingerprint(data), idf, fit_logit(samples))


def load(raw: bytes, expected: str, training: str) -> Model:
    """Expected digest comes from a trusted fit, never from the artifact."""
    require(len(raw) <= 1000000 and digest(raw) == expected, "model_digest")
    try:
        obj = json.loads(raw.decode("utf8"))
    except (RecursionError, ValueError):
        raise Fault("model_json") from None
    require(
        type(obj) is dict and set(obj) == {"weights", "training", "idf", "version"},
        "model_schema",
    )
    fit = groups()[:12]
    require(
        training == obj["training"] == fingerprint(fit) and obj["version"] == 1,
        "model_lineage",
    )
    w = obj["weights"]
    if not isinstance(w, list):
        raise Fault("model_weights")
    require(
        len(w) == 8 and all(type(v) is float and abs(v) <= 100 for v in w),
        "model_weights",
    )
    model = Model(training, vocabulary(fit), tuple(w))
    require(raw == model.dump(), "model_canonical")
    return model


def decide(
    group: Group,
    route: str,
    cutoff: int,
    model: Model | None,
    *,
    rank: bool = False,
    withdrawn: bool = False,
) -> list[Decision]:
    if withdrawn:
        return reconcile(group.left, group.right)
    if route in conventional:
        return reconcile(group.left, group.right, route, cutoff=cutoff, rank_only=rank)
    require(route in ("combined", "strong", "learned", "no_id", "no_desc"), "route")
    features = extractor(model.idf) if model else None

    def score(a: Field, b: Field) -> int:
        if route == "combined":
            return lexical(a.label + " " + a.description, b.label + " " + b.description)
        if route == "strong":
            return max(
                lexical(a.label, b.label),
                lexical(a.description, b.description)
                if a.description and b.description
                else 0,
                10000 if a.identifier and a.identifier == b.identifier else 0,
            )
        if model is None or features is None:
            raise Fault("model_required")
        if route == "no_id":
            a = replace(a, identifier="")
        if route == "no_desc":
            a = replace(a, description="")
        z = math.sumprod(model.weights, (1.0, *features(a, b)))
        return round(10000 * sigmoid(z))

    return reconcile(
        group.left, group.right, cutoff=cutoff, scorer=score, rank_only=rank
    )


def assess(
    data: list[Group], route: str, cutoff: int, model: Model | None, rank: bool = False
):
    ledger = []
    correct = accepted = matchable = absent_errors = 0
    for group in data:
        for d in decide(group, route, cutoff, model, rank=rank):
            expected = group.truth[d.source]
            require(d.target not in dict(d.vetoes), "veto_bypass")
            matchable += int(expected is not None)
            if d.target is not None:
                accepted += 1
                correct += int(expected == d.target)
                absent_errors += int(expected is None)
            ledger.append(
                {"producer": group.publisher, "expected": expected, **asdict(d)}
            )
    n = len(ledger)
    wrong = accepted - correct
    metrics = {
        "n": n,
        "matchable": matchable,
        "correct": correct,
        "wrong": wrong,
        "holds": n - accepted,
        "absent_errors": absent_errors,
        "coverage": accepted / n,
        "precision": correct / accepted if accepted else None,
        "recall": correct / matchable if matchable else None,
        "risk": wrong / accepted if accepted else None,
    }
    return metrics, ledger


def run():
    data = groups()
    validate(data)
    fit, tune, test = data[:12], data[12:16], data[16:]
    artifact = train(fit)
    blob = artifact.dump()
    m = load(blob, digest(blob), artifact.training)
    validation = {}
    cutoffs = {}
    keys = {}
    for route in (*CONTROLS, "learned"):
        candidates = {}
        for c in (7000, 8500, 9500):
            row, _ = assess(tune, route, c, m)
            validation[f"{route}-{c}"] = row
            candidates[c] = (row["wrong"], -row["correct"], -c)
        cutoffs[route] = min(candidates, key=lambda k: candidates[k])
        keys[route] = min(candidates.values())
    winner = min(CONTROLS, key=lambda k: keys[k])
    metrics = {}
    ledger = {}
    for route in (
        *CONTROLS,
        "learned",
        "no_id",
        "no_desc",
        "rank_lexical",
        "rank_combined",
        "rank_learned",
    ):
        base = route.removeprefix("rank_")
        c = cutoffs.get(base, cutoffs["learned"])
        metrics[route], ledger[route] = assess(
            test, base, c, m, route.startswith("rank_")
        )
    r = metrics["learned"]
    repeat = assess(test, "learned", cutoffs["learned"], m)[1] == ledger["learned"]
    gates = {
        "correct": r["correct"] > max(metrics[k]["correct"] for k in CONTROLS),
        "rank": metrics["rank_learned"]["correct"]
        > max(metrics["rank_combined"]["correct"], metrics["rank_lexical"]["correct"]),
        "safety": r["wrong"] == 0,
        "coverage": r["coverage"] >= metrics[winner]["coverage"],
        "absent": r["absent_errors"] == 0,
        "replay": repeat,
    }
    return {
        "seed": SEED,
        "training": m.training,
        "validation_digest": fingerprint(tune),
        "test_digest": fingerprint(test),
        "model": digest(blob),
        "weights": m.weights,
        "validation": validation,
        "winner": winner,
        "cutoffs": cutoffs,
        "metrics": metrics,
        "ledger": ledger,
        "gates": gates,
        "qualified": all(gates.values()),
        "default": "cascade",
    }
