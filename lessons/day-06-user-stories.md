# Day 6: Write user stories that pass INVEST

**Level:** Practitioner  **Time:** 75 min  **Output:** five stories that pass the linter in `src/pogs/stories.py`

## Learn
A common story format is "As a [user], I want [goal] so that [reason]," with acceptance criteria that make the story testable [S11]. Bill Wake's INVEST checklist says good stories are Independent, Negotiable, Valuable, Estimable, Small and Testable [S6]. Stories in XP are a card, a conversation and confirmation, so the text is a reminder to talk, not a contract [S6].

How to use that:
- **Role:** name a real persona ("front-desk coordinator"), not "user."
- **Want:** state the need, not the screen. "Confirm by replying to the text" leaves design open; "add a dropdown" closes it.
- **So that:** the value. If you cannot write it, question the story.
- **Small:** if it will not fit in a Sprint with margin, split it by user step or rule, not by technical layer.

The repo's linter checks form only (template, generic roles, vague words, solution words, missing or too many criteria). It cannot judge value. Its vague-word list and the 7-criteria limit are this guide's heuristics, not published rules.

## Example (ClinicFlow)
Weak: "As a user, I want an easy dropdown to confirm, so that it is better."

Better: "As a front-desk coordinator, I want patients to confirm by replying to a text, so that I spend less time on confirmation calls."

Run it:
```bash
PYTHONPATH=src python -m pogs.cli story \
 "As a front-desk coordinator, I want patients to confirm by replying to a text, so that I spend less time on confirmation calls." \
 "Given a reminder was sent, when the patient replies YES, then the visit shows confirmed."
```

## Exercise
1. Write five stories for your Day 5 goal. Use `templates/user_story.md`.
2. Run each through the CLI and fix every problem it lists.
3. Pick the one you think is the weakest even though it passed. Say what the linter missed.
4. Split one large story into three smaller ones that each deliver value alone.

## Check yourself
- Which INVEST letter did you violate most? Why?
- Is each story testable without asking you?
- Would a Developer be able to propose a better design than the one you hinted at?

## Common mistakes
"Technical stories" with no user value. Writing stories as a spec and skipping the conversation. Adding every edge case into one story.

## Go deeper
[Atlassian user stories](https://www.atlassian.com/agile/project-management/user-stories). [Effective User Stories (video)](https://www.youtube.com/watch?v=LPcLNpRr2AQ). Bill Wake's [INVEST article](https://xp123.com/invest-in-good-stories-and-smart-tasks/).

## Sources
[S6] [S11]
