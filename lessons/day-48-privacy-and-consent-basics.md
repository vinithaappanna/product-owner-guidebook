# Day 48: Healthcare: privacy and consent basics

**Level:** Advanced  **Time:** 75 min  **Output:** a one-page data map showing what health data you collect, who sees it, why, and what permission each use rests on

## Learn
This lesson covers the United States. It is a map for asking better questions, not legal advice. State laws and special categories of data can add rules, so confirm your own case with a privacy or legal expert.

**First question: does HIPAA apply?** The HIPAA Privacy Rule applies to health plans, health care clearinghouses and health care providers who send health information electronically for certain standard transactions. These are "covered entities" [S77]. A "business associate" does work for a covered entity that involves identifiable health information, such as claims processing, data analysis or billing, and the Rule requires protections for that information in a business associate agreement [S77]. The information it protects is called protected health information (PHI) [S77].

**"Consent" is not one thing.** A covered entity may use and disclose PHI for its own treatment, payment and health care operations without the individual's authorization. Uses outside those, and outside the other things the Rule permits or requires, need a written authorization in specific terms [S77]. A checkbox in your sign-up flow may not be that. Ask what each use rests on.

**Minimum necessary.** Covered entities generally take reasonable steps to limit use, disclosure and requests to the minimum needed for the purpose. There are exceptions, including disclosures to or requests by a provider for treatment and disclosures to the person the information is about [S78].

**De-identified is a defined term.** HHS describes two methods: Expert Determination, where a qualified expert documents that the risk of identification is very small, and Safe Harbor, which removes a list of identifiers and also requires that the organization has no actual knowledge the rest could identify someone. The list includes names, most geography smaller than a state, and dates tied to a person other than the year, with detailed conditions [S79]. Removing the name column is not enough.

**Apps outside HIPAA.** HHS says that when a person directs their provider to send their information to an app that is neither a covered entity nor a business associate, that information is no longer protected by the HIPAA Rules once the app has it [S80]. That does not mean no rules. The FTC's Health Breach Notification Rule requires vendors of personal health records and related companies not covered by HIPAA to give notice of a breach, and its 2024 amendments say a breach includes unauthorized disclosures as well as data security breaches [S81]. The notices to individuals are due without unreasonable delay and no later than 60 calendar days after discovery, with a law enforcement exception [S82]. Whether your product is covered is a question for your expert.

**Author heuristics:** (1) Write down every place health data goes, including analytics, error logs, support tools and AI services. (2) Give each flow a purpose and the permission it rests on. "Unknown" is a valid first entry and a task for someone. (3) Collect the field only when you can name the decision it supports. (4) Ask before adding any tracker or new vendor. (5) Use made-up records for demos and tests.

## Example (ClinicFlow)
ClinicFlow is fictional. The team wants to send appointment reminders and also see why patients miss visits. The product owner draws the flows first:

| Flow | Data | Goes to | Purpose | Open question |
| --- | --- | --- | --- | --- |
| Text reminder | First name, phone, time | Messaging vendor | Get the patient to the visit | Is there a business associate agreement? |
| Missed visit report | Visit type, date, reason | Clinic manager | Reduce missed visits | Does the manager need names? |
| Product analytics | Screen events | Analytics vendor | Find confusing steps | Can any event reveal a condition? |
| Partner offer | Contact details | Outside company | Marketing | What authorization would this need? |

The reminder drops the visit type from the message. The report starts with counts, not names. The partner offer is parked until an expert answers. The team has not proved anything is compliant. It now knows what to ask.

## Exercise
1. List every field your product collects that could relate to health, care or payment for care.
2. Draw where each one goes, including vendors and logs.
3. Write the purpose and the permission for each flow. Mark the unknown ones.
4. Find one field or recipient you can remove, and say what you would lose.
5. Take your three most important open questions to a privacy or legal expert, with the map.

## Check yourself
- Is your organization a covered entity, a business associate, neither, or do you not know?
- Which uses rest on treatment, payment or operations, which on an authorization, and which on nothing you can name?
- If a sample export leaked, could someone pick out a person from it?

## Common mistakes
Saying "we are HIPAA compliant" because a vendor is. Treating one sign-up checkbox as permission for everything. Calling data anonymous after deleting names. Assuming an app outside HIPAA has no duties. Copying real patient records into a test system.

## Go deeper
Read the [HHS Privacy Rule summary](https://www.hhs.gov/hipaa/for-professionals/privacy/laws-regulations/index.html) and the [HHS de-identification guidance](https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html).

## Sources
[S77] [S78] [S79] [S80] [S81] [S82]
