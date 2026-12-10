# Day 26: Privacy by design for product owners

**Level:** Practitioner  **Time:** 60 min  **Output:** a one-page privacy check for one ClinicFlow feature: what personal data it needs, for what purpose, how long it is kept, who can see it, and who to confirm with

## Learn
Privacy by design means you think about personal data when you design a product, not after it ships. The UK data protection regulator, the ICO, describes it as considering privacy and data protection issues of any system, service, product or process at the design phase and throughout its lifecycle [S37]. For a product owner this becomes questions you ask in refinement and lines you write into stories.

**What the law text says (UK GDPR and EU GDPR share this wording for Article 25).** The controller must put in place appropriate technical and organisational measures, taking into account the state of the art, the cost of implementation, the nature, scope, context and purposes of the processing, and the risks to people's rights and freedoms [S38]. By default, only personal data that is necessary for each specific purpose should be processed, and that applies to the amount of data collected, the extent of its processing, the period of its storage and its accessibility [S38]. The ICO turns this into four things to ask of a feature: what you collect, how far you use it, how long you keep it, and who can get to it [S37].

**Default does not mean everything off.** The ICO says data protection by default does not necessarily require you to switch everything off. It means deciding what is appropriate based on your circumstances and the risks to people [S37]. The ICO also says defaults should offer strong privacy protections [S37].

**What the ICO suggests in practice.** Map what personal information you will use, for what purpose, and the risks. Keep a data map. Ask, in a regular review, whether any change that needs new personal information is necessary. Explore anonymising or pseudonymising. Delete information that is no longer needed, for example with a retention schedule. Limit access by role and have a process to give or remove access when staff change roles. Give people choices in plain language, and avoid design that nudges people toward a choice [S37]. The ICO also says that if your use of personal information is likely to result in a high risk to people, you must complete a data protection impact assessment (DPIA) [S37].

**Who is responsible.** The ICO says the controller, the organisation that decides how and why personal information is used, is responsible for design and default. Processors do not carry the duty directly, but the controller must only use processors that give sufficient guarantees [S37].

Author heuristics, not part of the sources: (1) Add a "personal data" line to every story that touches a user, a patient or a payment: which fields, why each is needed, how long it is kept. (2) If you cannot say why a field is needed, drop it from the first release. (3) Ask engineering for the retention rule before you ask for the feature. (4) Write the default setting into the acceptance criteria. (5) Keep one named person who confirms privacy questions.

**Law and sector rules.** This lesson quotes the general UK and EU GDPR design rule and the ICO's guidance. It does not say which law applies to your product. That depends on where your users are, your sector and your role. Health data usually has extra rules. Confirm with your privacy, legal or compliance contact before you state any legal obligation. Note also that the ICO has said its guidance is under review after a 2025 law change [S37], so check the current version.

## Example (ClinicFlow)
The team wants a feature that texts appointment reminders. The first draft collects date of birth, home address and a free-text "reason for visit" so the message can feel personal. You ask the purpose of each field. Reminders need a phone number, an appointment time and a clinic name. Date of birth, home address and the reason for visit are not needed for that purpose, so by the default rule they are out of the first release [S38]. You write three acceptance criteria: "The reminder uses only phone number, appointment time and clinic name. Message text does not include the reason for visit. Phone numbers are deleted 30 days after the appointment, unless the legal or compliance contact confirms a different period." The 30 days is a placeholder for the team to confirm, not a rule from the sources. You also add: "Reminders are on only for patients who chose them, and the choice is easy to change" [S37]. A reminder text can be read by anyone holding the phone, which is one more reason to keep the content small. You ask the compliance contact whether a DPIA is needed [S37].

## Exercise
1. Pick one ClinicFlow feature that handles personal data, for example reminders, a patient portal login or a no-show report.
2. List every personal data field it would use, and write the specific purpose of each in one line.
3. Cross out each field you cannot justify for the first release.
4. For the fields left, write who can see them, how long they are kept and what the default setting is.
5. Write three acceptance criteria from steps 2 to 4.
6. Write one line naming who confirms legal or compliance questions, and one question for them, such as whether a DPIA is needed.

## Check yourself
- What four things does the by-default rule apply to?
- Does "by default" mean every feature starts switched off? What does the ICO say?
- Who is responsible for design and default, the controller or the processor?

## Common mistakes
Collecting a field "in case we need it". Adding privacy review after the design is done. Writing a retention period nobody confirmed. Presenting a consent choice in biased wording. Stating a legal obligation without confirming it.

## Go deeper
[Data protection by design and by default, ICO](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/data-protection-by-design-and-by-default). Take the feature you chose and ask your team what the actual retention rule is today.

## Sources
[S37] [S38]
