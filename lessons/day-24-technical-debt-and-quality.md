# Day 24: Technical debt and quality

**Level:** Practitioner  **Time:** 60 min  **Output:** a one-page technical debt note for one ClinicFlow area: what it costs now, the options, and the rule for when it gets fixed

## Learn
Technical debt is the part of engineering work a product owner meets as "why is this taking so long?" Your job is not to judge the code. It is to understand what the debt costs the product and to make fixing it a visible choice.

**The metaphor.** Martin Fowler writes that technical debt is a metaphor, coined by Ward Cunningham, that treats cruft (deficiencies in internal quality that make a system harder to change) like a financial debt, and that the extra effort it takes to add new features is the interest paid on the debt [S33]. His worked example: a feature takes four days with a clear module structure and six days with a confusing one, so the two-day difference is the interest [S33].

**Paying down.** In the same article, cleaning up first only pays off if more similar work is coming. Five days of cleanup plus a four-day feature is nine days, against six without it, but with two more similar features the cleanup comes out ahead [S33]. He suggests paying the principal off gradually, and notes that cruft in a stable area only costs you when you have to change that area, so stable crufty code can be left alone while busy areas need a low tolerance [S33].

**A warning in the source.** Fowler says the metaphor is sometimes used to justify neglecting quality, that teams who take on debt to go faster often end up "maxing out all their credit cards", and that he treats the costs as estimates, not measurements, because productivity cannot be measured [S33]. Read the numbers in the example as an illustration of how to think, not as a rule.

Author heuristics, not part of the source: (1) Ask the team where the interest is highest: which area slows every change. (2) Put debt on the backlog as a user-facing cost ("every reminder change takes twice as long") instead of a code complaint. (3) Agree a standing share of capacity for it, and review the share each quarter. (4) Do not call a defect or a missing feature "debt". (5) Where a safety or privacy issue is involved, treat it as a risk to fix, not as debt to schedule; confirm with your security or compliance contact.

## Example (ClinicFlow)
Reminder rules are spread over three places in the code. A change to quiet hours took six days when engineers think it would take three in a clean structure. Two more reminder changes are planned this quarter. You ask for a range for a cleanup, and engineering says about five days. With the two planned changes, the cleanup pays for itself, so you schedule it first and note the reason in the backlog: "Reminder rule changes take twice as long. Clean up first, then ship quiet hours and the two planned changes."

The billing export is also messy, but nobody has changed it in a year. You leave it alone and write that down, so nobody asks again.

## Exercise
1. Pick one ClinicFlow area you think is slow to change. Say what makes it slow, in plain words.
2. Estimate the interest: how long a typical change takes now, and how long engineering thinks it would take if cleaned up.
3. List the planned changes to that area over the next quarter.
4. Compare the cleanup cost with the interest across those changes. Write the result and say it is an estimate.
5. Write your rule for when this kind of work gets scheduled, and what share of capacity you will protect.

## Check yourself
- What is the "interest" on technical debt in Fowler's example?
- When does a cleanup pay for itself, and when does it not?
- Why can crufty code in a stable area be left alone?

## Common mistakes
Treating debt as a moral failing. Asking for exact numbers. Calling every bug "debt". Cleaning everything at once. Using "debt" as a reason to skip quality on purpose, then never paying it back. Scheduling safety or privacy fixes as optional.

## Go deeper
[Technical Debt, Martin Fowler](https://martinfowler.com/bliki/TechnicalDebt.html). Ask your team which area they would fix first, and what it would save.

## Sources
[S33]
