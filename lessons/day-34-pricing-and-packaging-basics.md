# Day 34: Pricing and packaging basics

**Level:** Practitioner  **Time:** 55 min  **Output:** a two-package comparison and a plan to test one pricing assumption

## Learn
Packaging answers "what is included, and who is it for?" Pricing answers "how much is charged, for what unit, and how often?" Keep those decisions separate. Two packages can charge by the same unit, and the same package can be priced by different units.

Stripe's own billing documentation describes flat-rate subscriptions (a fixed amount for a tier), per-seat subscriptions (a charge tied to the number of users), and usage-based subscriptions (a charge tied to measured use) [S47]. These are examples of what that vendor supports, not evidence that one model sells better or a reason to pick that vendor.

**Author heuristic:** Start by writing what the customer is trying to do. Put the capabilities they need to complete that job in the package intended for them. Then choose a unit they can count and explain before the bill arrives. Test the package and the price in separate comparisons when you want to learn which change matters. An interview shows how someone understands an offer. It does not by itself establish what they would pay.

## Example (ClinicFlow)
ClinicFlow is fictional. A single-site clinic needs staff to see and act on appointment changes. A clinic group needs shared reporting across sites. The team draws up two packages with the same pricing unit: one clinic location per month. It defines a location as one clinic site set up in the product, regardless of staff logins. These prices are invented for the exercise, not quotes or benchmarks.

| Package | Who it is for | Included | Fictional price | Monthly bill for one site | Monthly bill for three sites |
| --- | --- | --- | ---: | ---: | ---: |
| Core | Teams coordinating appointments within a site | Appointment-change queue, status history, and staff access at each site | $150 per site per month | $150 | $450 |
| Group | Teams running shared operations across sites | Everything in Core, plus shared cross-site reporting and central permissions | $210 per site per month | $210 | $630 |

Instead of asking whether the table feels cheap, the PO gives clinic managers a scenario: "Three sites, eight staff accounts. You need one report across all three sites. Which package fits, and what would July cost?" The intended answer is Group at $630. An answer of $1,680 suggests the reader counted staff accounts instead of locations. Correct the wording and retest before interpreting a negative price reaction. For the next comparison, keep the Group features and billing unit the same and vary only the displayed price. Use the Day 33 cost model as a separate check: the cost to serve a site may differ across packages, and break-even is not a demand forecast.

## Exercise
1. Pick a fictional service and write one job for each of two customer groups. Define two packages with clear inclusion and limits.
2. Pick one billing unit and period. Write sample bills for two customer sizes, including one case that could cause confusion.
3. Write a package-comprehension test with an answer key. Decide what misunderstanding would make you revise the offer before testing price.
4. Draft a second comparison that changes only price. State what evidence you would seek before recommending a live change and what this comparison alone cannot tell you.

## Check yourself
- What changes if the billing unit goes from sites to staff accounts but the included features stay the same?
- Why would a price reaction be hard to interpret if a buyer computed a different bill than you intended?
- Which Day 33 assumption would you revisit if Group takes more support per site than Core?

## Common mistakes
Changing price and package together, then claiming you know which drove the reaction. Using a billing unit the buyer cannot predict. Creating two packages with no clear reason to choose one over the other. Treating stated interest as conversion or copying a competitor's published price without knowing what it includes.

## Go deeper
Read [Stripe's recurring pricing models](https://docs.stripe.com/products-prices/pricing-models). Redo the example with a per-seat or usage-based unit. Write how the bill changes for a clinic that adds staff but keeps the same number of sites, and what must be measured to calculate that bill.

## Sources
[S47]
