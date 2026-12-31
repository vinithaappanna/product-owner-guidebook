# Day 47: Healthcare: prior authorization and denials

**Level:** Advanced  **Time:** 75 min  **Output:** a status list for an authorization request and a denial, with the owner, next action and date for each

## Learn
This lesson covers the United States. Rules differ by payer, plan type, state and contract, so confirm anything that affects your product with a compliance or billing expert.

Preauthorization, also called prior authorization, prior approval or precertification, is a plan's decision that a service, treatment, drug or piece of equipment is medically necessary. A plan may require it before you get certain services, except in an emergency. It is not a promise that the plan will cover the cost [S72].

That last point matters for your wording. "Approved" on your screen can read as "paid for". It does not mean that.

**Denials and appeals.** HealthCare.gov describes two ways to appeal: an internal appeal, where the insurer reviews its own decision, and an external review by an independent third party [S73]. For the plans that page covers [S74]:

- The insurer explains a denial in writing: within 15 days for a prior authorization request, 30 days for care already received and 72 hours for urgent cases.
- The internal appeal must be filed within 180 days of the denial notice.
- The internal appeal is completed within 30 days for care not yet received and 60 days for care already received.

External review is requested within 4 months of the final denial notice. A standard review is decided within 45 days and an expedited one within 72 hours or less [S75]. These pages do not describe every plan. Medicare and Medicaid have their own processes, so ask which rules apply before you show a deadline.

**A rule that changes the work.** CMS finalized a rule in January 2024 (CMS-0057-F) for certain payers, including Medicare Advantage, Medicaid and CHIP programs and plans, and marketplace plan issuers on the federal exchanges. It does not describe all insurers, and its prior authorization provisions leave out drugs. According to the CMS fact sheet [S76]:

- From 2026, impacted payers give a specific reason for a denied prior authorization.
- From 2026, decisions are due within 72 hours for urgent requests and 7 calendar days for standard ones. Marketplace issuers on the federal exchanges are excluded from these time limits.
- Prior authorization APIs, which can say what documentation is needed and whether a request is approved, denied or needs more information, are generally due from January 1, 2027, with dates that vary by payer type.

Rules can be changed after a fact sheet is published. Check the current text with your compliance expert.

**Author heuristics:** (1) Show the difference between "not needed", "needed and not sent", "waiting", "approved", "denied" and "more information requested". (2) Store the payer's reason as received and add plain words next to it. (3) Give every open item one owner and one date. (4) Calculate a deadline only from a rule someone has confirmed for that plan, and show where it came from. (5) An authorization and a claim are different records, so do not merge their statuses.

## Example (ClinicFlow)
ClinicFlow is fictional. A clinic keeps authorization requests in a spreadsheet and misses follow-ups. The team defines the statuses first:

| Status | Owner | Next action | Watch out for |
| --- | --- | --- | --- |
| Check if needed | Front desk | Ask the plan for this service | Assuming last year's answer still holds |
| Needed, not sent | Nurse | Send with the documents | Booking the visit as if approved |
| Waiting | Coordinator | Follow up on the date set | No date set at all |
| More information requested | Nurse | Send what was asked | Request sits in a shared inbox |
| Approved | Coordinator | Record what is covered and until when | Patient reads it as "free" |
| Denied | Clinician | Read the reason and decide: resend, appeal or change the plan | Appeal window passes |

The first release has no automatic deadline. It shows the date a person entered and a note on who confirmed the rule. That is less impressive and safer than a countdown built on the wrong plan type.

## Exercise
1. Pick one service that could need authorization. Write the statuses from first check to final answer.
2. Give each status an owner, a next action and a follow-up date rule.
3. Write the message a patient sees for "waiting", "approved" and "denied". Remove any promise about cost.
4. List which plan types your users have, and what you must confirm about deadlines for each.
5. Choose one measure, such as requests with no follow-up date, and say how you would count it.

## Check yourself
- Why is an approval not a promise of payment?
- Which of your deadlines come from a confirmed rule, and which are guesses?
- Can a front-desk worker tell what to do next from the status alone?

## Common mistakes
Showing "approved" as "covered". Using one deadline for every plan. Replacing the payer's denial reason with your own summary. Treating a request for more information as a denial. Testing with real patient records.

## Go deeper
Read [Internal appeals](https://www.healthcare.gov/appeal-insurance-company-decision/internal-appeals/) and the [CMS-0057-F fact sheet](https://www.cms.gov/newsroom/fact-sheets/cms-interoperability-and-prior-authorization-final-rule-cms-0057-f).

## Sources
[S72] [S73] [S74] [S75] [S76]
