"""Build the GitHub Pages site: docs/index.html plus one HTML page per lesson.

Run:  PYTHONPATH=src python -m pogs.site
Reads lessons/*.md, writes docs/lessons/*.html and docs/index.html. Links to
files outside lessons/ (SOURCES.md, templates, code) point at the GitHub repo.
Output is deterministic, so CI can check that the committed pages are current.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[2]
REPO = "https://github.com/vinithaappanna/product-owner-guidebook"
STYLE = ("body{font-family:system-ui,sans-serif;max-width:720px;margin:2.5rem auto;padding:0 1rem;"
         "color:#1b1f24;line-height:1.55}a{color:#1f5fd6}table{border-collapse:collapse}"
         "td,th{border:1px solid #ccd;padding:.3rem .5rem}code{background:#f2f4f7;padding:0 .2rem}")


def _fix_links(body: str) -> str:
    def repl(m: re.Match) -> str:
        url = m.group(1)
        if re.match(r"^(https?:|#|mailto:)", url):
            return m.group(0)
        path, _, frag = url.partition("#")
        name = path.split("/")[-1]
        if path.startswith("../") is False and "/" not in path and path.endswith(".md"):
            return f'href="{path[:-3]}.html{"#" + frag if frag else ""}"'          # another lesson
        clean = re.sub(r"^(\.\./)+", "", path)
        kind = "tree" if not Path(name).suffix else "blob"
        return f'href="{REPO}/{kind}/main/{clean}{"#" + frag if frag else ""}"'
    return re.sub(r'href="([^"]*)"', repl, body)


def lesson_files(root: Path = ROOT) -> list[Path]:
    return sorted((root / "lessons").glob("day-*.md"), key=lambda p: int(re.match(r"day-(\d+)-", p.name).group(1)))


def _title_and_meta(text: str) -> tuple[str, str]:
    lines = text.splitlines()
    title = lines[0].lstrip("# ").strip()
    meta = next((l for l in lines[1:6] if l.startswith("**Level:**")), "")
    level = re.search(r"\*\*Level:\*\*\s*(.*?)\s{2}", meta + "  ")
    return title, level.group(1) if level else ""


def render_lesson(text: str) -> str:
    title, _ = _title_and_meta(text)
    body = _fix_links(markdown.markdown(text, extensions=["tables"]))
    return (f'<!doctype html>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f"<title>{html.escape(title)}</title>\n<style>{STYLE}</style>\n"
            f'<p><a href="../index.html">All lessons</a></p>\n{body}\n')


def render_index(lessons: list[tuple[str, str, str]]) -> str:
    items = "\n".join(f'<li><a href="lessons/{html.escape(f)}">{html.escape(t)}</a> ({html.escape(lv)})</li>'
                      for f, t, lv in lessons)
    return (f'<!doctype html>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f"<title>Product Owner Guidebook</title>\n<style>{STYLE}</style>\n"
            "<h1>Product Owner Guidebook</h1>\n"
            f"<p>A free, day-by-day path to becoming an excellent product owner. {len(lessons)} lessons are ready, "
            "with one new lesson each day.</p>\n"
            f'<ul>\n<li><a href="dashboard.html">Live dashboard</a> built by the Day 11 code from synthetic data</li>\n'
            f'<li><a href="{REPO}">Code and templates on GitHub</a></li>\n'
            f'<li><a href="{REPO}/blob/main/RESOURCES.md">Free tutorials and videos</a></li>\n'
            f'<li><a href="{REPO}/blob/main/SOURCES.md">Sources for every framework claim</a></li>\n</ul>\n'
            f"<h2>Lessons</h2>\n<ol>\n{items}\n</ol>\n"
            "<p>All data is synthetic. ClinicFlow is a fictional product.</p>\n")


def build(root: Path = ROOT) -> int:
    out = root / "docs" / "lessons"
    out.mkdir(parents=True, exist_ok=True)
    entries = []
    for p in lesson_files(root):
        text = p.read_text()
        (out / (p.stem + ".html")).write_text(render_lesson(text))
        title, level = _title_and_meta(text)
        entries.append((p.stem + ".html", title, level))
    (root / "docs" / "index.html").write_text(render_index(entries))
    return len(entries)


if __name__ == "__main__":
    print(f"built {build()} lessons")
