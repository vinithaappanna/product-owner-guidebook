# Day 17: SQL for product questions

**Level:** Practitioner  **Time:** 75 min  **Output:** three product questions answered with SQL you can explain line by line

## Learn
You do not need to be an analyst to ask data questions well. You need to know what a query counts. SQLite's documentation defines the pieces this lesson uses: `count(*)` returns the number of rows in a group, `count(X)` counts rows where X is not NULL, and `count(DISTINCT X)` counts different values of X rather than all rows [S25]. Mixing these up is the most common way a product number ends up wrong.

How to use that:
- **Write the question first, in words.** "How many patients signed up each week?" Then pick the table, the filter, and what to count.
- **Decide the unit.** Events, users and accounts are different units. "Reminders sent" is a count of events. "Users who received a reminder" is a count of distinct users. Say which one you mean.
- **Group to answer "per".** "Per week" or "per event" means `GROUP BY`. Everything in the output is either a grouped column or an aggregate [S25].
- **Check the answer a second way.** Compare a SQL result with a number you can get another route, such as the funnel from Day 11. If they differ, one of them counts something different.

The sample queries in `src/pogs/sqlq.py` use Python's built-in `sqlite3` on the synthetic ClinicFlow event log. The three questions are this guide's teaching examples, not a standard set. Your real warehouse may use a different SQL dialect, so read its docs before copying a query.

## Example (ClinicFlow)
Run all three questions:

```bash
PYTHONPATH=src python -m pogs.cli sql data/clinicflow_events.csv
```

Look at `send_reminder`. It has 278 events but only 176 distinct users, because some users got more than one reminder. If you reported "278 patients were reminded" you would be wrong by about a third. Look at `never_reminded`: 183 of 400 signups never sent a first reminder, which is the same number you get from the Day 11 funnel (400 minus 217). The data is fictional.

## Exercise
1. Run the command above. For each query, write one sentence that says what the unit is (event, user or week).
2. Change `events_vs_users` so it only counts events in October 2026. Run it and say what changed.
3. Write a fourth query in `QUESTIONS` that answers a question from your own Day 5 goal. Add a test that checks it against a number you computed in Python.
4. Find one number you have reported before. Say whether it was a count of events or of distinct users.

## Check yourself
- What is the difference between `count(*)` and `count(DISTINCT user_id)`?
- If a query joins two tables and the count doubles, what is the likely cause?
- Which number in your last readout would change if you swapped events for users?

## Common mistakes
Counting events and calling them users. Forgetting that a filter changes the question. Trusting a query because it ran without errors. Not saying the date range next to the number.

## Go deeper
[SQLite aggregate functions](https://www.sqlite.org/lang_aggfunc.html). Ask an analyst on your team to review one query you wrote.

## Sources
[S25]
