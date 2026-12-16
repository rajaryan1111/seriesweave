"""Strict offline JSON-stat subset for one approved vintage at a time."""

import json
import re
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import NoReturn

from .admission import DATASET, DIMENSIONS, LIMIT
from .intake import Fault, digest, require


@dataclass(frozen=True)
class Spec:
    source: str
    geography: str
    vintage: str
    adjustment: str
    unit: str
    quarters: tuple[str, ...]
    sha: str


@dataclass(frozen=True)
class Point:
    quarter: str
    amount: Decimal | None
    status: str | None
    pointer: str | None


@dataclass(frozen=True)
class Vintage:
    spec: Spec
    title: str
    updated: str
    dimensions: tuple[tuple[str, str], ...]
    rows: tuple[Point, ...]


def unique(pairs):
    data = dict(pairs)
    require(len(pairs) == len(data), "duplicate")
    return data


def number(s: str):
    require(len(s) <= 48, "number_size")
    if re.fullmatch(r"-?[0-9]+", s):
        return int(s)
    x = Decimal(s)
    require(
        x.is_finite()
        and abs(x.adjusted()) <= 24
        and x.as_tuple().exponent in range(-12, 13),
        "number_range",
    )
    return x


def invalid(_: str) -> NoReturn:
    raise Fault("nonfinite")


def document(raw: bytes) -> dict:
    require(type(raw) is bytes and 0 < len(raw) <= LIMIT, "bytes")
    depth = items = 0
    string = escape = False
    for b in raw:
        if escape:
            escape = False
        elif b == 92 and string:
            escape = True
        elif b == 34:
            string = not string
        elif not string:
            if b in (91, 123):
                depth += 1
                items += 1
            elif b in (93, 125):
                depth -= 1
            elif b == 44:
                items += 1
            require(0 <= depth <= 24 and items <= 20000, "shape")
    try:
        data = json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=unique,
            parse_constant=invalid,
            parse_float=number,
            parse_int=number,
        )
    except Fault:
        raise
    except (ValueError, RecursionError, ArithmeticError) as exc:
        raise Fault("json") from exc
    require(type(data) is dict, "root")
    return data


def text_field(value: object) -> str:
    if (
        not isinstance(value, str)
        or not 0 < len(value) <= 512
        or not value.isprintable()
    ):
        raise Fault("text")
    return value


def cells(obj: object, n: int):
    if isinstance(obj, list):
        require(len(obj) == n, "dense_length")
        return dict(enumerate(obj))
    if not isinstance(obj, dict):
        raise Fault("sparse")
    require(
        all(
            k.isascii()
            and k.isdigit()
            and len(k) <= 4
            and str(int(k)) == k
            and int(k) < n
            for k in obj
        ),
        "position",
    )
    return {int(k): v for k, v in obj.items()}


def parse(raw: bytes, spec: Spec) -> Vintage:
    require(
        type(raw) is bytes and len(raw) <= LIMIT and digest(raw) == spec.sha, "receipt"
    )
    d = document(raw)
    ids = (*DIMENSIONS[:-1], "time")
    required = {
        "version",
        "class",
        "label",
        "source",
        "updated",
        "id",
        "size",
        "dimension",
        "value",
    }
    require(
        required
        <= set(d)
        <= required | {"status", "extension", "role", "href", "link", "note"},
        "fields",
    )
    require(
        d["source"] == spec.source
        and d["version"] == "2.0"
        and d["class"] == "dataset",
        "origin",
    )
    ext = d.get("extension", {})
    require(
        type(ext) is dict
        and ext.get("id", DATASET) == DATASET
        and ext.get("agencyId", spec.source) == spec.source,
        "metadata",
    )
    updated = text_field(d["updated"])
    try:
        vintage = date.fromisoformat(spec.vintage)
        require(datetime.fromisoformat(updated).date() >= vintage, "updated")
    except ValueError as exc:
        raise Fault("date") from exc
    periods = spec.quarters
    n = len(periods)
    require(
        0 < n <= 22
        and sorted(set(periods)) == list(periods)
        and all(re.fullmatch(r"[0-9]{4}-Q[1-4]", p) for p in periods),
        "time",
    )
    dims = d["dimension"]
    require(
        d["id"] == list(ids)
        and d["size"] == [1, 1, 1, 1, 1, n]
        and all(type(q) is int for q in d["size"])
        and type(dims) is dict
        and set(dims) == set(ids),
        "dimensions",
    )
    axes = (
        ("Q",),
        (spec.vintage,),
        (spec.adjustment,),
        (spec.unit,),
        (spec.geography,),
        periods,
    )
    labels = []
    for axis, codes in zip(ids, axes, strict=True):
        dim = dims[axis]
        if not isinstance(dim, dict) or not isinstance(dim.get("category"), dict):
            raise Fault("category")
        cat = dim["category"]
        index = cat.get("index")
        require(
            type(index) is dict
            and index == {v: i for i, v in enumerate(codes)}
            and all(type(v) is int for v in index.values()),
            "codes",
        )
        label = cat.get("label")
        if not isinstance(label, dict) or set(label) != set(codes):
            raise Fault("labels")
        for code in codes:
            text_field(label[code])
        labels.append(
            (axis, label[codes[0]] if axis != "time" else text_field(dim.get("label")))
        )
    values = cells(d["value"], n)
    flags = cells(d.get("status", {}), n)
    rows = []
    for i, quarter in enumerate(periods):
        amount = values.get(i)
        require(
            amount is None
            or (type(amount) in (int, Decimal) and 0 <= amount <= 10**15),
            "amount",
        )
        flag = flags.get(i)
        require(
            flag is None
            or flag
            in (
                "p",
                "e",
                "b",
                "m",
                "r",
                "u",
                "s",
                "d",
                "f",
                "i",
                "n",
                "z",
                "a",
                "ep",
                "pe",
            ),
            "status",
        )
        require(flag != "m" or amount is None, "missing")
        rows.append(
            Point(
                quarter,
                Decimal(amount) if amount is not None else None,
                flag,
                f"/value/{i}" if i in values else None,
            )
        )
    require(any(r.amount is not None for r in rows), "empty_release")
    return Vintage(spec, text_field(d["label"]), updated, tuple(labels), tuple(rows))
