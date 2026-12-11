# Day 27: Security and risk conversations

**Level:** Practitioner  **Time:** 55 min  **Output:** one ClinicFlow risk record with a release decision, evidence, an owner and a review trigger

## Learn
A security conversation should end with a decision someone can revisit. "Security is reviewing it" does not tell the team whether to ship, what would make shipping acceptable, or who can decide. The NIST Cybersecurity Framework 2.0 enterprise risk guide describes a cybersecurity risk register as a place to record risks, their impact on business objectives and the responses taken or planned. It also calls for sharing what risk remains after treatment, along with evidence that supports ongoing assessment [S39].

**Choose a response.** NIST names four responses to negative risks: mitigate, accept, avoid and transfer [S39]. In product terms, you might reduce risk with a control, accept a specific remaining risk through the person authorized to do so, leave the risky feature out, or shift a defined part of the risk to another party. If someone proposes a transfer, ask what is transferred and what stays with your team. Do not assume a vendor contract answers that question. Confirm legal or contractual obligations with your legal or compliance contact.

**Separate the control from the evidence.** In a release note, "permissions added" is a description of work. "The release candidate grants access only to the designated role in the test environment, with tests for both allowed and denied roles" is evidence about a specific build. Ask what the evidence covers and what it leaves open. CISA and its partners call on software manufacturers to own customer security outcomes, be transparent and accountable, and make security a leadership responsibility [S40].

**Author heuristic:** Use this sentence to start: "If [event or condition], then [person or service] could [experience harm]. We propose [response]. Before [release decision], we need [evidence] from [owner]. The remaining risk is [specific gap], and [authorized decision-maker] will revisit it when [trigger]." Mark unverified assumptions as unverified. The template is a teaching aid, not a required NIST format.

## Example (ClinicFlow)
ClinicFlow wants to let clinic managers export appointment lists. The first proposal lets every staff role export. Product and security agree that staff who schedule visits need the on-screen list, but not the export. They write this decision record for a fictional pilot:

- **Risk:** A staff role without a reporting need could export appointment details for people outside its assigned clinic. That would expose information outside the intended audience.
- **Response:** Mitigate. Limit the pilot to designated clinic managers, scope each export to their clinic, and include only fields needed for the report. If the team cannot verify those controls, keep exports out of the pilot.
- **Release evidence:** With synthetic data, engineering shows that a designated manager can export for their assigned clinic, an ordinary staff account cannot export, and a manager cannot export another clinic's records. Security reviews the results for the release candidate.
- **Residual risk:** An authorized manager can still retain a copy locally. The product owner records the decision; the designated risk owner decides whether the remaining risk fits the pilot's approved limits. Revisit before expanding to more clinics or allowing new fields. The limited pilot is a fictional choice, not a policy recommendation.

## Exercise
1. Pick a ClinicFlow feature such as appointment exports or changes to staff roles. Name the person who needs it and what they need to do.
2. Write one risk as an event and a consequence. Mark one uncertainty you would take to engineering or security.
3. Compare two responses. Explain what each would change for the user and what risk would remain.
4. Pick a response and write two checks using synthetic data: one for expected behavior and one for something the product must prevent.
5. Name who produces the evidence, who decides on remaining risk, and what would reopen the decision.

## Check yourself
- How is a proposed control different from evidence that it works in the release candidate?
- What remains after the ClinicFlow export is limited to designated managers?
- Who can accept remaining risk? How would you find out if you do not know?

## Common mistakes
Writing "security risk" without naming who could be harmed or how. Treating an unchecked assumption as evidence. Marking risk accepted without a decision-maker. Carrying a pilot decision into a wider release without review.

## Go deeper
Read the risk-treatment section of the [NIST enterprise risk management quick-start guide](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1303.pdf). Compare your example with the way the guide records responses and residual risk.

## Sources
[S39] [S40]
