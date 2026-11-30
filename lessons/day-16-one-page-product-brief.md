# Day 16: Write a one-page product brief

**Level:** Practitioner  **Time:** 75 min  **Output:** a one-page brief that passes `pogs.cli brief`

## Learn
A brief is the page the team returns to when someone asks "why are we building this?" Atlassian's guide to product requirements documents says a good page gives "just enough" context, lists the assumptions the team is making, and says plainly what the team is not doing [S24]. It also lists anti-patterns worth avoiding: specifying the whole project before engineering starts, requiring iron-clad sign-off, never updating the page, and the Product Owner writing requirements without the team [S24]. Keep the page alive and short, and write it with the Developers and designer, not for them.

How to use that:
- **Problem with evidence:** who has it, how often, what it costs them, and where you learned that (interviews from Day 3, data, sources).
- **One Product Goal with a number:** reuse the Day 5 goal. A goal with no metric or time frame cannot be checked later [S5].
- **Not now:** name what you are leaving out and why. This is the cheapest way to prevent scope creep [S24].
- **Risks:** one row per risk type from Day 13 [S19], each with how you will find out.
- **Open questions:** a table of things to decide or research [S24].

The repo's checker (`src/pogs/brief.py`) tests form only: sections present and filled, a digit in the Product Goal, the word "evidence" in the Problem, a "Not now" list, and about one page of text. The 450-word limit and the digit rule are this guide's heuristics, not published rules. It cannot tell whether your evidence is good.

## Example (ClinicFlow)
`examples/clinicflow_brief.md` is a complete brief for a reply-to-confirm feature. All numbers in it are fictional. Run the checker on it and on the empty template:

```bash
PYTHONPATH=src python -m pogs.cli brief examples/clinicflow_brief.md
PYTHONPATH=src python -m pogs.cli brief templates/product_brief.md
```

The first prints OK. The second lists every unfilled section.

## Exercise
1. Copy `templates/product_brief.md` and fill it for your Day 5 Product Goal. Use real evidence from your Day 3 interviews, or say plainly that you have none yet.
2. Run the checker and fix every problem it lists.
3. Ask one person to read it for two minutes and tell you what they think you are building. Where they were wrong, rewrite the sentence.
4. Add two assumptions you are making and the cheapest way to test each. Put them under Open questions.

## Check yourself
- Could a Developer decide what to leave out using only the Scope section?
- Which sentence in your brief would change if your interviews said the opposite?
- Does your Product Goal still make sense if you remove the feature name?

## Common mistakes
Writing a long spec and calling it a brief. Listing features as the goal. Leaving "Not now" empty because everything feels important. Treating the brief as signed off forever instead of updating it as you learn.

## Go deeper
[Atlassian: How to create a product requirements document](https://www.atlassian.com/agile/product-management/requirements). Re-read your Day 13 risk table and check that every high risk appears in the brief.

## Sources
[S5] [S19] [S24]
