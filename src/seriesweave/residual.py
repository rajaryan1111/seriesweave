"""Prospective fictional panels and label-free scoring inputs. Offline only."""

from collections import Counter
from dataclasses import asdict
from itertools import permutations
from random import Random

from .intake import digest, require
from .learning import Group, encode
from .match import Field, lexical, reconcile, veto

SEED = 42731
CONCEPTS = (
    ("orchard", "fruit", "pomona", "sacks fresh"),
    ("bakery", "bread", "loaves", "sacks baked"),
    ("garden", "greens", "leaves", "crates fresh"),
    ("kiln", "pottery", "ceramic", "crates fired"),
    ("mill", "flour", "grain", "sacks ground"),
    ("foundry", "metal", "alloy", "crates cast"),
    ("loom", "fabric", "linen", "rolls woven"),
    ("press", "paper", "sheets", "rolls printed"),
)
PINS = {
    "lexicon": [
        "857173f947d6fc2ea20228b05ce841e6730ae3501823d2ed741c907d3e2deb64",
        "63962859f239486658bc992308e89dd531b33e585aa8cbcc9ec2c0c3328a9b2f",
    ],
    "fit": [
        "a308f5651b7b62b4c20d44332678f4a2696a6eee3585b9f21a38295a54f9d8cc",
        "f9176fc84f1ce9a82fa5d1351c2683ac9545db05cf78657bafe27cb213b670ff",
    ],
    "calibration": [
        "a7d1546fbd7e051fa6173a8452bf6d6393acc47ef1cc16cdda0eec6c9690eafa",
        "dfa9598efb95196af37b25d5ecd1ab46b7caad428571dc72c9cfede59a2d56a1",
    ],
    "validation": [
        "4949a6a9df2b3e48292ee9b4308536c9cde17a86ae198d7924f2be00fe194c01",
        "be15ef0a0e710e317ef939a6fc23f974c41538bd6fc33f66690f4a136352f8fd",
    ],
    "final": [
        "b9019de2b8d96eea68fb77317fb78df62d727460fb6d43266a793cbe52aa03ca",
        "f5afe20487b42cb25c486df0821da151c0963f838a5a65ed2bb9e9b2e3668e63",
    ],
}


def panels() -> list[Group]:
    rng = Random(SEED)
    layouts = rng.sample(list(permutations(range(5))), 64)
    groups = []
    for n, order in enumerate(layouts):
        period = f"{2040 + n // 12}-{n % 12 + 1:02}"
        names = rng.sample(CONCEPTS, 6)
        entities = tuple(f"yard{n}_{j}" for j in rng.sample(range(100), 6))
        left = []
        right = []
        truth = {}
        for i, (term, alias, rare, desc) in enumerate(names):
            identifier = entities[i] if i == 0 else ""
            key = f"x{rng.randrange(1000)}_{entities[i]}"
            dst = f"dest{n}_{(i + order[0]) % 6}"
            truth[key] = dst if i < 5 else None
            if i < 5:
                right.append(
                    Field(
                        dst,
                        term + " freight",
                        period=period,
                        description=desc,
                        identifier=identifier,
                    )
                )
            word = rare if n >= 56 or rng.random() < 0.15 else alias
            cue = rng.random()
            context = (
                desc if cue < 0.5 else ("" if cue < 0.8 else names[(i + 1) % 6][-1])
            )
            if i == 1 and n % 2 == 0:
                label = term + " freight"
            else:
                tokens = (word, "loads", "from", "depot", "received")
                label = " ".join(tokens[j] for j in order)
            if i in {3, 4} and n % 4 == 0:
                label, context = "unspecified freight", ""
            if i == 5 and n % 3 == 0:
                context = names[2][-1]
            left.append(
                Field(
                    key,
                    label,
                    period=period,
                    description=context,
                    identifier=identifier,
                )
            )
        right.append(Field(f"mass{n}", left[2].label, unit="kg", period=period))
        rng.shuffle(right)
        rng.shuffle(left)
        groups.append(
            Group(
                f"Quay{n}",
                str(order),
                period,
                entities,
                tuple(left),
                tuple(right),
                truth,
            )
        )
    return groups


def manifest(blocks):
    result = {}
    for k, groups in blocks.items():
        public = []
        answers = []
        for g in groups:
            row = asdict(g)
            answers.append(row.pop("truth"))
            public.append(row)
        result[k] = [digest(encode(public)), digest(encode(answers))]
    return result


def split(data: list[Group]):
    blocks = {
        "lexicon": data[:16],
        "fit": data[16:32],
        "calibration": data[32:40],
        "validation": data[40:48],
        "final": data[48:],
    }
    require(len(data) == 64 and manifest(blocks) == PINS, "freeze")
    for attr in ("publisher", "layout", "period"):
        require(len({getattr(g, attr) for g in data}) == 64, "group_overlap")
    require(len({e for g in data for e in g.entities}) == 384, "entity_overlap")
    return blocks


def dictionary(groups):
    counts = Counter()
    for g in groups:
        for a in g.left:
            for b in g.right:
                if g.truth[a.key] == b.key:
                    for word in set(a.label.split()):
                        counts[word, b.label] += 1
    return {
        word: {
            b: c / sum(n for (w, _), n in counts.items() if w == word)
            for (w, b), c in counts.items()
            if w == word
        }
        for word in sorted({w for w, _ in counts})
    }


def design(g: Group, aliases: dict, lock=True):
    base = (
        {d.source: d.target for d in reconcile(g.left, g.right) if d.target is not None}
        if lock
        else {}
    )
    fixed = {
        i: j
        for i, a in enumerate(g.left)
        for j, b in enumerate(g.right)
        if base.get(a.key) == b.key
    }
    edges = {}
    for i, a in enumerate(g.left):
        if i in fixed:
            continue
        raw = {}
        for j, b in enumerate(g.right):
            if j in fixed.values() or veto(a, b):
                continue
            header = lexical(a.label, b.label) / 10000
            desc = (
                lexical(a.description, b.description) / 10000 if a.description else 0.0
            )
            lookup = max(
                (aliases.get(w, {}).get(b.label, 0.0) for w in a.label.split()),
                default=0.0,
            )
            raw[j] = (header, desc, lookup)
        for j, (h, d, s) in raw.items():
            rival = max((v[2] for k, v in raw.items() if k != j), default=0.0)
            edges[i, j] = (
                h,
                d,
                s,
                s * d,
                max(0.0, s - rival),
                float(bool(a.description)),
                float(bool(a.identifier) and a.identifier == g.right[j].identifier),
            )
    return fixed, edges
