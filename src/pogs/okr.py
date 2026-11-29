"""Check that OKRs are written as outcomes with numbers.

Google's re:Work guide (S15) says key results are measurable and graded 0 to 1.0,
with 0.6 to 0.7 a typical sweet spot for ambitious goals. The activity-word list
is a teaching heuristic of this guide.
"""
from __future__ import annotations

from dataclasses import dataclass

ACTIVITY_WORDS = ("launch", "ship", "build", "implement", "release", "deliver", "create", "write", "run")


@dataclass(frozen=True)
class KeyResult:
    text: str
    baseline: float
    target: float
    current: float | None = None


def grade(kr: KeyResult) -> float:
    """Progress from baseline to target, clamped to 0..1. Works for decreasing targets."""
    if kr.current is None or kr.target == kr.baseline:
        return 0.0
    g = (kr.current - kr.baseline) / (kr.target - kr.baseline)
    return round(max(0.0, min(1.0, g)), 2)


def lint_okr(objective: str, krs: list[KeyResult]) -> list[str]:
    problems = []
    if not objective.strip():
        problems.append("Objective is empty.")
    if not 2 <= len(krs) <= 5:
        problems.append(f"{len(krs)} key results: use 2 to 5 so each one gets real attention.")
    for kr in krs:
        first = kr.text.strip().split(" ")[0].lower() if kr.text.strip() else ""
        if first in ACTIVITY_WORDS:
            problems.append(f"'{kr.text[:40]}' starts with an activity word. Measure the outcome, not the output.")
        if kr.baseline == kr.target:
            problems.append(f"'{kr.text[:40]}' has the same baseline and target.")
    return problems
