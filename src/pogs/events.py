"""Tracking-plan lint: check event and property names against one chosen convention.

Two conventions are built in. "title" is the Title Case event names plus snake_case property names
that Segment's tracking plan guide recommends [S26]. "snake" is the all snake_case style the
ClinicFlow sample log already uses. The point is not which is better; it is picking one and
enforcing it. A plan is a list of dicts: {"event": str, "properties": [str, ...]}.
"""
import csv
import re
from collections import Counter

SNAKE = re.compile(r"^[a-z][a-z0-9]*(_[a-z0-9]+)*$")
TITLE = re.compile(r"^[A-Z][a-z0-9]*( [A-Z][a-z0-9]*)+$")  # at least two words: Object Action


def check_name(name: str, convention: str) -> list[str]:
    pat = TITLE if convention == "title" else SNAKE
    if not pat.match(name):
        want = "Title Case with an object and an action" if convention == "title" else "snake_case"
        return [f"event '{name}' is not {want}"]
    return []


def lint_plan(plan: list[dict], convention: str = "title") -> list[str]:
    """Problems: wrong casing, duplicate events, names that differ only by case/separator, bad properties."""
    if convention not in ("title", "snake"):
        raise ValueError("convention must be 'title' or 'snake'")
    problems: list[str] = []
    seen: dict[str, str] = {}
    for p in plan:
        ev = p["event"]
        problems += check_name(ev, convention)
        key = re.sub(r"[^a-z0-9]", "", ev.lower())
        if key in seen:
            same = "duplicate" if seen[key] == ev else f"near-duplicate of '{seen[key]}'"
            problems.append(f"event '{ev}' is a {same}")
        else:
            seen[key] = ev
        for prop in p.get("properties", []):
            if not SNAKE.match(prop):
                problems.append(f"property '{prop}' on '{ev}' is not snake_case")
    return problems


def audit_log(path: str, plan: list[dict]) -> dict:
    """Compare a real event log with the plan. Unplanned events are tracked but undocumented;
    unseen events are planned but never fired (broken or not shipped)."""
    with open(path, encoding="utf-8") as f:
        counts = Counter(r["event"] for r in csv.DictReader(f))
    planned = {p["event"] for p in plan}
    return {"unplanned": sorted(set(counts) - planned), "unseen": sorted(planned - set(counts)),
            "counts": dict(counts)}


CLINICFLOW_PLAN = [
    {"event": "signup", "properties": ["user_id", "date"]},
    {"event": "connect_calendar", "properties": ["user_id", "date"]},
    {"event": "send_first_reminder", "properties": ["user_id", "date"]},
    {"event": "send_reminder", "properties": ["user_id", "date"]},
    {"event": "cancel_appointment", "properties": ["user_id", "date"]},
]
