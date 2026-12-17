# Day 33: Unit economics for POs

**Level:** Practitioner  **Time:** 55 min  **Output:** a small break-even model and a decision that changes when one assumption changes

## Learn
A product owner needs to know what counts as one unit before comparing revenue and cost. For a product sold to clinics on a monthly plan, one unit could be one paying clinic for one month. Do not subtract the cost of supporting one appointment from the revenue of serving one clinic for a month. Convert both to the same unit and period first.

The U.S. Small Business Administration defines break-even as the point where total revenue equals total cost. For one product with a constant selling price and variable cost per unit, its formula is fixed costs divided by selling price per unit minus variable cost per unit [S46]. In this lesson, call that difference the contribution per unit: the dollars one unit leaves to cover fixed costs. If contribution is positive and units are sold in whole numbers, round the break-even volume up to the next whole unit when needed. If contribution is zero or negative and fixed costs are positive, no amount of volume breaks even under these assumptions.

**Author heuristic:** Put the unit, period and assumptions above the calculation. Split costs that rise with each unit from costs that stay fixed over the range you are modeling. Label estimates and unknowns. Recalculate with one important input changed, then decide what you would measure before making a backlog or launch decision.

## Example (ClinicFlow)
ClinicFlow is fictional. The team models one paying clinic-month for its appointment-change product. It assumes $150 in revenue, $50 in variable costs (including support), and $4,800 in fixed costs per month at the volume shown. It excludes one-time build costs and assumes no change in price, clinic mix or staffing within this range. None of these numbers is a quote or a market estimate.

| Scenario | Revenue per clinic-month | Variable cost per clinic-month | Contribution per clinic-month | Clinic-months needed per month |
| --- | ---: | ---: | ---: | ---: |
| Base case | $150 | $50 | $100 | 48 |
| Support costs $20 more per clinic-month | $150 | $70 | $80 | 60 |

At 50 paying clinics, the base case contributes $5,000 toward the $4,800 monthly fixed costs, leaving $200 in this model. The higher-support case contributes $4,000, leaving an $800 shortfall. The team does not tell stakeholders the product is profitable. It measures support minutes per clinic-month in a small pilot before committing to a broader rollout. If adding more clinics would require a new fixed staffing cost, it models that step separately instead of assuming the same $4,800 holds at every volume.

## Exercise
1. Choose a fictional product. Define a unit, a period, and the range where your cost assumptions apply.
2. Write down revenue and variable cost per unit and fixed cost for that same period. Name one cost you left out and say why.
3. Calculate contribution, break-even volume and the modeled surplus or shortfall at one realistic volume for your example.
4. Change one cost assumption. Write a decision that might change with the result and one measurement that could reduce the uncertainty.

## Check yourself
- Why can't you compare per-appointment support cost directly with per-clinic monthly revenue?
- Does positive contribution per unit mean the product covers fixed costs at its current volume?
- What happens to the break-even volume when variable cost rises and price stays the same?

## Common mistakes
Mixing one-time costs with monthly figures without saying how. Using an average that hides a high-support group. Assuming fixed costs stay flat at any volume. Treating a planning estimate as realized profit or using a break-even number to claim customers are willing to pay.

## Go deeper
Read the [break-even point section of the SBA's planning guide](https://www.sba.gov/counseling/plan-your-business/). Try the same example with a fixed staffing step at 55 clinics, and check whether each answer is valid at the volume where you calculated it.

## Sources
[S46]
