"""Product metrics from a plain event log: funnel, activation and weekly retention.

Event log columns: user_id, event, date (ISO). All sample data is synthetic.
"""
from __future__ import annotations

import csv
from collections import defaultdict
from datetime import date, timedelta


def load_events(path: str) -> list[tuple[str, str, date]]:
    with open(path, newline="") as fh:
        return [(r["user_id"], r["event"], date.fromisoformat(r["date"])) for r in csv.DictReader(fh)]


def funnel(events, steps: list[str]) -> list[tuple[str, int, float]]:
    """Users who reached each step in order (first occurrence), with conversion from the step before."""
    first: dict[str, dict[str, date]] = defaultdict(dict)
    for u, e, d in events:
        if e not in first[u] or d < first[u][e]:
            first[u][e] = d
    out, prev_users = [], None
    for idx, step in enumerate(steps):
        users = set()
        for u, seen in first.items():
            if step not in seen:
                continue
            if idx and (u not in prev_users or seen[step] < first[u][steps[idx - 1]]):
                continue
            users.add(u)
        rate = 1.0 if idx == 0 else (len(users) / len(prev_users) if prev_users else 0.0)
        out.append((step, len(users), round(rate, 4)))
        prev_users = users
    return out


def activation_rate(events, signup_event: str, activation_event: str, within_days: int) -> float:
    """Share of signups that did the activation event within N days of signing up."""
    signup: dict[str, date] = {}
    for u, e, d in events:
        if e == signup_event and (u not in signup or d < signup[u]):
            signup[u] = d
    if not signup:
        return 0.0
    ok = {u for u, e, d in events if e == activation_event and u in signup and timedelta(0) <= d - signup[u] <= timedelta(days=within_days)}
    return round(len(ok) / len(signup), 4)


def weekly_retention(events, signup_event: str, active_event: str, weeks: int = 4) -> dict[int, float]:
    """Of users who signed up, the share active (did active_event) in week k after signup, k=1..weeks."""
    signup: dict[str, date] = {}
    for u, e, d in events:
        if e == signup_event and (u not in signup or d < signup[u]):
            signup[u] = d
    active: dict[str, set[int]] = defaultdict(set)
    for u, e, d in events:
        if e == active_event and u in signup:
            k = (d - signup[u]).days // 7
            if k >= 1:
                active[u].add(k)
    n = len(signup)
    return {k: round(sum(1 for u in signup if k in active[u]) / n, 4) if n else 0.0 for k in range(1, weeks + 1)}


def weekly_counts(events, event: str) -> list[tuple[str, int]]:
    """Distinct users per ISO week doing `event`, sorted by week."""
    wk: dict[str, set[str]] = defaultdict(set)
    for u, e, d in events:
        if e == event:
            y, w, _ = d.isocalendar()
            wk[f"{y}-W{w:02d}"].add(u)
    return sorted((k, len(v)) for k, v in wk.items())
