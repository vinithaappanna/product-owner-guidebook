import os
import shutil
import sys

from conftest import ROOT

sys.path.insert(0, os.path.join(ROOT, "scripts"))
import check_curriculum  # noqa: E402


def test_real_curriculum_passes():
    assert check_curriculum.check(ROOT) == []


def test_at_least_fifteen_lessons():
    assert len(os.listdir(os.path.join(ROOT, "lessons"))) >= 15


def _copy(tmp_path):
    for n in ("lessons", "SOURCES.md", "RESOURCES.md", "templates", "data", "guides"):
        src = os.path.join(ROOT, n)
        (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, tmp_path / n)
    return str(tmp_path)


def test_checker_catches_unknown_source_and_missing_section(tmp_path):
    root = _copy(tmp_path)
    p = os.path.join(root, "lessons", "day-01-what-a-product-owner-does.md")
    t = open(p).read().replace("[S1]\n", "[S99]\n").replace("## Common mistakes", "## Oops")
    open(p, "w").write(t)
    errs = check_curriculum.check(root)
    assert any("S99" in e for e in errs) and any("Common mistakes" in e for e in errs)


def test_checker_catches_gap_unlisted_link_and_emdash(tmp_path):
    root = _copy(tmp_path)
    os.remove(os.path.join(root, "lessons", "day-02-agile-mindset.md"))
    p = os.path.join(root, "lessons", "day-03-talk-to-customers.md")
    open(p, "a").write("\nSee https://example.invalid/unverified and a dash \u2014 here.\n")
    errs = " | ".join(check_curriculum.check(root))
    assert "not sequential" in errs and "example.invalid" in errs and "em dash" in errs
