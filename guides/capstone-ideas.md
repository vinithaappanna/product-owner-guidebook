# Capstone project ideas

Each capstone is a full practice product. Use synthetic or public data only, with no personal or patient data and no real credentials. Pick one and deliver the Day 15 pack, then repeat with a harder one.

| # | Product | Domain | Core challenge | Data to simulate | Stretch |
|---|---|---|---|---|---|
| 1 | **ClinicFlow** appointment reminders (the running example) | Healthcare ops | Cut no-shows without annoying patients | Event log (provided in `data/`) | Texting consent rules, multilingual templates |
| 2 | **Claims status tracker** for providers | Health insurance | Reduce "where is my claim?" calls | Synthetic claim statuses and call reasons | Work queue for denied claims |
| 3 | **Prior authorization checker** | Health insurance | Show which services need prior auth before scheduling | Rules table of service codes | Turnaround-time SLA dashboard |
| 4 | **Medication refill assistant** | Healthcare | Fewer lapses in refills | Refill dates, pickup events | Safety review: what must stay human |
| 5 | **Small-business invoice chaser** | Fintech | Get paid faster | Invoices, due dates, payment events | Late-fee policy trade-offs |
| 6 | **Budgeting nudges** | Consumer finance | Help users stay under category limits | Synthetic transactions | Guardrails: no advice that needs a license |
| 7 | **Fraud alert triage queue** | Banking | Reduce analyst time per alert | Synthetic alerts with labels | Precision/recall trade-off for the PO |
| 8 | **Loan application status page** | Lending | Fewer abandoned applications | Funnel events by step | Fair-lending review questions |
| 9 | **Internal request intake** | Any company | Replace email with a triaged queue | Ticket data | SLA and OKRs |
| 10 | **Learning platform streaks** | Education | Improve week-4 retention | Lesson completion events | A/B test design with sample size reasoning |

## What "done" looks like for any capstone
1. Brief (1 page) with Product Goal [S5], users, non-goals.
2. Five interviews planned (script) and, if you can find peers, real notes.
3. Story map [S8] with a first release slice [S22].
4. 10 to 15 INVEST stories [S6] that pass `pogs.stories` with acceptance criteria.
5. RICE-ranked backlog [S10] with sources for reach.
6. A metrics plan using HEART [S16] and one North Star candidate [S14].
7. OKRs [S15] for one quarter.
8. A dashboard built from synthetic events (Day 11 code).
9. A risk table across the four risk types [S19].
10. A 5-minute readout and a decision log.

## Judging your own work
- Can a stranger tell what you decided not to build?
- Does every number say where it came from, or say "assumed"?
- Would the plan change if the key metric came back flat?
