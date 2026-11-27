"""Quote credits for synthetic equipment returns."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Quote:
    credit_cents: int
    fee_cents: int
    capped: bool


def quote(units: int, region: str, tier: str, approved: bool = False) -> Quote:
    if units <= 0:
        raise ValueError("units must be positive")
    if region not in {"local", "remote"}:
        raise ValueError("unknown region")

    if tier == "partner":
        percent = 20
    elif tier == "grant":
        percent = 30
    elif tier == "standard":
        percent = 10
    else:
        raise ValueError("unknown tier")

    raw = units * 500 * percent // 100
    credit = min(raw, 500)
    capped = raw >= 500

    fee = 0
    if region == "remote":
        fee = 120
        if units >= 4:
            fee = 0
    if tier == "grant" and not approved:
        fee = 0

    return Quote(credit, fee, capped)
