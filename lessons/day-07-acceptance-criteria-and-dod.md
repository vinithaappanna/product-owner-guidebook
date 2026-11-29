# Day 7: Acceptance criteria and the Definition of Done

**Level:** Practitioner  **Time:** 60 min  **Output:** acceptance criteria for three stories and a team Definition of Done

## Learn
These two ideas are often confused:
- **Acceptance criteria** are specific to one story: the conditions that must hold for this story to be accepted [S11].
- The **Definition of Done (DoD)** applies to every backlog item: the quality bar for work to count as done. When a backlog item meets the DoD, the team has created an Increment. A version that stops meeting the DoD is not the Increment [S7].

Given/When/Then is a convenient way to write criteria: Given a context, when an action happens, then an observable result follows. (The format is a widely used convention. The linter in this repo enforces it for practice.)

Write criteria for behavior you can observe, including at least one failure or edge case. For regulated products, add criteria for privacy and audit needs, then confirm with your compliance team, because the actual rules depend on your jurisdiction.

A sample DoD for a software team (adapt it, the team owns it): code reviewed, automated tests pass, deployed to a test environment, accessibility check done, analytics events added, docs updated, no known critical defects.

## Example (ClinicFlow)
Story: patients confirm by replying to a text.
- Given a reminder was sent, when the patient replies YES, then the visit shows confirmed.
- Given a reminder was sent, when the patient replies NO, then the slot is flagged for the waitlist.
- Given the patient replies STOP, when the next reminder is due, then no message is sent.

DoD item shared by every story: "events for the new behavior appear in the analytics log."

## Exercise
1. Write 3 to 5 criteria for each of three Day 6 stories. Include one negative case each.
2. Draft a Definition of Done with 6 to 8 items for your imagined team. Mark which are automated.
3. Take one criterion and say whether it belongs to the story or the DoD, and why.

## Check yourself
- Could QA test each criterion without asking you?
- Which criteria hide a design decision?
- What happens to an item that meets its criteria but fails the DoD?

## Common mistakes
Criteria like "works well." DoD so long nobody follows it. Using the DoD to hold per-story requirements.

## Go deeper
[Definition of Done vs Acceptance Criteria (video)](https://www.youtube.com/watch?v=Hq9O7mnUNM4). [Scrum.org: Increment](https://www.scrum.org/resources/introduction-increment).

## Sources
[S7] [S11]
