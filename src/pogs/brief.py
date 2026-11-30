"""Check a one-page product brief (Markdown) for the sections and habits Day 16 teaches.

The section list follows templates/product_brief.md. Atlassian's PRD guide (S24) says a good
requirements page gives just enough context, states assumptions, and says what the team is
not doing. The specific checks below (a number in the Product Goal, an evidenced Problem,
one-page length) are this guide's teaching heuristics, not published rules.
"""
from __future__ import annotations

import re

SECTIONS = ["Problem", "Product Goal", "Users and jobs", "Success metrics", "Scope",
            "Risks", "Open questions"]
MAX_WORDS = 450  # heuristic: a brief that needs more than about a page is probably a spec


def sections(text: str) -> dict[str, str]:
    """Map each '## Heading' to its body. A heading's key is its text up to ' (' so
    'Risks (value, usability, ...)' is stored as 'Risks'."""
    out: dict[str, str] = {}
    name = None
    for line in text.splitlines():
        m = re.match(r"##\s+(.*)", line)
        if m:
            name = m.group(1).split(" (")[0].strip()
            out[name] = ""
        elif name:
            out[name] += line + "\n"
    return out


def lint_brief(text: str) -> list[str]:
    """Return a list of problems; an empty list means the brief passes these checks."""
    problems: list[str] = []
    secs = sections(text)
    for s in SECTIONS:
        if s not in secs:
            problems.append(f"missing section: {s}")
        elif not secs[s].strip() or re.search(r"<[^>\n]+>", secs[s]):
            problems.append(f"section not filled in: {s}")
    goal = secs.get("Product Goal", "")
    if goal.strip() and not re.search(r"\d", goal):
        problems.append("Product Goal has no number (metric or time frame)")
    prob = secs.get("Problem", "")
    if prob.strip() and "evidence" not in prob.lower():
        problems.append("Problem names no evidence (interviews, data, sources)")
    scope = secs.get("Scope", "")
    if scope.strip() and not re.search(r"not now", scope, re.I):
        problems.append("Scope has no 'Not now' list")
    words = len(text.split())
    if words > MAX_WORDS:
        problems.append(f"{words} words; over the {MAX_WORDS}-word one-page limit")
    return problems
