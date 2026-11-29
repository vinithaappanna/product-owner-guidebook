"""Backlog prioritization helpers: RICE scoring and MoSCoW grouping.

RICE = (Reach x Impact x Confidence) / Effort, as described by Intercom
(see SOURCES.md, S10). The scales below are Intercom's published scales.
Scores rank ideas for a conversation. They do not make the decision.
"""
from __future__ import annotations

import csv
from dataclasses import dataclass

IMPACT_SCALE = {"massive": 3.0, "high": 2.0, "medium": 1.0, "low": 0.5, "minimal": 0.25}
CONFIDENCE_SCALE = {"high": 1.0, "medium": 0.8, "low": 0.5}
MOSCOW = ("must", "should", "could", "wont")


@dataclass(frozen=True)
class Item:
    id: str
    title: str
    reach: float  # people or events per period, from real data where possible
    impact: str   # key of IMPACT_SCALE
    confidence: str  # key of CONFIDENCE_SCALE
    effort: float  # person-months, at least 0.5
    moscow: str = "should"

    def __post_init__(self):
        if self.impact not in IMPACT_SCALE:
            raise ValueError(f"{self.id}: impact must be one of {sorted(IMPACT_SCALE)}")
        if self.confidence not in CONFIDENCE_SCALE:
            raise ValueError(f"{self.id}: confidence must be one of {sorted(CONFIDENCE_SCALE)}")
        if self.effort < 0.5:
            raise ValueError(f"{self.id}: effort is in person-months, minimum 0.5")
        if self.reach < 0:
            raise ValueError(f"{self.id}: reach cannot be negative")
        if self.moscow not in MOSCOW:
            raise ValueError(f"{self.id}: moscow must be one of {MOSCOW}")


def rice_score(item: Item) -> float:
    return item.reach * IMPACT_SCALE[item.impact] * CONFIDENCE_SCALE[item.confidence] / item.effort


def rank(items: list[Item]) -> list[tuple[Item, float]]:
    """Highest RICE first. Ties break by id so output is deterministic."""
    scored = [(i, rice_score(i)) for i in items]
    return sorted(scored, key=lambda t: (-t[1], t[0].id))


def load_items(path: str) -> list[Item]:
    with open(path, newline="") as fh:
        return [
            Item(
                id=r["id"], title=r["title"], reach=float(r["reach"]), impact=r["impact"],
                confidence=r["confidence"], effort=float(r["effort"]), moscow=r["moscow"],
            )
            for r in csv.DictReader(fh)
        ]


def moscow_groups(items: list[Item]) -> dict[str, list[str]]:
    groups: dict[str, list[str]] = {k: [] for k in MOSCOW}
    for i in items:
        groups[i.moscow].append(i.id)
    return groups


def moscow_warnings(items: list[Item], must_share_limit: float = 0.6) -> list[str]:
    """A backlog where almost everything is a Must has not been prioritized.

    The 60% limit is a teaching heuristic of this guide, not a published rule.
    """
    if not items:
        return []
    share = sum(1 for i in items if i.moscow == "must") / len(items)
    if share > must_share_limit:
        return [f"{share:.0%} of items are Must. Force a trade-off: what would you cut?"]
    return []


def confidence_flags(items: list[Item]) -> list[str]:
    """Items that rank high on a guess. Low confidence + top-3 rank means: go learn first."""
    top = {i.id for i, _ in rank(items)[:3]}
    return [f"{i.id}: top-3 but low confidence, run a cheap test first" for i in items
            if i.id in top and i.confidence == "low"]
