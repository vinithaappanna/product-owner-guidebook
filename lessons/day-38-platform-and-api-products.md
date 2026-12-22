# Day 38: Platform and API products

**Level:** Practitioner  **Time:** 55 min  **Output:** a first-integration journey and a change plan

## Learn
For a platform product, the team integrating it is a user in its own right. Write down what they need to do independently, and what their work makes possible for the people using the service. An API can be part of a platform; the product also includes the path to discover it, test it, get help, and keep an integration working.

UK Government Digital Service guidance recommends using research with API users to shape documentation. It calls for a simple example request and response, task-based steps for integration and testing, a reference, and information about versioning, status, and support [S51]. Use it as an example of designing for developers, not as a rule for every platform.

**Author heuristic:** Start with one job and walk it with a developer who did not build the API. Observe where they need a teammate to explain what to do. In the change plan, separate what your team can change on its own from what consumers must test or change. Decide what evidence would make you delay a rollout.

## Example (ClinicFlow)
ClinicFlow is fictional. The platform team offers a read-only message-status API so clinic software teams can show delivery status in the work queue from Day 37. The first integration goal is getting a status for one fictional message and showing the right next step to a scheduler. The API team drafts this journey:

| Step | What the integrator needs | What to observe |
| --- | --- | --- |
| Start | A test environment, a fictional message ID, and instructions for test access | Can an engineer make their first request without a meeting? |
| Handle outcomes | Examples for delivered, undeliverable, and an ID that is not found | Does the queue distinguish a failed delivery from a case where delivery status is unknown? |
| Prepare for changes | A list of supported statuses, a way to try the next version, and a support contact | Can an existing consumer detect a newly introduced status and keep the queue usable? |

The team proposes adding a `delivery_delayed` status. One pilot consumer maps every value other than `delivered` to a failure and would send staff on unnecessary follow-ups. The PO holds the change until the consumer can test it and unknown statuses display as unconfirmed instead of failed. The team measures time from test access to the first correct display, and separately tracks who started but never got there. That keeps fast successful integrations from hiding drop-offs.

## Exercise
1. Name one platform capability, the team integrating it, and the person who ultimately benefits. Write one observable integration goal.
2. Sketch a quickstart with one fictional input, an expected result, and a failure example. Test it with someone who did not write it and note where they need help.
3. Propose one API change and name a consumer assumption it could break. Write a test, a migration owner, and the evidence needed to proceed or delay.
4. Define one adoption measure and one reliability measure. For each, write the unit, denominator if applicable, and where the data comes from.

## Check yourself
- Who can complete the first integration without help, and how would you find out?
- Why would request volume alone miss a problem with new integrations?
- What should happen when an existing consumer receives a status it does not recognize?

## Common mistakes
Calling the endpoint the whole product. Writing reference docs without a first task. Testing successful responses only. Treating a new value as safe without checking consumer assumptions. Measuring successful integrations and overlooking teams that stopped trying.

## Go deeper
Read [Documenting APIs](https://www.gov.uk/guidance/how-to-document-apis). Compare the quickstart and task-based guidance sections, then rewrite an endpoint description as instructions for completing one task.

## Sources
[S51]
