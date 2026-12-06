# Day 22: Working with engineering: estimates and trade-offs

**Level:** Practitioner  **Time:** 60 min  **Output:** a trade-off conversation plan for one ClinicFlow item: the question you ask, the options you offer, and what you will decide

## Learn
Estimates are an engineering judgment, and trade-offs are a shared conversation. Your job is to make the problem clear enough that the people doing the work can size it, and to make the choices between options explicit.

**Who sizes.** The Scrum Guide says the Developers who will be doing the work are responsible for the sizing, and that the Product Owner may influence the Developers by helping them understand and select trade-offs [S31]. That is a rule of the Scrum framework, not a law, and teams outside Scrum may work differently. Read it as a division of labor: you own the "why" and the options, they own the "how big".

**Refinement.** The same guide describes Product Backlog refinement as breaking down and further defining items into smaller, more precise items, an ongoing activity that adds details such as a description, order and size [S31]. Items that the team can finish within one Sprint are deemed ready for selection in Sprint Planning [S31]. A practical reading: an item that is too big to finish in a Sprint is not ready to be planned, and needs splitting or more detail first.

**Trade-offs.** Author heuristics, not part of the guide: (1) Offer two or three options, each with what it gives up, instead of one solution and a deadline. (2) Separate what must be true (a safety or compliance need) from what is preferred. (3) Ask for a range and the biggest unknown, not a single number. (4) Never treat an estimate as a promise; when the range is wide, plan a small step that removes the unknown first.

Questions to bring (author heuristics): What is the smallest version that still solves the user's problem? What is the riskiest assumption in this size? What would make it twice as big? What can we cut if it runs long?

## Example (ClinicFlow)
The item: "Let patients reschedule from the reminder text." You bring three options. A: a link that opens the existing booking page (small, patients must sign in). B: reply "R" by text to get a call back (small, adds staff work). C: full in-text rescheduling (large, needs the calendar rules from Day 21's data model).

Engineering answers with ranges: A a few days, B about a week, C weeks with one big unknown, how the calendar handles double bookings. You do not argue the number. You ask for the smallest step that removes the unknown, a spike on the calendar rules, and ship A first. The decision and its reason go into the backlog item.

## Exercise
1. Pick one ClinicFlow item and write the user problem in two sentences, with no solution in it.
2. Write three options. For each, say what it gives up.
3. Mark what must be true (for example, no patient information in a text message) and what is only preferred.
4. Write the four questions you will ask engineers, rewritten for your item.
5. Say what you would do if the answer for the largest option is "we do not know yet".

## Check yourself
- Who is responsible for sizing according to the Scrum Guide, and what may the Product Owner do?
- What does "ready for selection" mean for a backlog item in that guide?
- Why ask for a range and a biggest unknown instead of one number?

## Common mistakes
Negotiating the number down instead of the scope. Offering one option. Treating an estimate as a commitment. Skipping the "what must be true" list so safety needs surface late. Assuming every team uses Scrum rules.

## Go deeper
[The Scrum Guide, November 2020](https://scrumguides.org/scrum-guide.html). Ask your team how they size and whether they use the Scrum terms above.

## Sources
[S31]
