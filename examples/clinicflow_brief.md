# Product brief: ClinicFlow reply-to-confirm

**Owner:** Product Owner  **Date:** 2026-11-30  **Status:** draft

## Problem
Front-desk coordinators at small clinics phone patients to confirm visits, about 12 hours a week each, and 18% of visits are still no-shows. Evidence: five coordinator interviews (all figures in this example are fictional).

## Product Goal
Cut no-shows from 18% to 12% across pilot clinics within one quarter.

## Users and jobs
| User | Job they are trying to get done | Today's workaround |
|---|---|---|
| Front-desk coordinator | Know who is coming tomorrow without calling everyone | Phone calls and a paper list |
| Patient | Confirm or move a visit in seconds | Calling back during office hours |

## Success metrics
North Star candidate: confirmed visits per clinic per week. Inputs: reminder reply rate, reschedule rate. Guardrails (must not get worse): opt-out rate, complaint count.

## Scope
**In first release:** SMS reminder 48 hours before a visit, reply YES to confirm, reply NO to release the slot.
**Not now:** voice calls (cost and consent rules need review), multi-language replies (need volume data first).

## Risks (value, usability, feasibility, business viability)
| Risk type | What could go wrong | How we will find out | Owner |
|---|---|---|---|
| Value | Patients ignore texts | Two-week pilot, reply rate | Product Owner |
| Business viability | Messaging consent rules differ by region | Ask a compliance expert before launch | Product Owner |

## Open questions
- What reply rate counts as good enough to expand?
