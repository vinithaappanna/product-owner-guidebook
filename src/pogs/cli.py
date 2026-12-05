"""Command line: rank the sample backlog, lint a story, show funnel metrics.

  PYTHONPATH=src python -m pogs.cli rice data/clinicflow_backlog.csv
  PYTHONPATH=src python -m pogs.cli funnel data/clinicflow_events.csv
  PYTHONPATH=src python -m pogs.cli brief examples/clinicflow_brief.md
  PYTHONPATH=src python -m pogs.cli sql data/clinicflow_events.csv events_vs_users
  PYTHONPATH=src python -m pogs.cli events data/clinicflow_events.csv [snake|title]
  PYTHONPATH=src python -m pogs.cli abtest 120 400 150 400      # conversions_a n_a conversions_b n_b
  PYTHONPATH=src python -m pogs.cli peeking [looks]
  PYTHONPATH=src python -m pogs.cli samplesize 0.30 0.375 [alpha] [power]   # users needed per arm
  PYTHONPATH=src python -m pogs.cli power 0.30 0.375 400      # simulated power at n per arm
  PYTHONPATH=src python -m pogs.cli retry post|put [retries]   # duplicate records after client retries
  PYTHONPATH=src python -m pogs.cli story "As a ..., I want ..., so that ..." "Given a, when b, then c"
"""
import sys

from pogs import abtest, api, brief, events, metrics, prioritize, sqlq, stories


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[0]
    if cmd == "rice":
        items = prioritize.load_items(argv[1])
        for i, s in prioritize.rank(items):
            print(f"{s:8.0f}  {i.id}  {i.title}  [{i.moscow}, confidence {i.confidence}]")
        for w in prioritize.moscow_warnings(items) + prioritize.confidence_flags(items):
            print("WARN", w)
        return 0
    if cmd == "funnel":
        ev = metrics.load_events(argv[1])
        for step, n, rate in metrics.funnel(ev, ["signup", "connect_calendar", "send_first_reminder"]):
            print(f"{step:22s} {n:5d}  {rate:6.1%}")
        print("7-day activation:", metrics.activation_rate(ev, "signup", "send_first_reminder", 7))
        print("weekly retention:", metrics.weekly_retention(ev, "signup", "send_reminder", 4))
        return 0
    if cmd == "sql":
        con = sqlq.connect(argv[1])
        for name in argv[2:] or sorted(sqlq.QUESTIONS):
            cols, rows = sqlq.run(con, name)
            print(f"-- {sqlq.QUESTIONS[name][0]}\n{sqlq.QUESTIONS[name][1]}\n{cols}")
            for r in rows:
                print(r)
        return 0
    if cmd == "events":
        conv = argv[2] if len(argv) > 2 else "snake"
        problems = events.lint_plan(events.CLINICFLOW_PLAN, conv)
        aud = events.audit_log(argv[1], events.CLINICFLOW_PLAN)
        print(f"convention: {conv}; plan problems: {len(problems)}")
        for p in problems:
            print("-", p)
        print("in log but not in plan:", aud["unplanned"] or "none")
        print("in plan but never seen:", aud["unseen"] or "none")
        return 0 if not problems else 1
    if cmd == "abtest":
        ca, na, cb, nb = map(int, argv[1:5])
        print(abtest.two_proportion_z(ca, na, cb, nb))
        return 0
    if cmd == "samplesize":
        base, target = float(argv[1]), float(argv[2])
        alpha = float(argv[3]) if len(argv) > 3 else 0.05
        power = float(argv[4]) if len(argv) > 4 else 0.8
        print({"per_arm": abtest.sample_size_per_arm(base, target, alpha, power), "alpha": alpha, "power": power})
        return 0
    if cmd == "power":
        base, target, n = float(argv[1]), float(argv[2]), int(argv[3])
        print({"n_per_arm": n, "simulated_power": abtest.simulated_power(base, target, n)})
        return 0
    if cmd == "retry":
        try:
            retries = int(argv[2]) if len(argv) > 2 else 1
            print(api.simulate_retry(argv[1], retries))
        except ValueError as e:
            print(e)
            return 2
        return 0
    if cmd == "peeking":
        looks = int(argv[1]) if len(argv) > 1 else 10
        print(abtest.peeking_false_positive_rate(looks=looks))
        return 0
    if cmd == "story":
        rep = stories.lint_story(argv[1], argv[2:])
        print("OK" if rep.ok else "\n".join("- " + p for p in rep.problems))
        return 0 if rep.ok else 1
    if cmd == "brief":
        problems = brief.lint_brief(open(argv[1], encoding="utf-8").read())
        print("OK" if not problems else "\n".join("- " + p for p in problems))
        return 0 if not problems else 1
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
