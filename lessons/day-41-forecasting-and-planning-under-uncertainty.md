# Day 41: Forecasting and planning under uncertainty

**Level:** Practitioner  **Time:** 60 min  **Output:** a forecast with a range, its assumptions, and a trigger for changing the plan

## Learn
A forecast says what you expect to happen. A target says what you want to happen. A plan says what you will do. Write them on separate lines, or a hoped-for number will slowly turn into the expected one.

Start with a simple method you can explain. The textbook Forecasting: Principles and Practice describes simple benchmarks, such as "next month equals last month" (the naive method) and "next month equals the average so far". It says a more complex method is not worth considering if it does not beat these [S56].

A single number hides how unsure you are. The same book says forecasts should come with prediction intervals, and that these usually get wider the further ahead you look [S57]. A prediction interval is a statistical range with a stated probability, built on assumptions about the errors. A rough range taken from a few past misses is useful for planning, but do not call it a 95% interval.

People planning their own work can lean hopeful. UK Treasury supplementary guidance on appraising public projects says appraisers tend to be overly optimistic about costs, benefits and duration, and recommends adjustments based on data from past or similar projects [S58]. It was published in 2013 and is not about software teams, so do not borrow its percentages.

**Author heuristic:** For every forecast, write the number, the range, the two or three assumptions that would break it, the date you will check it, and what you will do if it lands outside the range.

## Example (ClinicFlow)
ClinicFlow is fictional, and so are these numbers. The team wants to know how many support tickets to plan for in December.

| Month | June | July | August | September | October | November |
| --- | --- | --- | --- | --- | --- | --- |
| Tickets | 200 | 220 | 210 | 240 | 230 | 260 |

Before choosing a method, they test two on the last three months, using only the months before each one:

| Month | Actual | Last month | Miss | Average so far | Miss |
| --- | --- | --- | --- | --- | --- |
| September | 240 | 210 | 30 | 210 | 30 |
| October | 230 | 240 | 10 | 217.5 | 12.5 |
| November | 260 | 230 | 30 | 220 | 40 |

The average miss is 23.3 tickets for "last month" and 27.5 for "average so far". Three tests are too few to say one method is better in general. The team picks "last month" because it is simple and has not done worse here.

The December forecast is 260. In the five month-to-month changes from July to November, tickets moved between 10 down and 30 up, so the team plans around 250 to 290. That is a rough planning range, not a probability.

| Line | December |
| --- | --- |
| Forecast | 260 tickets, rough range 250 to 290 |
| Target | 230, if the new help page works |
| Assumptions | No large new customer, no pricing change, help page not yet counted |
| Plan | Current staff can handle 270. Agree on a backup person before December starts |
| Trigger | If tickets by 15 December are running above 270 for the month, bring in the backup |

The target does not lower the forecast. The help page has no results yet. Holidays may also change December, and six months of history cannot show that, so the team writes it down as a risk.

## Exercise
1. Pick one monthly or weekly number with at least six past values.
2. Test "last value" and "average so far" on the last three periods, using only earlier data each time. Record every miss.
3. Write a forecast and a rough range, and say how you got the range.
4. Add the target, assumptions, check date and trigger on separate lines. After the date, record what happened and keep the original forecast.

## Check yourself
- Which assumption, if wrong, would change your plan the most?
- What would you do differently at the top of the range than at the bottom?
- Could a season, launch or price change that is not in your history affect the result?

## Common mistakes
Reporting one number with no range. Quietly replacing the forecast with the target. Testing a method on data it has already seen. Calling a rough range a confidence level. Editing an old forecast after the result is known.

## Go deeper
Read [simple forecasting methods](https://otexts.com/fpp3/simple-methods.html) and [prediction intervals](https://otexts.com/fpp3/prediction-intervals.html). Then read the first two sections of the [optimism bias guidance](https://assets.publishing.service.gov.uk/media/5a74dae740f0b65f61322c72/Optimism_bias.pdf).

## Sources
[S56] [S57] [S58]
