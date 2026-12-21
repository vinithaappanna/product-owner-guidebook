# Day 37: Build, buy or partner

**Level:** Practitioner  **Time:** 55 min  **Output:** a one-page sourcing decision and a test that could change it

## Learn
Start with the job the user needs to do, then split the solution into capabilities. You might build the workflow, buy a commodity component, and partner on a shared interface. Choose explicitly who owns each piece after launch, including support, changes, and exit.

The UK Government's purchasing strategy guidance asks teams to explain how a build or buy decision meets user needs. It recommends looking at full lifecycle costs and testing a small, hard problem and its integration before buying [S50]. Use this as a model for gathering evidence, not as a procurement rule for your organization.

**Author heuristic:** Separate must-pass requirements from preferences. If an option fails a must-pass test, a cheap price cannot make up for it. Compare the options over the same time horizon and at the same scale. List setup, integration, ongoing support, upgrades, and exit. Mark costs and timing as estimates, with the assumptions that could change their order. A partnership needs named owners on both sides and a plan for what happens if one side stops.

## Example (ClinicFlow)
ClinicFlow is fictional. A scheduler needs to see which appointment-change messages did not reach the intended recipient so the clinic can follow up. The team compares approaches for a message-status component, not for replacing the scheduling workflow. They set two must-pass tests: an undelivered message must appear in the clinic's work queue, and the team must be able to export delivery statuses with their original message IDs. All tests use fictional messages.

| Option | What ClinicFlow would own | What to prove before committing |
| --- | --- | --- |
| Build | Status lookup, retry handling, and support for the component | Replay an interrupted status update and verify that the queue shows one item, with no duplicate follow-up |
| Buy | Integration and clinic support; the vendor runs the status service | Induce a failed delivery in a trial and check that both the queue and exported file match the original message ID |
| Partner | Clinic workflow and local support; both teams agree who owns shared status changes | Run the failure drill together, including which team responds if the shared interface breaks |

The PO recommends a short buy trial, not a contract. One vendor demo showed successful delivery but did not cover the two must-pass tests. If the export loses IDs, the team will test a build prototype rather than score the export as a nice-to-have. Before committing to any route, the PO asks for the groups that will own support and exit to test a handoff. A working demo does not settle those costs.

## Exercise
1. Pick one capability. Write the user need in one sentence and turn it into two pass-or-fail checks.
2. Sketch build, buy, and partner options. For each, name the owner after launch and estimate one year of setup, operating, and exit costs under the same usage assumptions. Mark any costs you cannot yet estimate.
3. Design a trial for the hardest unresolved assumption. State the sample, expected result, and the result that would change your recommendation. Use fictional data.
4. Write a short recommendation with its decision owner and review date. Include what stays in-house, who handles outages, and one step to prove you can switch later.

## Check yourself
- Which must-pass check would you run before comparing prices?
- If the vendor or partner leaves, can the team read the exported data and resume work somewhere else?
- Who owns the user experience when two teams own different parts of the service?

## Common mistakes
Comparing build labor with only a license fee. Testing the happy path and leaving the handoff untested. Treating a promised feature as available today. Counting a partner's capability without naming who will maintain it. Hiding an unknown cost behind a precise score.

## Go deeper
Read [Define your purchasing strategy](https://www.gov.uk/guidance/define-your-purchasing-strategy). Use the trial guidance to rewrite one generic demo question as a test you could observe and score.

## Sources
[S50]
