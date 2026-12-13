# Day 29: Handling conflicting stakeholders

**Level:** Practitioner  **Time:** 45 min  **Output:** a short backlog decision with trade-offs and a condition for revisiting it

## Learn
When two stakeholders ask for the same delivery slot, start by asking what each needs to accomplish. One might need a date because a pilot starts then. Another might need evidence that a recurring problem is getting fixed. Those needs can point to different options than the features first requested.

In Scrum, the Product Owner is accountable for the Product Goal and for ordering the Product Backlog. The Scrum Guide says one person holds that accountability and can represent the needs of many stakeholders. Stakeholders can make a case for a change. The Sprint Review is a working session where the Scrum Team and stakeholders inspect progress and discuss what to do next; the backlog may change as a result [S42]. That does not mean the Product Owner can override decisions that belong to other roles, such as your organization's release or risk approval.

**Author heuristic:** Write the shared goal, each person's stated need, and the constraint that makes the requests compete. Compare at least two feasible options against the same criteria. Then state which option you recommend, what will wait, and what new evidence would change the decision. Ask the stakeholders to check your understanding of their needs, without asking them to agree with your recommendation.

## Example (ClinicFlow)
The fictional ClinicFlow pilot has one delivery slot. Clinic operations asks for a daily no-show export to decide which appointment slots to offer. Support asks for clearer cancellation messages because patients sometimes contact the team after an appointment changes. The pilot goal is to make appointment changes easier to understand and manage.

The product owner compares two options. Shipping the export gives operations a recurring view but leaves the cancellation wording unchanged. Updating the wording addresses an issue patients face directly, but operations would still need a way to get counts. Operations confirms that the existing aggregate dashboard can answer its pilot question once a week. Support confirms that its team can collect examples of messages patients still find unclear. The product owner orders the wording change first, leaves the export in the backlog, and sets a pilot review to check two things: whether operations could make its slot decision from the dashboard, and whether patients still asked about cancellation messages. If the dashboard cannot answer the slot question, the product owner will reconsider the export. This is a fictional choice based on the constraints, not a blanket rule to prioritize messages over reporting.

## Exercise
1. Pick two fictional ClinicFlow requests that compete for one delivery slot. Write what each stakeholder needs to do and by when.
2. Name the product goal and the constraint. Check which facts you know and which assumptions you would confirm with each stakeholder.
3. Compare two options using the same criteria, such as how each helps the goal and what it leaves unresolved.
4. Write a decision in four sentences: what goes first, why, what waits, and what would make you revisit it.

## Check yourself
- How can you tell whether stakeholders disagree about the goal or just how to reach it?
- Does asking a stakeholder to confirm their need give them the final backlog decision in Scrum?
- What evidence would reopen the export decision in the ClinicFlow example?

## Common mistakes
Comparing the loudness of the requests instead of their trade-offs. Promising both dates without checking capacity. Treating silence as agreement. Leaving the deferred request without a review condition.

## Go deeper
Read the Product Owner and Sprint Review sections of the [Scrum Guide](https://scrumguides.org/scrum-guide.html). Pick a decision the team could revisit at its next review and name what it needs to learn first.

## Sources
[S42]
