# Day 46: Healthcare: how a claim moves from visit to payment

**Level:** Advanced  **Time:** 75 min  **Output:** a one-page map of a claim's steps, who acts at each one and what can go wrong

## Learn
This lesson covers the United States. Rules differ by payer, state and contract, so confirm anything that affects your product with a billing or compliance expert.

A claim is a request for payment that you or your provider sends to your health insurer when you get items or services you think are covered [S66].

A simple path is: check coverage, get approval if the service needs it, give the care, send the claim, check it, decide it, pay it and tell the patient. HHS has adopted standard electronic formats for several of these exchanges under HIPAA [S67]:

| Exchange | Standard |
| --- | --- |
| Eligibility and benefit check | X12 270/271 |
| Prior authorization and referrals | X12 278 |
| Claim | X12 837 |
| Claim status question and answer | X12 276/277 |
| Payment and remittance advice | X12 835 |

Pharmacy claims use different standards [S67].

**Rejected is not the same as denied.** For Medicare claims sent electronically, CMS describes layers of checks. Failing the first basic check rejects the whole batch for correction. Failing the next level rejects only the claims with errors. Claims that get through are checked against coverage and payment policy, where a claim can be rejected for correction or denied [S68]. Other payers may run their checks differently.

**The answer comes back in two views.** The provider gets a remittance advice that reports each adjustment and its reason. Group codes show who is responsible for an unpaid amount: for example, CO (contractual obligation) points to the provider and PR (patient responsibility) to the patient [S69]. The patient may get an explanation of benefits (EOB), which is not a bill. It can show the provider's charges, the allowed charges, what the insurer paid, what the patient owes and remark codes [S70].

**Charged, allowed and paid are different numbers.** HealthCare.gov defines the allowed amount as the most a plan will pay for a covered service, also called the negotiated rate. It says a preferred provider may not bill you for the difference between its charge and that amount, while another provider may [S71]. Balance billing has further legal limits that depend on the situation, so do not build a rule from this sentence alone.

**Author heuristics:** (1) Give every step a status a user can understand. (2) Keep "we could not read it" apart from "we will not pay it", since the next action differs. (3) Store the reason code as received, and write the plain words next to it. (4) Never label a number "you owe" unless the source says so. (5) Claims data contains health information, so involve your privacy expert before using real records.

## Example (ClinicFlow)
ClinicFlow is fictional, and so are these amounts. A clinic wants a screen that answers "Where is my claim?"

| Step | What the clinic sees | What can go wrong |
| --- | --- | --- |
| Coverage check | Plan active, or not confirmed | Old member ID |
| Claim sent | Waiting for acknowledgement | Nothing came back |
| Rejected | Fix and resend, with the error | Treated as a denial and appealed instead of corrected |
| Denied | Reason shown, review next step | Deadline missed |
| Paid | Charged 200, allowed 140, insurer paid 112, patient responsibility 28 | Screen shows 60 as owed by the patient |

The last row matters. The 60 between charged and allowed is not automatically the patient's bill. The team shows what the payer's response says and nothing it has to guess.

The team starts with two statuses it can support, rejected and denied, and a link to the raw response. It adds "paid" after a billing expert checks how the amounts are read.

## Exercise
1. Pick a visit type. List the eight steps from coverage check to telling the patient, and who acts at each.
2. Mark which steps have a standard from the table.
3. For three steps, write what can go wrong and what the user should do next.
4. Write the labels for rejected and denied so a new front-desk worker would act correctly.
5. List two facts you would confirm with a billing or compliance expert before building.

## Check yourself
- Can you explain rejected and denied in one sentence each?
- Where does each amount on your screen come from?
- Which of your claims about the process apply only to Medicare?

## Common mistakes
Treating every failure as a denial. Showing the billed charge as the price. Assuming Medicare's process is every payer's process. Inventing a status the data cannot support. Testing with real patient records.

## Go deeper
Read [Electronic Health Care Claims](https://www.cms.gov/medicare/coding-billing/electronic-billing/electronic-healthcare-claims) and [How to read a health insurance explanation of benefits](https://www.cms.gov/initiatives/your-patient-rights/medical-bill-rights/get-help/guides-resources/read-explanation-benefits).

## Sources
[S66] [S67] [S68] [S69] [S70] [S71]
