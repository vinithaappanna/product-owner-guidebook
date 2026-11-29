"""Build a self-contained HTML dashboard (inline SVG, no JavaScript, no dependencies).

Panels: RICE ranking, onboarding funnel, weekly retention, weekly active senders.
Run:  PYTHONPATH=src python -m pogs.dashboard   ->  docs/dashboard.html
"""
from __future__ import annotations

import html
import os

from pogs import metrics, prioritize

STEPS = ["signup", "connect_calendar", "send_first_reminder"]


def _bars(title: str, rows: list[tuple[str, float]], fmt: str = "{:.0f}", note: str = "") -> str:
    mx = max((v for _, v in rows), default=1) or 1
    h = 26 * len(rows) + 10
    out = [f'<section><h2>{html.escape(title)}</h2><svg viewBox="0 0 800 {h}" role="img" aria-label="{html.escape(title)}">']
    for i, (label, v) in enumerate(rows):
        y = 6 + i * 26
        w = 380 * v / mx
        out.append(f'<text x="0" y="{y + 14}" font-size="12">{html.escape(label[:54])}</text>')
        out.append(f'<rect x="330" y="{y}" width="{w:.1f}" height="18" fill="#2f6fed"/>')
        out.append(f'<text x="{335 + w:.1f}" y="{y + 14}" font-size="12">{fmt.format(v)}</text>')
    out.append("</svg>")
    if note:
        out.append(f'<p class="note">{html.escape(note)}</p>')
    out.append("</section>")
    return "".join(out)


def build(backlog_csv: str, events_csv: str) -> str:
    items = prioritize.load_items(backlog_csv)
    ranked = prioritize.rank(items)
    ev = metrics.load_events(events_csv)
    fun = metrics.funnel(ev, STEPS)
    ret = metrics.weekly_retention(ev, "signup", "send_reminder", 4)
    wk = metrics.weekly_counts(ev, "send_reminder")
    act = metrics.activation_rate(ev, "signup", "send_first_reminder", 7)
    panels = [
        _bars("Backlog ranked by RICE score", [(f"{i.id} {i.title}", s) for i, s in ranked], "{:.0f}",
              "Scores start a conversation. Low-confidence items that rank high need a cheap test first."),
        _bars("Onboarding funnel (users reaching each step)", [(s, n) for s, n, _ in fun], "{:.0f}",
              "Conversion from previous step: " + ", ".join(f"{s} {r:.0%}" for s, _, r in fun[1:])),
        _bars("Weekly retention (share of signups sending reminders in week k)", [(f"week {k}", v * 100) for k, v in ret.items()], "{:.1f}%"),
        _bars("Distinct users sending reminders per ISO week", wk, "{:.0f}"),
    ]
    css = "body{font-family:system-ui,sans-serif;max-width:720px;margin:2rem auto;padding:0 1rem;color:#1b1f24}h1{font-size:1.4rem}h2{font-size:1rem;margin-top:2rem}.note{color:#555;font-size:.85rem}.kpi{background:#f1f5ff;padding:.8rem 1rem;border-radius:6px}"
    return (f"<!doctype html><meta charset=utf-8><title>ClinicFlow product dashboard (synthetic)</title><style>{css}</style>"
            f"<h1>ClinicFlow product dashboard</h1><p class=note>Synthetic data for the Product Owner Guidebook. Fictional product, no real people or health data.</p>"
            f'<p class="kpi">7-day activation (signup to first reminder sent): <b>{act:.1%}</b></p>' + "".join(panels))


def main() -> None:
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    out = os.path.join(root, "docs", "dashboard.html")
    page = build(os.path.join(root, "data", "clinicflow_backlog.csv"), os.path.join(root, "data", "clinicflow_events.csv"))
    with open(out, "w") as fh:
        fh.write(page)
    print("wrote", out)


if __name__ == "__main__":
    main()
