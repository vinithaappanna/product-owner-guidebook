"""Curriculum quality gate. Fails (exit 1) when a lesson breaks the contract.

Checks: sequential day numbers, required sections, a Sources line whose IDs exist in
SOURCES.md, every [S#] in the body is listed, every external link in a lesson appears
in SOURCES.md or RESOURCES.md (so it was verified), local links resolve, no em dashes,
and a minimum of substance (exercise steps and self-check questions).
"""
from __future__ import annotations

import os
import re
import sys

REQUIRED = ["## Learn", "## Example (ClinicFlow)", "## Exercise", "## Check yourself",
            "## Common mistakes", "## Go deeper", "## Sources"]
FILE_RE = re.compile(r"^day-(\d{2,3})-[a-z0-9-]+\.md$")
URL_RE = re.compile(r"https?://[^\s)>\]]+")
ID_RE = re.compile(r"\[(S\d+)\]")
LOCAL_RE = re.compile(r"\]\(((?!https?://|#)[^)]+)\)")
EMDASH = "\u2014"


def _norm(u: str) -> str:
    return u.rstrip(".,;").rstrip("/")


def check(root: str) -> list[str]:
    errs: list[str] = []
    sources = open(os.path.join(root, "SOURCES.md")).read()
    resources = open(os.path.join(root, "RESOURCES.md")).read()
    defined = set(re.findall(r"^\| (S\d+) \|", sources, re.M))
    known_urls = {_norm(u) for u in URL_RE.findall(sources + resources)}
    d = os.path.join(root, "lessons")
    files = sorted(f for f in os.listdir(d) if f.endswith(".md"))
    nums = []
    for f in files:
        m = FILE_RE.match(f)
        if not m:
            errs.append(f"{f}: bad filename (expected day-NN-slug.md)")
            continue
        nums.append(int(m.group(1)))
        text = open(os.path.join(d, f)).read()
        if not text.startswith(f"# Day {int(m.group(1))}:"):
            errs.append(f"{f}: title must start with '# Day {int(m.group(1))}:'")
        for h in REQUIRED:
            if h not in text:
                errs.append(f"{f}: missing section {h}")
        if "**Output:**" not in text or "**Level:**" not in text:
            errs.append(f"{f}: missing Level/Time/Output header line")
        if EMDASH in text:
            errs.append(f"{f}: contains an em dash")
        ids = set(ID_RE.findall(text))
        if not ids:
            errs.append(f"{f}: cites no sources")
        for i in sorted(ids - defined):
            errs.append(f"{f}: cites {i} which is not in SOURCES.md")
        sec = text.split("## Sources")[-1]
        if not ID_RE.search(sec):
            errs.append(f"{f}: Sources section lists no IDs")
        for u in URL_RE.findall(text):
            if _norm(u) not in known_urls:
                errs.append(f"{f}: link not listed in SOURCES.md or RESOURCES.md: {u}")
        for rel in LOCAL_RE.findall(text):
            if not os.path.exists(os.path.normpath(os.path.join(d, rel.split("#")[0]))):
                errs.append(f"{f}: broken local link {rel}")
        ex = text.split("## Exercise")[1].split("## ")[0] if "## Exercise" in text else ""
        if len(re.findall(r"^\d+\.", ex, re.M)) < 3:
            errs.append(f"{f}: exercise needs at least 3 numbered steps")
        chk = text.split("## Check yourself")[1].split("## ")[0] if "## Check yourself" in text else ""
        if len(re.findall(r"^- ", chk, re.M)) < 3:
            errs.append(f"{f}: needs at least 3 self-check questions")
    if nums != list(range(1, len(nums) + 1)):
        errs.append(f"lesson numbers not sequential from 1: {nums}")
    return errs


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    problems = check(root)
    print("\n".join(problems) if problems else "curriculum OK")
    sys.exit(1 if problems else 0)
