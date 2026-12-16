"""New synthetic engineering families, never a scientific holdout."""

from itertools import islice, permutations
from random import Random

from .intake import require
from .learning import Group, fingerprint
from .match import Field

SEED = 8621
BLOCKS = ("fit", "calibrate", "select", "final")


def generate():
    rng = Random(SEED)
    result = []
    for i, order in enumerate(islice(permutations(range(5)), 48)):
        period = f"{2030 + i // 12}-{1 + i % 12:02}"
        entities = tuple(f"unit{i}_{j}" for j in range(6))
        names = ("solar", "wind", "tidal", "hydro", "steam", "biogas")
        aliases = ("photovoltaic", "turbine", "marine", "dam", "thermal", "methane")
        absent = rng.randrange(6)
        left = []
        right = []
        truth: dict[str, str | None] = {}
        codes = rng.sample(range(100, 999), 6)
        for j, name in enumerate(names):
            identity = entities[j] if rng.random() < 0.25 else ""
            target = f"{name} output monthly net"
            desc = f"Electricity from {name} generation"
            parts = [
                rng.choice([name, aliases[j]]),
                "net",
                "electricity",
                "output",
                "monthly",
            ]
            header = " ".join(parts[k] for k in order)
            hint = rng.choice(
                [
                    desc,
                    "",
                    f"{name} output",
                    f"Generation using {aliases[j]}",
                    "Electricity generation",
                ]
            )
            if i % 4 == 1 and j in (2, 3):
                header, hint, identity = "renewable output", "", ""
            if j == absent and i % 3 == 0:
                hint = f"Electricity from {names[(j + 1) % 6]} generation"

            def make(
                key: str,
                label: str,
                definition: str,
                identity: str = identity,
                period: str = period,
            ):
                return Field(
                    key,
                    label,
                    unit="MWh",
                    period=period,
                    definition="generation",
                    identifier=identity,
                    description=definition,
                )

            a = make(f"s{i}_{j}", header, hint)
            b = make(f"t{i}_{codes[j]}", target, desc)
            left.append(a)
            if j != absent:
                right.append(b)
            truth[a.key] = None if j == absent else b.key
        rng.shuffle(left)
        rng.shuffle(right)
        result.append(
            Group(
                f"Station{i}",
                "".join(map(str, order)),
                period,
                entities,
                tuple(left),
                tuple(right),
                truth,
            )
        )
    for key in ("publisher", "period", "layout"):
        require(len({getattr(g, key) for g in result}) == 48, "leakage")
    require(len({x for g in result for x in g.entities}) == 288, "entity_overlap")
    require(
        all(
            {x for x in g.truth.values() if x} == {b.key for b in g.right}
            for g in result
        ),
        "label",
    )
    return dict(
        zip(
            BLOCKS,
            [result[:20], result[20:28], result[28:36], result[36:]],
            strict=True,
        )
    )


PINS = {
    "fit": "608c9507a91c7898e08d5d3631942f602dceb2f3c365b8b10dd07ce079ea2bd5",
    "calibrate": "208f060d71afde6fe1ed4d3caa1a45c8dfaca56ff36f2af4363e4389e7dd8870",
    "select": "e9c4f6c5420a1c305d818b71a844658bf145de94bda87686ce7dbcd43830f3ca",
    "final": "00188cba22610dc4d7f1ad22bb76132585086fa66ee71ae0bc0643b61a01dd32",
}


def frozen():
    blocks = generate()
    require({k: fingerprint(v) for k, v in blocks.items()} == PINS, "split_drift")
    return blocks
