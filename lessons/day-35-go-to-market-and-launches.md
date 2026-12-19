# Day 35: Go-to-market and launches

**Level:** Practitioner  **Time:** 55 min  **Output:** a one-page launch plan with an audience, a first success measure, and a decision to expand, hold, or roll back

## Learn
A release makes a capability available. A launch gets the right people to try it, helps them through their first use, and gives the team a way to decide what happens next. A go-to-market plan ties those steps together: who gets the offer, what problem it addresses, where they hear about it, and who helps if they get stuck.

The GOV.UK Service Manual starts its private beta with a limited set of real users to gather feedback and improve the service. It asks teams to collect data on success measures, keep learning, and make sure support staff can handle new users [S48]. That is guidance for UK government services. Use the limited rollout as an example, not their review process as a requirement for your product.

**Author heuristic:** Pick one first-use action that reflects the promised benefit, count it against an explicit eligible audience, and pair it with a guardrail for harm or operational load. Agree in advance who calls expand, hold, or roll back. Write down how to reach people after a pause and what happens to work they started before it.

## Example (ClinicFlow)
ClinicFlow is fictional. The team wants schedulers to route appointment changes to a shared queue instead of forwarding messages by hand. It invites 20 clinic sites with an assigned queue owner. The first-use measure counts sites, not staff logins. All figures and thresholds below are invented, not benchmarks.

| Launch decision | Pilot plan |
| --- | --- |
| Audience and promise | Invite 20 sites with a named queue owner. The message: "Give every appointment change one place to be picked up." |
| Channel and handoff | The onboarding lead sends a short walkthrough to each site's owner, who shows schedulers how to route their first change. Support gets a runbook and an escalation contact before invitations go out. |
| First-use measure | Count invited sites that route a change and have a scheduler mark it handled within seven days of invitation. Keep all 20 invited sites in the denominator, even if they never open the walkthrough. Note separately which sites had no change to handle. |
| Guardrail and fallback | A confirmed lost change triggers a rollback. The operations lead pauses the new route, switches incoming changes to the prior workflow, and assigns staff to reconcile open queue items rather than dropping them. |
| Review | On day eight, the PO and the operations lead expand to the next cohort only if at least 14 sites completed first use and no lost changes were confirmed. Below 14, hold and investigate. A confirmed lost change overrides the adoption threshold. |

Suppose 16 sites opened the walkthrough and 11 completed first use. With no confirmed lost changes, the team holds: 11 of 20 is below the agreed threshold. The walkthrough opens are a clue, not a success measure. The team checks whether sites lacked changes to route, could not find the queue, or did not know who should close an item. It logs what it learns before inviting another cohort.

## Exercise
1. Pick a fictional release. Name the first audience, the task it needs to complete, and one reason another audience should wait.
2. Draft the invitation and identify who owns onboarding, support, and the launch decision. Write the first useful action, who counts in its denominator, and when the measurement window ends.
3. Pick one success threshold and a guardrail. Write expand, hold, and rollback rules, including who handles open work after a rollback.
4. Invent results where many people open the announcement but few reach first use. Apply your rules and write what you would investigate before expanding.

## Check yourself
- Why is 11 of 20 the pilot's first-use rate rather than 11 of 16?
- What should the team do if 16 of 20 sites complete first use but one confirmed change is lost?
- Which part of the plan helps distinguish "nobody needed the queue this week" from "people needed it but couldn't use it"?

## Common mistakes
Treating the announcement as the launch. Switching denominators after seeing the results. Using clicks as evidence that the user finished the task. Expanding because usage looks good while support is unprepared. Turning the feature off without assigning someone to deal with work already in flight.

## Go deeper
Read [How the beta phase works](https://www.gov.uk/service-manual/agile-delivery/how-the-beta-phase-works). Find one way its service team prepares support before inviting more users. Adapt that idea to your pilot and name the teammate who will test it before launch.

## Sources
[S48]
