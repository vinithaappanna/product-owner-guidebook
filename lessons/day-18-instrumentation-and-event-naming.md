# Day 18: Instrumentation and event naming

**Level:** Practitioner  **Time:** 60 min  **Output:** a small tracking plan with a naming rule you can check automatically

## Learn
Every metric in Days 11 and 17 is only as good as the events behind it. Instrumentation is the work of deciding what the product records, and naming is how people find it later. Segment's tracking plan guide gives three practices worth copying [S26]:
- **Start from business objectives.** Document the outcomes you want, then track the actions that tell you whether you are getting them. Segment suggests starting with fewer events tied to an objective and adding more as questions come up [S26].
- **Pick a casing convention and enforce it.** Segment recommends Title Case for event names and snake_case for property names [S26].
- **Pick an event name structure.** Segment uses an Object plus Action pattern, such as `Blog Post` + `Read` [S26].

How to use that:
- **The convention matters less than having one.** The ClinicFlow sample log uses snake_case verbs such as `send_reminder`. Segment's own advice is Title Case. Either works if the whole plan follows it. That is why the lint tool in this lesson takes the convention as a choice. Whether your team follows Segment's recommendation is a team decision, not a rule.
- **Names that differ only by case or separator are bugs.** `send_reminder` and `send-reminder` will split one behavior into two rows in every report.
- **A plan and a log can disagree both ways.** An event in the log but not the plan is undocumented. An event in the plan but never seen is broken, not shipped, or renamed. Both need an owner.
- **Write down the question each event answers.** If nobody can name the question, do not track it yet. This is an author heuristic, not a standard.

## Example (ClinicFlow)
Run the check against the sample log:

```bash
PYTHONPATH=src python -m pogs.cli events data/clinicflow_events.csv
PYTHONPATH=src python -m pogs.cli events data/clinicflow_events.csv title
```

The first run passes the snake_case convention and shows one finding: `cancel_appointment` is in the plan but never appears in the log. A planned event with zero rows means either the app never sends it or it was named differently. You cannot measure no-show recovery until that is settled. The second run checks the same names against the Title Case convention and fails all five, which shows that a "failure" depends on the rule you chose. The data is fictional.

## Exercise
1. Run both commands. Write one sentence on why the second fails.
2. Pick one convention for ClinicFlow and write why, in two lines.
3. Add a new event to `CLINICFLOW_PLAN` in `src/pogs/events.py` for a question in your Day 5 goal. Add the properties it needs, all snake_case.
4. Add a test in `tests/test_code.py` that fails if two planned events differ only by case or separator.
5. Name one event in a product you use that you suspect is never fired. How would you check?

## Check yourself
- What is the difference between an event name and a property name?
- Why are `send_reminder` and `send-reminder` a problem even though both are readable?
- Which business objective does each event in your plan serve?

## Common mistakes
Tracking everything "just in case". Renaming events without telling analysts. Letting each engineer pick a style. Treating a passing lint as proof the data is correct; it checks names, not whether the event fires at the right moment.

## Go deeper
[Segment tracking plan best practices](https://www.twilio.com/docs/segment/protocols/tracking-plan/best-practices). Ask your engineers how events are tested before release.

## Sources
[S26]
