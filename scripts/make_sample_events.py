"""Generate the synthetic ClinicFlow event log used by lessons and the dashboard.

Deterministic (fixed seed). No real people or health data: user ids are u0001...
"""
import csv
import random
from datetime import date, timedelta

random.seed(2026)
rows = []
start = date(2026, 9, 7)  # a Monday
for n in range(1, 401):
    u = f"u{n:04d}"
    signup = start + timedelta(days=random.randint(0, 27))
    rows.append((u, "signup", signup))
    if random.random() < 0.78:
        d1 = signup + timedelta(days=random.randint(0, 3))
        rows.append((u, "connect_calendar", d1))
        if random.random() < 0.70:
            d2 = d1 + timedelta(days=random.randint(0, 4))
            rows.append((u, "send_first_reminder", d2))
            for wk in range(1, 5):
                if random.random() < max(0.15, 0.62 - 0.12 * wk):
                    rows.append((u, "send_reminder", d2 + timedelta(days=7 * wk + random.randint(0, 5))))
rows.sort(key=lambda r: (r[2], r[0], r[1]))
with open("data/clinicflow_events.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["user_id", "event", "date"])
    for u, e, d in rows:
        w.writerow([u, e, d.isoformat()])
print(len(rows), "events")
