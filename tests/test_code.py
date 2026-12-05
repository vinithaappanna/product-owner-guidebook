import pytest
from datetime import date

from conftest import ROOT
from pogs import dashboard, metrics, okr, prioritize, stories

BACKLOG = f"{ROOT}/data/clinicflow_backlog.csv"
EVENTS = f"{ROOT}/data/clinicflow_events.csv"


def test_rice_matches_published_formula():
    # Intercom Project 1 style: reach 450 x impact 2 x confidence 80% / effort 2
    it = prioritize.Item("X", "t", 450, "high", "medium", 2)
    assert prioritize.rice_score(it) == pytest.approx(450 * 2 * 0.8 / 2)


def test_rice_rejects_bad_input():
    with pytest.raises(ValueError):
        prioritize.Item("X", "t", 10, "huge", "high", 1)
    with pytest.raises(ValueError):
        prioritize.Item("X", "t", 10, "high", "high", 0.1)


def test_ranking_is_sorted_and_deterministic():
    items = prioritize.load_items(BACKLOG)
    r = prioritize.rank(items)
    scores = [s for _, s in r]
    assert scores == sorted(scores, reverse=True)
    assert [i.id for i, _ in r] == [i.id for i, _ in prioritize.rank(list(reversed(items)))]
    assert r[0][0].id == "CF-10"  # consent handling: reach 1800 x massive x high / 1


def test_moscow_warning_and_confidence_flag():
    many_must = [prioritize.Item(f"M{n}", "t", 1, "low", "high", 1, "must") for n in range(5)]
    assert prioritize.moscow_warnings(many_must)
    assert not prioritize.moscow_warnings(prioritize.load_items(BACKLOG))
    risky = [prioritize.Item("A", "t", 1000, "massive", "low", 1), prioritize.Item("B", "t", 1, "low", "high", 1)]
    assert prioritize.confidence_flags(risky) == ["A: top-3 but low confidence, run a cheap test first"]


GOOD = "As a front-desk coordinator, I want patients to confirm by text reply, so that I spend less time on phone calls."


def test_good_story_passes():
    rep = stories.lint_story(GOOD, ["Given a reminder was sent, when the patient replies YES, then the visit shows confirmed."])
    assert rep.ok, rep.problems


def test_story_problems_detected():
    assert not stories.lint_story("Build a dashboard").ok
    rep = stories.lint_story("As a user, I want an easy dropdown, so that it is better.", [])
    text = " ".join(rep.problems)
    for needle in ("generic", "easy", "dropdown", "acceptance criteria"):
        assert needle in text
    rep = stories.lint_story(GOOD, ["it works"])
    assert any("Given/When/Then" in p for p in rep.problems)
    assert any("too big" in p for p in stories.lint_story(GOOD, ["Given a when b then c"] * 8).problems)


EV = [
    ("a", "signup", date(2026, 1, 1)), ("a", "connect", date(2026, 1, 2)), ("a", "send", date(2026, 1, 3)),
    ("b", "signup", date(2026, 1, 1)), ("b", "connect", date(2026, 1, 5)),
    ("c", "signup", date(2026, 1, 1)), ("c", "send", date(2026, 1, 2)),  # skipped connect: not in funnel step 3
    ("a", "active", date(2026, 1, 9)), ("a", "active", date(2026, 1, 16)), ("b", "active", date(2026, 1, 3)),
]


def test_funnel_requires_order():
    f = metrics.funnel(EV, ["signup", "connect", "send"])
    assert f == [("signup", 3, 1.0), ("connect", 2, 0.6667), ("send", 1, 0.5)]


def test_activation_and_retention():
    assert metrics.activation_rate(EV, "signup", "send", 7) == pytest.approx(0.6667, abs=1e-4)
    r = metrics.weekly_retention(EV, "signup", "active", 2)
    # a active in week 1 (day 8) and week 2 (day 15); b's day-2 activity is week 0 and excluded
    assert r == {1: 0.3333, 2: 0.3333}


def test_weekly_counts_distinct_users():
    ev = EV + [("a", "active", date(2026, 1, 10))]
    counts = dict(metrics.weekly_counts(ev, "active"))
    assert sum(counts.values()) >= 3 and all(isinstance(v, int) for v in counts.values())


def test_okr_grade_and_lint():
    kr = okr.KeyResult("Reduce no-show rate", baseline=18, target=10, current=14)
    assert okr.grade(kr) == 0.5
    assert okr.grade(okr.KeyResult("x", 10, 20, 30)) == 1.0
    probs = okr.lint_okr("Fewer missed visits", [okr.KeyResult("Launch SMS reminders", 0, 1)])
    assert any("activity word" in p for p in probs) and any("2 to 5" in p for p in probs)
    ok = okr.lint_okr("Fewer missed visits", [okr.KeyResult("No-show rate", 18, 10), okr.KeyResult("Confirmed share", 40, 70)])
    assert ok == []


def test_sample_events_are_synthetic_and_stable():
    ev = metrics.load_events(EVENTS)
    assert 1000 < len(ev) < 3000
    assert all(u.startswith("u") for u, _, _ in ev)
    assert metrics.funnel(ev, ["signup", "connect_calendar", "send_first_reminder"])[0][1] == 400


def test_dashboard_builds_and_is_self_contained():
    page = dashboard.build(BACKLOG, EVENTS)
    assert "<svg" in page and "CF-10" in page and "Synthetic" in page
    assert "<script" not in page and "http://" not in page and "https://" not in page


def test_example_brief_passes_and_is_one_page():
    from pogs import brief
    text = open(f"{ROOT}/examples/clinicflow_brief.md", encoding="utf-8").read()
    assert brief.lint_brief(text) == []
    assert len(text.split()) <= brief.MAX_WORDS


def test_brief_template_fails_because_placeholders_are_unfilled():
    from pogs import brief
    problems = brief.lint_brief(open(f"{ROOT}/templates/product_brief.md", encoding="utf-8").read())
    assert any(p.startswith("section not filled in") for p in problems)


def test_brief_flags_missing_section_no_number_no_evidence_no_not_now():
    from pogs import brief
    text = ("# B\n\n## Problem\nPatients miss visits.\n\n## Product Goal\nReduce no-shows a lot.\n\n"
            "## Scope\nIn first release: texts.\n")
    problems = brief.lint_brief(text)
    assert "missing section: Risks" in problems and "missing section: Open questions" in problems
    assert "Product Goal has no number (metric or time frame)" in problems
    assert "Problem names no evidence (interviews, data, sources)" in problems
    assert "Scope has no 'Not now' list" in problems


def test_brief_length_limit_and_section_parser():
    from pogs import brief
    secs = brief.sections("## Risks (value, usability)\nx\n## Scope\ny\n")
    assert list(secs) == ["Risks", "Scope"]
    long = open(f"{ROOT}/examples/clinicflow_brief.md", encoding="utf-8").read() + " word" * 400
    assert any("one-page limit" in p for p in brief.lint_brief(long))


def test_sql_questions_match_python_metrics():
    import os
    from pogs import metrics, sqlq
    path = os.path.join(ROOT, "data", "clinicflow_events.csv")
    con = sqlq.connect(path)
    cols, rows = sqlq.run(con, "events_vs_users")
    assert cols == ["event", "events", "users"]
    by = {e: (n, u) for e, n, u in rows}
    assert by["signup"] == (400, 400)
    ev = metrics.load_events(path)
    assert by["send_reminder"][1] == len({u for u, e, _ in ev if e == "send_reminder"})
    assert by["send_reminder"][0] > by["send_reminder"][1]   # count(*) counts repeats, distinct does not
    fun = dict((s, n) for s, n, _ in metrics.funnel(ev, ["signup", "connect_calendar", "send_first_reminder"]))
    never = sqlq.run(con, "never_reminded")[1][0][0]
    assert never == fun["signup"] - len({u for u, e, _ in ev if e == "send_first_reminder"} & {u for u, e, _ in ev if e == "signup"})


def test_sql_unknown_question_and_empty_log(tmp_path):
    import pytest
    from pogs import sqlq
    p = tmp_path / "e.csv"
    p.write_text("user_id,event,date\n")
    con = sqlq.connect(str(p))
    assert sqlq.run(con, "events_vs_users")[1] == []
    with pytest.raises(KeyError):
        sqlq.run(con, "nope")


def test_event_lint_conventions_and_duplicates():
    from pogs import events
    assert events.lint_plan([{"event": "Appointment Booked", "properties": ["clinic_id"]}], "title") == []
    bad = events.lint_plan([{"event": "appointmentBooked", "properties": ["ClinicId"]}], "title")
    assert len(bad) == 2
    assert events.lint_plan([{"event": "send_reminder"}], "snake") == []
    assert events.lint_plan([{"event": "Send Reminder"}], "snake")  # wrong convention is flagged
    dup = events.lint_plan([{"event": "send_reminder"}, {"event": "send-reminder"}, {"event": "send_reminder"}], "snake")
    assert any("near-duplicate" in p for p in dup) and any("is a duplicate" in p for p in dup)
    with pytest.raises(ValueError):
        events.lint_plan([], "camel")


def test_event_audit_finds_planned_event_that_never_fires():
    from pogs import events
    aud = events.audit_log(EVENTS, events.CLINICFLOW_PLAN)
    assert aud["unplanned"] == [] and aud["unseen"] == ["cancel_appointment"]
    assert aud["counts"]["signup"] == 400


def test_two_proportion_z_matches_hand_calculation_and_validates():
    from pogs import abtest
    r = abtest.two_proportion_z(120, 400, 150, 400)
    # pooled 0.3375, se = sqrt(0.3375 * 0.6625 * 2/400) = 0.033437, z = 0.075 / se
    assert r["z"] == pytest.approx(2.243, abs=0.001) and r["p_value"] == pytest.approx(0.0249, abs=0.0005)
    assert abtest.two_proportion_z(50, 100, 50, 100)["p_value"] == 1.0
    assert abtest.two_proportion_z(0, 100, 0, 100)["p_value"] == 1.0          # no conversions: no evidence
    for bad in ((1, 0, 1, 10), (11, 10, 1, 10), (-1, 10, 1, 10)):
        with pytest.raises(ValueError):
            abtest.two_proportion_z(*bad)


def test_peeking_inflates_false_positives_but_one_look_does_not():
    from pogs import abtest
    many = abtest.peeking_false_positive_rate(looks=10)
    assert many["false_positive_fixed_sample"] < 0.09                         # near the nominal 5%
    assert many["false_positive_stop_at_first_significant"] > many["false_positive_fixed_sample"] + 0.08
    one = abtest.peeking_false_positive_rate(looks=1)
    assert one["false_positive_fixed_sample"] == one["false_positive_stop_at_first_significant"]
    assert abtest.peeking_false_positive_rate(looks=10) == many               # seeded: deterministic
    with pytest.raises(ValueError):
        abtest.peeking_false_positive_rate(n_per_arm=5, looks=10)


def test_sample_size_hand_checked_and_monotonic():
    from pogs import abtest
    # hand calculation: 0.30 -> 0.375, alpha 0.05, power 0.8: (1.96*sqrt(2*.3375*.6625)+0.8416*sqrt(.21+.2344))^2/.075^2 = 622.8 -> 623
    assert abtest.sample_size_per_arm(0.30, 0.375) == 623
    assert abtest.sample_size_per_arm(0.10, 0.12) == 3841
    assert abtest.sample_size_per_arm(0.10, 0.11) > abtest.sample_size_per_arm(0.10, 0.12)          # smaller effect, more users
    assert abtest.sample_size_per_arm(0.10, 0.12, power=0.9) > abtest.sample_size_per_arm(0.10, 0.12)
    assert abtest.sample_size_per_arm(0.10, 0.12, alpha=0.01) > abtest.sample_size_per_arm(0.10, 0.12)


def test_sample_size_validation():
    import pytest
    from pogs import abtest
    for bad in ((0.1, 0.1), (0, 0.1), (0.1, 1), (-0.1, 0.2)):
        with pytest.raises(ValueError):
            abtest.sample_size_per_arm(*bad)
    for kw in ({"alpha": 0}, {"alpha": 1}, {"power": 0}, {"power": 1.2}):
        with pytest.raises(ValueError):
            abtest.sample_size_per_arm(0.1, 0.12, **kw)


def test_simulated_power_matches_the_plan_and_drops_when_underpowered():
    from pogs import abtest
    n = abtest.sample_size_per_arm(0.30, 0.375)
    full = abtest.simulated_power(0.30, 0.375, n)
    assert 0.74 <= full <= 0.86                                   # planned 80%, Monte Carlo noise about 1.3 points
    half = abtest.simulated_power(0.30, 0.375, n // 3)
    assert half < 0.5 < full                                      # a third of the sample misses most real effects
    assert abtest.simulated_power(0.30, 0.375, n) == full         # seeded
    # no real difference: "power" is just the false positive rate, near alpha
    assert abtest.simulated_power(0.30, 0.30, n) < 0.09


def test_cli_samplesize_and_power(capsys):
    from pogs import cli
    assert cli.main(["samplesize", "0.30", "0.375"]) == 0
    assert "'per_arm': 623" in capsys.readouterr().out
    assert cli.main(["power", "0.30", "0.375", "623"]) == 0
    assert "simulated_power" in capsys.readouterr().out


def test_post_retry_duplicates_and_put_retry_does_not():
    from pogs import api
    assert api.simulate_retry("post", 2) == {"method": "post", "requests": 3, "records": 3}
    assert api.simulate_retry("put", 2) == {"method": "put", "requests": 3, "records": 1}
    assert api.simulate_retry("post", 0)["records"] == 1
    s = api.ReminderStore()
    assert s.put("x", {"a": 1}) == (201, "x") and s.put("x", {"a": 2}) == (200, "x") and s.rows["x"] == {"a": 2}


def test_simulate_retry_rejects_bad_input_and_cli_reports_it(capsys):
    import pytest
    from pogs import api, cli
    with pytest.raises(ValueError):
        api.simulate_retry("patch")
    with pytest.raises(ValueError):
        api.simulate_retry("post", -1)
    assert cli.main(["retry", "post", "3"]) == 0 and "'records': 4" in capsys.readouterr().out
    assert cli.main(["retry", "delete"]) == 2
