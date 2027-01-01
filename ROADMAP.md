# Roadmap: Days 16 and beyond

One new lesson is added every day from 2026-11-30. The queue below is the plan. It can change as the
guide learns what readers need. Each new lesson must pass `scripts/check_curriculum.py`, cite only
sources listed in `SOURCES.md` (add and read a source first), and keep the Day 1 to 15 structure.
Lessons that make claims about law, regulation, pricing or statistics must cite a primary source or say
plainly that the reader must confirm with an expert.

## Track A: Craft (Days 16 to 30)
16 Writing a one-page product brief (done 2026-11-30) | 17 SQL for product questions (done 2026-12-01) | 18 Instrumentation and event naming (done 2026-12-02) | 19 A/B test basics and common errors (done 2026-12-03) | 20 Experiment design and sample size (done 2026-12-04) | 21 Technical fluency: APIs and data models (done 2026-12-05) | 22 Working with engineering: estimates and trade-offs (done 2026-12-06) | 23 Roadmaps: now, next, later (done 2026-12-07) | 24 Technical debt and quality (done 2026-12-08) | 25 Accessibility basics (done 2026-12-09) | 26 Privacy by design for product owners (done 2026-12-10) | 27 Security and risk conversations (done 2026-12-11) | 28 Retrospectives that change something (done 2026-12-12) | 29 Handling conflicting stakeholders (done 2026-12-13) | 30 Month-one review and portfolio check (done 2026-12-14)

## Track B: Strategy (Days 31 to 45)
31 Product strategy and choices (done 2026-12-15) | 32 Competitive analysis without copying (done 2026-12-16) | 33 Unit economics for POs (done 2026-12-17) | 34 Pricing and packaging basics (done 2026-12-18) | 35 Go-to-market and launches (done 2026-12-19) | 36 Customer support as a research source (done 2026-12-20) | 37 Build, buy or partner (done 2026-12-21) | 38 Platform and API products (done 2026-12-22) | 39 Metrics trees and diagnostic analysis (done 2026-12-23) | 40 Cohort analysis and segmentation (done 2026-12-24) | 41 Forecasting and planning under uncertainty (done 2026-12-25) | 42 Writing a strategy memo (done 2026-12-26) | 43 Presenting to executives (done 2026-12-27) | 44 Saying no (done 2026-12-28) | 45 Strategy case study (done 2026-12-29)

## Track C: Domains and advanced topics (Days 46 to 60)
46 Healthcare: how a claim moves from visit to payment (done 2026-12-30) | 47 Healthcare: prior authorization and denials (done 2026-12-31) | 48 Healthcare: privacy and consent basics (done 2027-01-01) | 49 Fintech: payments and ledgers | 50 Fintech: fraud, risk and false positives | 51 Lending and fair-treatment questions | 52 Regulated products and change control | 53 AI products: evaluation, failure modes, human oversight | 54 Data products and quality | 55 Managing multiple teams | 56 Leading without authority | 57 Coaching other product owners | 58 Interview preparation | 59 Portfolio review | 60 Your 90-day plan in a new role

After Day 60 the guide moves to a rotating set of case studies and deep dives, still one per day.

## Backlog of repo improvements
Add a lesson index page with progress tracking | translate to other languages | a printable workbook | more capstone datasets (claims, payments) | reader-submitted corrections via issues.

## Daily update routine (for maintainers)
1. Take the next number in the queue. Read primary sources and add them to `SOURCES.md` with IDs.
2. Write the lesson from the template of Day 6 (all required sections, a worked example, three or more exercise steps, three or more self-checks).
3. Add code or data only when it teaches something, with tests.
4. Update the table in `README.md` and mark the lesson done here.
5. `PYTHONPATH=src python -m pytest -q`, then `scripts/safe_commit.sh "Day N: title"`, push, check CI.
