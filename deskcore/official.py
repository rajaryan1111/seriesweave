"""Read-only arithmetic. One volatile reviewer slot per local desk, separate from model memory."""

import re
import secrets

from .common import Stop, sha
from .revisions import investigation

# Full-match the request. No fuzzy fall-through between releases or statistical units.
PERIOD = r"([0-9]{4} Q[1-4])"
ATTRIBUTION = {
    "ONS": "Office for National Statistics, Quarterly national accounts. Contains public sector information licensed under the Open Government Licence v3.0. https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/",
    "ABS": "Adapted from Australian Bureau of Statistics, Australian National Accounts. CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ . Local identifiers and derived differences.",
}


def answer(key: str, question: str):
    if (
        not question.isascii()
        or not question.isprintable()
        or not 4 <= len(question) <= 150
    ):
        raise Stop("Enter a single official revision question")
    series = next((s for s in investigation() if s["id"] == key), None)
    if series is None:
        raise Stop("Select an official series")
    q = " ".join(question.split())
    name = re.escape(key)
    request = re.fullmatch(
        rf"(?:how (?:much )?did {name} change in|(?:show|explain|what was) (?:the )?revision (?:to|for) {name} (?:in|for)) {PERIOD}[?.]?",
        q,
        re.IGNORECASE | re.ASCII,
    )
    largest = re.fullmatch(
        rf"which quarter had the largest (?:absolute )?revision (?:to|for) {name}[?.]?",
        q,
        re.IGNORECASE | re.ASCII,
    )
    rows = series["rows"]
    snapshot = re.fullmatch(
        rf"what did {name} report on ([0-9]{{4}}-[0-9]{{2}}-[0-9]{{2}})[?.]?",
        q,
        re.IGNORECASE | re.ASCII,
    )
    if snapshot:
        if snapshot[1] not in series["released"]:
            raise Stop("No archive for that date")
        index = series["released"].index(snapshot[1])
        field = ("first", "revised")[index]
        source = series["sources"][index]
        selected = [
            {
                "period": r["period"],
                "value": r[field],
                "evidence": sha([key, snapshot[1], source, r["period"], r[field]]),
            }
            for r in rows
        ]
        mode = "Single publication on " + snapshot[1]
    elif request:
        selected = [r for r in rows if r["period"] == request[1].upper()]
        if not selected:
            raise Stop("Period not present in both releases")
        mode = "Period comparison"
    elif largest:
        magnitude = max(r["absolute"] for r in rows)
        selected = [r for r in rows if r["absolute"] == magnitude]
        mode = "Largest absolute revision across the paired quarters, including ties"
    else:
        raise Stop(
            "Use a displayed question for the selected ID. Other scopes, forecasts and causes are unavailable."
        )
    body = {
        k: series[k]
        for k in (
            "publisher",
            "id",
            "name",
            "basis",
            "unit",
            "released",
            "sources",
            "vintages",
        )
    }
    body.update(
        scope=mode,
        periods=[r["period"] for r in rows],
        rows=selected,
        attribution=ATTRIBUTION[series["publisher"]],
        interpretation="Later estimate minus earlier estimate. Percent is relative to the earlier value, undefined at zero. Two archived estimates only. No inference about causes, finality or future changes.",
        calculation="Exact local arithmetic, no model",
        question=q,
    )
    if snapshot:
        for key_name in ("released", "sources", "vintages"):
            body[key_name] = [series[key_name][series["released"].index(snapshot[1])]]
        body["interpretation"] = (
            "Common quarters in this archive only. No subsequent values or revision estimate. Publication date does not prove historical receipt."
        )
    return {"evidence": body, "digest": sha(body)}


class OfficialReview:
    """Caller serializes operations. Recreate the entire preview on each transition."""

    def __init__(self):
        self.slot = None

    def apply(self, r: dict[str, str]):
        op = r["op"]
        if op == "official-preview" and set(r) == {"op", "series", "question"}:
            self.slot = None
            report = answer(r["series"], r["question"])
            token = secrets.token_hex(16)
            self.slot = (token, r["series"], r["question"], report["digest"], "pending")
            return {**report, "ticket": token, "state": "pending"}
        if not self.slot or set(r) != {"op", "ticket", "digest"}:
            raise Stop("Preview this comparison first")
        token, key, q, digest, state = self.slot
        report = answer(key, q)
        if token != r["ticket"] or digest != r["digest"] or digest != report["digest"]:
            raise Stop("Stale official comparison")
        if op == "official-export" and state == "approved":
            return {**report, "review": "Approved in demo for arithmetic review only"}
        decision = {"official-approve": "approved", "official-decline": "declined"}.get(
            op
        )
        if not decision or state not in ("pending", decision):
            raise Stop("Review required or already decided")
        self.slot = (token, key, q, digest, decision)
        return {"state": decision}
