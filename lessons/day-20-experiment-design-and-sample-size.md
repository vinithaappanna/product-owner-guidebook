# Day 20: Experiment design and sample size

**Level:** Practitioner  **Time:** 75 min  **Output:** a test design with a baseline, the smallest change worth acting on, and the users needed per arm

## Learn
Day 19 said to fix the sample size before launch. This lesson is how to pick it. A sample size calculator asks for four inputs: the baseline conversion rate, the minimum detectable effect, the statistical power and the significance level, and returns a sample size per variation [S28]. In the calculator's wording, power is the percent of the time the minimum effect will be detected, assuming it exists, and the significance level alpha is the percent of the time a difference will be detected, assuming one does not exist [S28].

What that means for a product owner:
- **The baseline is something you measure, not guess.** Pull it from your own data (Day 17 and Day 18 show how). A wrong baseline gives a wrong sample size.
- **The minimum detectable effect is a business decision.** It is the smallest change you would act on. An author heuristic: ask "if the result were exactly this big, would we ship it?" If the answer is no, the number is too small.
- **Small effects cost many users.** Halving the effect you care about roughly quadruples the users needed (try 0.10 to 0.12 and then 0.10 to 0.11). Run `samplesize` below to see it.
- **Power and alpha are choices the team makes.** The examples here use 80% power and 5% alpha; your team may use others. Changing them changes the sample size, so agree on them before the test.
- **If you cannot reach the sample size, say so.** Either accept a larger minimum effect, wait longer, or do not run the test. A test too small to detect the change you care about mostly returns "not significant".

The functions in `src/pogs/abtest.py` use a normal approximation and a seeded simulation, for learning. Other calculators use slightly different formulas, so expect answers close to each other, not identical. A real team should use its experimentation platform and ask an analyst to review the design. The numbers below are fictional.

## Example (ClinicFlow)
Say 30% of patients confirm a reminder today and you would act on a rise to 37.5%:

```bash
PYTHONPATH=src python -m pogs.cli samplesize 0.30 0.375
PYTHONPATH=src python -m pogs.cli power 0.30 0.375 623
PYTHONPATH=src python -m pogs.cli power 0.30 0.375 208
PYTHONPATH=src python -m pogs.cli power 0.30 0.30 623
```

The first gives 623 patients per arm. The second simulates 1,000 tests where B really is 7.5 points better, run with 623 per arm: about 80% reach p below 0.05, which is the power we asked for. The third uses a third of the sample: only about a third reach significance, so most real improvements would be missed and reported as "no difference". The fourth simulates no real difference: about 5% still come out significant, which is the alpha we chose. Simulation results vary by a point or two.

Now suppose the smallest change you would act on is 2 points, from 30% to 32%. Run `samplesize 0.30 0.32`: the answer is about 8,400 per arm. If ClinicFlow sends 200 reminders a week, split across two arms, that test takes well over a year. That is a finding about the plan, not about the idea.

## Exercise
1. Run the four commands. Write one sentence on what each simulated rate tells you.
2. Run `samplesize 0.30 0.32` and `samplesize 0.30 0.375`. How many times larger is the first? Divide users per arm by your weekly volume per arm to get weeks.
3. Run `samplesize 0.30 0.375 0.05 0.9`. What does asking for more power cost?
4. Write a design for one ClinicFlow change: baseline (and where it comes from), the smallest change you would act on, alpha, power, users per arm, expected duration, and the decision rule from Day 19.
5. Add a test that checks `sample_size_per_arm` on an input you can compute by hand.

## Check yourself
- Which input to the calculator is a business decision, and who should make it?
- Why does a small sample usually produce "not significant" even when the change is real?
- What do you do when the needed sample would take longer than you can wait?

## Common mistakes
Choosing the minimum effect after seeing the result. Using a baseline from a different season or segment. Picking the sample size to fit the calendar instead of the effect. Reading "not significant" from an underpowered test as "no effect". Running several variants without adding users for each.

## Go deeper
[Sample Size Calculator, Evan Miller](https://www.evanmiller.org/ab-testing/sample-size.html). Ask your analyst how your team picks the minimum detectable effect and what power and alpha it uses.

## Sources
[S27] [S28]
