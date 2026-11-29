"""A small linter for user stories and acceptance criteria.

It checks form, not value. A story can pass every check and still be a bad idea.
Form follows the common template quoted by Atlassian (S11): "As a [user], I want
[goal] so that [reason]" plus acceptance criteria. The size check and the
vague-word list are teaching heuristics of this guide, not published rules.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

STORY_RE = re.compile(r"^\s*as an?\s+(?P<who>.+?),?\s+i want\s+(?P<what>.+?),?\s+so that\s+(?P<why>.+?)\.?\s*$", re.I | re.S)
VAGUE = ("fast", "easy", "user-friendly", "intuitive", "seamless", "better", "modern", "etc", "and so on", "robust")
SOLUTION_WORDS = ("button", "dropdown", "modal", "database", "api", "table", "microservice")
GWT_RE = re.compile(r"given .+ when .+ then .+", re.I | re.S)


@dataclass
class StoryReport:
    ok: bool
    problems: list[str] = field(default_factory=list)


def lint_story(story: str, criteria: list[str] | None = None, max_criteria: int = 7) -> StoryReport:
    problems: list[str] = []
    m = STORY_RE.match(story or "")
    if not m:
        return StoryReport(False, ["Not in the form: As a <who>, I want <what>, so that <why>."])
    who, what, why = (m.group(k).strip() for k in ("who", "what", "why"))
    if who.lower() in {"user", "users", "customer", "customers", "person", "people"}:
        problems.append("The role is generic. Name a real persona (e.g. front-desk coordinator).")
    if len(why.split()) < 3:
        problems.append("The 'so that' is too thin to explain the value.")
    text = f"{who} {what} {why}".lower()
    for w in VAGUE:
        if re.search(rf"\b{re.escape(w)}\b", text):
            problems.append(f"Vague word '{w}': say how you would measure it.")
    for w in SOLUTION_WORDS:
        if re.search(rf"\b{w}\b", what.lower()):
            problems.append(f"'{w}' prescribes a solution in the 'I want'. Describe the need and leave the design open.")
    criteria = criteria or []
    if not criteria:
        problems.append("No acceptance criteria. How will the team know it works?")
    if len(criteria) > max_criteria:
        problems.append(f"{len(criteria)} criteria: the story is probably too big. Split it.")
    for c in criteria:
        if not GWT_RE.search(c):
            problems.append(f"Criterion is not Given/When/Then: {c[:50]!r}")
    return StoryReport(not problems, problems)
