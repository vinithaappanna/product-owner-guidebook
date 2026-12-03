# Day 19: A/B test basics and common errors

**Level:** Practitioner  **Time:** 75 min  **Output:** a one-paragraph test plan that fixes the sample size and the decision rule before launch

## Learn
An A/B test splits users into two groups, shows each a different version, and compares a metric. The dashboard question is: if there were no real difference, how often would we see a gap this large by chance? That answer is the significance level. Evan Miller points out that the calculation assumes the sample size was fixed in advance. If you instead keep checking and stop when the result looks significant, the reported significance levels stop meaning what they say [S27].

How to use that:
- **Fix the sample size before launch.** Write "we will stop after N users per arm" in the plan. Decide N from the smallest change you would act on (Day 20 covers this).
- **Do not stop early on a good-looking result.** Repeated looks raise the rate of false positives: you will call more no-difference tests significant, though not the reverse [S27]. Run `peeking` below to see the size of the effect.
- **Write the decision rule first.** Which metric decides, which direction counts, what you will do if it is flat. An author heuristic: if you cannot say what you would do with each outcome, do not run the test.
- **One test is not proof of a mechanism.** A significant result says the gap was unlikely under no difference. It does not say why it happened or that it will hold next quarter.

The code in `src/pogs/abtest.py` is a normal-approximation z-test for two conversion rates and a seeded simulation, for learning. A real team should use its experimentation platform and ask an analyst to review the design. The numbers below are fictional.

## Example (ClinicFlow)
Suppose a new reminder wording is tried on 400 patients per arm, and 120 confirm with wording A and 150 with B:

```bash
PYTHONPATH=src python -m pogs.cli abtest 120 400 150 400
PYTHONPATH=src python -m pogs.cli peeking 10
PYTHONPATH=src python -m pogs.cli peeking 1
```

The first command gives 30.0% vs 37.5%, z about 2.24 and p about 0.025. That is a fair result only if the 400 per arm was the plan from the start. The second runs 400 simulated tests where A and B are identical, checked 10 times. Looked at once at the end, about 5% come out "significant", as designed. Stopping at the first significant look, about 20% do in this simulation, with a few points of simulation noise. Every one of those is a false win. The third command, with a single look, shows the two rates match. Miller's own worked example is in [S27]; its setup differs from this simulation, so compare the pattern and not the figures.

## Exercise
1. Run the three commands. Write one sentence on why the fixed-sample rate stays near 5% and the stop-at-first rate does not.
2. Run `peeking 3` and then `peeking 20`. How does the stop-at-first rate change?
3. Write a test plan for one change you want to try in ClinicFlow: the metric, N per arm, the stop date, the decision rule and what you will do if the result is flat.
4. Add a test that checks `two_proportion_z` on a case you can compute by hand.

## Check yourself
- Why does checking a test daily and stopping at the first significant result mislead?
- What must be written down before launch, and by whom?
- What does a significant result not tell you?

## Common mistakes
Stopping when the dashboard turns green. Changing the success metric after seeing results. Running many variants and reporting the best one. Treating "not significant" as "no effect" when the test was small. Reading a percent "chance to beat control" as a plain probability that B is better.

## Go deeper
[How Not To Run an A/B Test, Evan Miller](https://www.evanmiller.org/how-not-to-run-an-ab-test.html). Ask your analyst how your team decides sample size and handles early looks.

## Sources
[S27]
