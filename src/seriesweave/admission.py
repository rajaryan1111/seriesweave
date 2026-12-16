"""Offline check of reviewed public structural metadata. No network authority."""

from dataclasses import dataclass
from datetime import date
from xml.etree import ElementTree as ET

from .intake import digest, require

DATASET = "EI_NA_Q_VTG"
LIMIT = 1 << 20
DIMENSIONS = ("freq", "revdate", "s_adj", "unit", "geo", "TIME_PERIOD")
PINS = (
    "2e8e1b91ed2b9340b129071b9219e77fb0e2ab900c9cc5181a9c29394f9f442b",
    "746d656b606b30d91a499a5bac332508909c89dc31e8416d9f821fffcffecc16",
    "cfaa038dac35050f01cc0683aae514da53278e9a773969ec4dbeadfc885c615a",
)


@dataclass(frozen=True)
class Catalogue:
    geographies: tuple[str, ...]
    releases: tuple[date, ...]
    units: tuple[str, ...]
    adjustments: tuple[str, ...]

    def members(self):
        # Only the two reviewed aggregate codes exist on this pinned flow.
        return tuple(g for g in self.geographies if g not in ("EU", "EA"))

    def check(self, geo: str, adjustment: str, unit: str, releases: tuple[date, ...]):
        require(
            geo in self.geographies
            and adjustment in self.adjustments
            and unit in self.units,
            "dimensions",
        )
        require(
            len(releases) == 2
            and releases == self.releases[-2:]
            and releases[0] < releases[1],
            "vintages",
        )


CATALOGUE = Catalogue(
    ("EU", "EA"),
    (date(2026, 10, 20), date(2026, 10, 30)),
    ("CLV05_MEUR",),
    ("NSA", "SCA"),
)


def verify_metadata(flow: bytes, structure: bytes, constraints: bytes):
    """Restrict XML decoding to pre-reviewed bytes and the exact DSD link."""
    snapshots = (flow, structure, constraints)
    require(
        all(
            0 < len(s) <= LIMIT and digest(s) == pin
            for s, pin in zip(snapshots, PINS, strict=True)
        ),
        "metadata_pin",
    )
    f, d, c = (ET.fromstring(s) for s in snapshots)
    ref = f.find(".//{*}Dataflow/{*}Structure/{*}Ref")
    dsd = d.find(".//{*}DataStructure")
    cc = c.find(".//{*}ContentConstraint")
    for node in (ref, dsd, cc):
        require(
            node is not None
            and node.get("agencyID") == "ESTAT"
            and node.get("id") == DATASET,
            "flow",
        )
    require(
        ref is not None
        and dsd is not None
        and ref.get("version") == dsd.get("version") == "38.0",
        "dsd",
    )
    require(cc is not None and cc.get("type") == "Actual", "availability")
    ids = tuple(
        e.attrib["id"]
        for e in d.iter()
        if e.tag.endswith("Dimension") and "position" in e.attrib
    )
    require(ids == DIMENSIONS, "dsd")
    regions = c.findall(".//{*}CubeRegion")
    require(len(regions) == 1 and regions[0].get("include") == "true", "region")
    axes = {
        e.attrib["id"]: tuple(v.text or "" for v in e.findall("{*}Value"))
        for e in regions[0].findall("{*}KeyValue")
    }
    require(tuple(axes) == ids and axes["freq"] == ("Q",), "frequency")
    dates = tuple(sorted(date.fromisoformat(v) for v in axes["revdate"]))
    require(len(set(dates)) == len(dates) == 179, "release_list")
    actual = Catalogue(axes["geo"], dates[-2:], axes["unit"], axes["s_adj"])
    require(actual == CATALOGUE, "coverage")
    return actual
