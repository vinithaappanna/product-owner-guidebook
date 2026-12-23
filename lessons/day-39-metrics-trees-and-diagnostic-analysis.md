# Day 39: Metrics trees and diagnostic analysis

**Level:** Practitioner  **Time:** 60 min  **Output:** a one-page metric tree and a diagnosis note

## Learn
A metric tree shows one outcome at the top and the smaller things you think move it underneath. It helps a team decide where to look when the top number changes.

A related tool is the driver diagram. NHS improvement guidance for commissioners describes it as a simplified model that breaks one improvement goal into primary and secondary drivers, and says each driver needs its own definition that can be measured [S52]. It was written for health service improvement, and borrowing it for product metrics is this guide's own adaptation. A branch is a belief about what matters. It is not proof of cause.

GOV.UK service guidance asks teams to start metrics from the purpose of the service, to use segments and trends over time for context, and to combine metrics with user research [S53].

**Author heuristic:** When a top number moves, check in this order. (1) Did the definition, tracking or data delivery change? (2) Did the mix of users or cases change? (3) Did the rate inside each group change? (4) What did users and staff see? Write down what you ruled out as well as what you found.

## Example (ClinicFlow)
ClinicFlow is fictional, and so are these numbers. The team tracks the share of booked appointments that are confirmed 24 hours ahead. It fell from 74% to 66% in a week.

Tree:

- Share of appointments confirmed
  - Booked with a reminder delivered: how many get confirmed?
  - Booked without a delivered reminder: how many get confirmed another way?
  - Mix: which clinic types do the appointments come from?

Split by clinic type:

| Clinic type | Last week | This week |
| --- | --- | --- |
| Established | 640 of 800 (80%) | 480 of 600 (80%) |
| New | 100 of 200 (50%) | 312 of 600 (52%) |
| All | 740 of 1,000 (74%) | 792 of 1,200 (66%) |

The total fell 8 points, yet neither group got worse. New clinics went from 20% of appointments to 50%. Apply last week's rates to this week's mix: (600 x 80% + 600 x 50%) / 1,200 = 65%. So the change in mix accounts for 9 points down (74% to 65%), and the change in rates inside the groups accounts for 1 point up (65% to 66%). The split depends on which week you hold fixed, so state your choice.

This does not explain why new clinics confirm less. The next step is to watch how two new clinics set up reminders and ask schedulers what gets in the way. The team also reports the two groups separately, so a growing share of new clinics does not hide or imitate a product problem.

## Exercise
1. Pick one outcome. Write its numerator, denominator, time window and data source, then add two levels of drivers under it.
2. Mark each branch as measured, measurable but not yet tracked, or a belief you cannot measure yet.
3. Take a change in the top number (real or invented). Split it by one group and calculate the result at the old rates with the new mix.
4. Write a five-line note: what moved, what you ruled out, what the split shows, what you still do not know, and what you will check next.

## Check yourself
- Can an overall rate fall while every group's rate holds or rises? Show how.
- Which of your branches is a measured number and which is a guess?
- What would you check before telling anyone the product got worse?

## Common mistakes
Treating a branch as proven cause. Comparing rates without counts. Adding up percentages from groups of different sizes. Explaining a drop before checking the tracking. Building a tree so large that nobody uses it.

## Go deeper
Read [How to set performance metrics for your service](https://www.gov.uk/service-manual/measuring-success/how-to-set-performance-metrics-for-your-service), then cards 5.1 and 5.2 of [An Improvement Framework for Commissioners](https://www.england.nhs.uk/improvement-hub/wp-content/uploads/sites/44/2017/11/NHSI_An-improvement-framework-for-commissioners.pdf).

## Sources
[S52] [S53]
