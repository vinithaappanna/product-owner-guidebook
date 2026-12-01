"""SQL for product questions, run on the sample event log with the standard library's sqlite3.

All sample data is synthetic. Each question has a query you can read and edit.
"""
from __future__ import annotations

import sqlite3

from pogs.metrics import load_events

QUESTIONS = {
    "events_vs_users": (
        "How many events and how many different users per event? (count(*) vs count(distinct))",
        "SELECT event, count(*) AS events, count(DISTINCT user_id) AS users FROM events GROUP BY event ORDER BY users DESC, event",
    ),
    "weekly_signups": (
        "How many users signed up each week?",
        "SELECT strftime('%Y-W%W', date) AS week, count(DISTINCT user_id) AS users FROM events WHERE event = 'signup' GROUP BY week ORDER BY week",
    ),
    "never_reminded": (
        "How many signups never sent a first reminder?",
        "SELECT count(DISTINCT s.user_id) AS users FROM events s WHERE s.event = 'signup' AND NOT EXISTS "
        "(SELECT 1 FROM events r WHERE r.user_id = s.user_id AND r.event = 'send_first_reminder')",
    ),
}


def connect(events_csv: str) -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE events (user_id TEXT, event TEXT, date TEXT)")
    con.executemany("INSERT INTO events VALUES (?, ?, ?)", [(u, e, d.isoformat()) for u, e, d in load_events(events_csv)])
    return con


def run(con: sqlite3.Connection, name: str) -> tuple[list[str], list[tuple]]:
    if name not in QUESTIONS:
        raise KeyError(f"unknown question {name!r}; choose from {sorted(QUESTIONS)}")
    cur = con.execute(QUESTIONS[name][1])
    return [c[0] for c in cur.description], cur.fetchall()
