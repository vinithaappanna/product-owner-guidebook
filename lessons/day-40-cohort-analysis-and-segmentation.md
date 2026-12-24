# Day 40: Cohort analysis and segmentation

**Level:** Practitioner  **Time:** 60 min  **Output:** a cohort table and a note on what it can and cannot show

## Learn
A segment is a group you pick by a shared trait, such as clinic size. A cohort is a group that shares a starting point or characteristic, which you then follow over time. Google's help page for its Analytics cohort report uses acquisition date as an example of the shared characteristic [S54]. Google is the vendor of that tool, so treat its page as a description of one product.

The same page shows why you must write your definitions down. In that tool, a cell can count people who returned in that one period, in that period and all earlier ones, or in any period, and these give different numbers from the same behavior. It also bases cohorts on device data only, so one person on two devices may not be counted as one [S54].

**Author heuristic:** Before you read a cohort table, write four things: who enters, on what date, what counts as coming back, and who is in the denominator. Leave a cell blank when a cohort has not had time to reach it. A blank is not a zero.

Splitting data into small groups can identify people or organisations. UK government statistical guidance on tables from administrative data warns that small counts can create that risk, and that someone may work out a hidden number by comparing tables [S55]. It is written for producers of statistics. Ask your privacy or legal expert what rules apply before you share small segments.

## Example (ClinicFlow)
ClinicFlow is fictional, and so are these numbers. A clinic is retained if it sends at least one reminder in its fourth week after starting.

| Start month | Clinics | Active in week 4 |
| --- | --- | --- |
| October | 40 | 28 of 40 (70%) |
| November | 60 | 33 of 60 (55%) |
| December | 20 | not reached yet |

Week 4 retention for the clinics that have reached it is 61 of 100 (61%). Counting the December clinics as lost would give 61 of 120 (51%), which is wrong.

Split by how each clinic was set up:

| Start month | Assisted setup | Self-serve setup |
| --- | --- | --- |
| October | 23 of 30 (77%) | 5 of 10 (50%) |
| November | 14 of 18 (78%) | 19 of 42 (45%) |

Most of the fall comes with a change in mix: self-serve went from 10 of 40 clinics to 42 of 60. Assisted retention barely moved. Self-serve dropped 5 points, but the October group is only 10 clinics, where one clinic is 10 points.

This does not show that assisted setup causes retention. Clinics were not assigned at random, and larger clinics may be the ones offered help. The team's next step is to talk to self-serve clinics that stopped, then decide whether to test a change to setup.

## Exercise
1. Write the four definitions for one product behavior: entry, start date, return event and denominator.
2. Build a table with at least three start periods. Mark the cells a cohort has not reached yet as blank.
3. Split it by one segment you chose before looking at the results. Show counts next to every percentage.
4. Write three lines: what differs, what else could explain it, and what you will check next.

## Check yourself
- What would change if your return event counted any visit instead of the task the product is for?
- Which cells in your table are too recent to read?
- Could someone identify a person or organisation from your smallest segment?

## Common mistakes
Comparing an older cohort's week 8 with a newer cohort's week 4. Treating not-yet-observed as lost. Trying many splits and reporting only the one that looks striking. Showing percentages without counts. Reading a segment difference as a cause.

## Go deeper
Read [Cohort exploration](https://support.google.com/analytics/answer/9670133) and compare its three calculation types. Then read the risk assessment section of [Statistical Disclosure Control for tables produced from administrative data](https://analysisfunction.civilservice.gov.uk/policy-store/sdc-for-tables-produced-from-administrative-data/).

## Sources
[S54] [S55]
