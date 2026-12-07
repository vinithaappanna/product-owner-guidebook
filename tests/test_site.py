from pathlib import Path

from pogs import site


def test_links_lesson_to_lesson_and_repo_files():
    out = site._fix_links('<a href="day-02-x.md">a</a> <a href="../SOURCES.md#s1">b</a> <a href="../templates">c</a> '
                          '<a href="https://x.org/a.md">d</a> <a href="#top">e</a>')
    assert 'href="day-02-x.html"' in out
    assert f'href="{site.REPO}/blob/main/SOURCES.md#s1"' in out
    assert f'href="{site.REPO}/tree/main/templates"' in out
    assert 'href="https://x.org/a.md"' in out and 'href="#top"' in out


def test_build_writes_a_page_per_lesson_and_index_lists_all(tmp_path):
    (tmp_path / "lessons").mkdir()
    (tmp_path / "docs").mkdir()
    for n in (2, 10):
        (tmp_path / "lessons" / f"day-{n:02d}-t.md").write_text(f"# Day {n}: T\n\n**Level:** Starter  **Time:** 5 min\n\n## Learn\nHi | x\n")
    assert site.build(tmp_path) == 2
    idx = (tmp_path / "docs" / "index.html").read_text()
    assert idx.index("day-02-t.html") < idx.index("day-10-t.html") and "2 lessons" in idx and "(Starter)" in idx
    page = (tmp_path / "docs" / "lessons" / "day-02-t.html").read_text()
    assert "<h1>Day 2: T</h1>" in page and "../index.html" in page


def test_every_committed_lesson_has_a_page():
    root = site.ROOT
    for p in site.lesson_files(root):
        assert (root / "docs" / "lessons" / (p.stem + ".html")).exists(), p.name
