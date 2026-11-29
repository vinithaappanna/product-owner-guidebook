# Day 12: OKRs that measure outcomes

**Level:** Practitioner  **Time:** 60 min  **Output:** one objective with three graded key results

## Learn
Google's re:Work guide describes Objectives as ambitious, possibly uncomfortable, and Key Results as measurable and easy to grade with a number from 0 to 1.0. It describes 60 to 70 percent as the sweet spot, and says low grades should be treated as data for refining the next OKRs [S15].

Practical rules:
- Write key results as outcomes with a baseline and a target. "Launch SMS reminders" is an activity. "Cut no-show rate from 18% to 12%" is a result.
- Use 2 to 5 key results. (The range is this guide's heuristic.)
- Keep a separate commitment track for must-do work (security fixes, compliance deadlines) so it does not get graded as stretch.
- Grade honestly and write what you learned.

The repo includes a checker: `okr.lint_okr` flags key results that start with an activity word (launch, ship, build and so on) or have no change in target, and `okr.grade` computes progress from baseline to target, including for goals that go down.

## Example (ClinicFlow)
Objective: "Make every booked slot count." KRs: no-show rate 18% to 12%; confirmed-by-text share 40% to 70%; opt-out rate stays under 2%. If no-show reaches 14%, the grade is (18-14)/(18-12) = 0.67.

```python
from pogs import okr
kr = okr.KeyResult("No-show rate", baseline=18, target=12, current=14)
print(okr.grade(kr))   # 0.67
```

## Exercise
1. Fill `templates/okr.md` for a quarter of your capstone. Make every key result numeric.
2. Run `okr.lint_okr` on it from a Python shell and fix the findings.
3. Invent plausible quarter-end values, grade them, and write the learning note you would share.

## Check yourself
- Which KR could you hit without helping a user?
- Where do your OKRs and the Product Goal overlap or conflict?
- How would you handle a KR that hit 1.0 in week three?

## Common mistakes
Listing projects as KRs. Dozens of OKRs. Using OKRs for performance reviews so people sandbag. Never grading.

## Go deeper
[Google re:Work: set goals with OKRs](https://rework.withgoogle.com/intl/en/guides/set-goals-with-okrs).

## Sources
[S15]
