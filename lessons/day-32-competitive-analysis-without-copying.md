# Day 32: Competitive analysis without copying

**Level:** Practitioner  **Time:** 55 min  **Output:** a comparison of three alternatives and a decision about what to test, defer or rule out

## Learn
Start with a user's task, not a competitor's feature list. If the task is changing an appointment already booked with a clinic, a direct rival might manage bookings. A phone call or a message to the clinic might solve the same task without a rival product. Write down what the user could do instead, including staying with the current process.

The U.S. Small Business Administration recommends identifying competitors by product or service and market segment. Its guidance includes indirect competitors and barriers to entry. It also distinguishes research using existing sources from research that goes directly to consumers to understand their choices [S45]. If a public demo shows a button, that tells you the button exists in the demo. It does not tell you who can use it, what happens after clicking it, or why users choose that product.

**Author heuristic:** For each alternative, record three things separately: what you observed (with date, source and scope); what you think it means for the user; and what you still need to test. When you cannot verify behavior, write "unknown" rather than "missing." Use the same task and starting conditions across alternatives. Do not convert the comparison into a score unless the weights reflect a choice you can explain.

## Example (ClinicFlow)
ClinicFlow and all evidence in this example are fictional. The user has an existing appointment, needs to move it after work hours, and wants to know whether the new time is confirmed. The team compares the following alternatives:

| Alternative | Observation in the exercise | Interpretation to test | Still unknown |
| --- | --- | --- | --- |
| Rival booking app | Public demo lists a "Change appointment" button | It may let the patient start a change without calling | Who is eligible and when the change is confirmed |
| Call the clinic | Sample after-hours recording asks the caller to leave a message | Speaking to staff may help with exceptions during staffed hours | How quickly a callback arrives and what the caller hears then |
| Send a portal message | Sample portal acknowledges receipt of the request | The acknowledgment may help users know the request was received | Whether users mistake receipt for confirmation |

The team does not copy the rival's button label or add a messaging inbox. It runs a mock appointment-change task with a booking where one alternate slot is permitted and another booking where no self-service option is permitted. It asks participants to state whether the booking changed and what they would do next. If people mistake the request receipt for confirmation, the team revises the status copy before expanding the flow. If staff-only cases dominate in the clinics it serves, it revisits the target group or the handoff before promising self-service.

## Exercise
1. Pick one user, a task and a starting constraint. Write what would count as success from the user's point of view.
2. Pick three alternatives, including the status quo or manual process. For each, save one fictional or publicly observable example and note its date and scope. Use no private or patient data.
3. Write one interpretation and one unknown per alternative. Check that your observations alone do not claim popularity or effectiveness.
4. Pick one test or a decision to defer. Name the evidence that would change your decision.

## Check yourself
- Why is leaving a voicemail an alternative even though it is not a competing app?
- What is known from the rival's public demo, and what would you still need to verify?
- How would the team test whether "request received" is being mistaken for "booking confirmed"?

## Common mistakes
Comparing two products from different market segments without saying so. Treating a feature you cannot see as absent. Comparing a public demo to a full production workflow as if both were equally known. Copying a screen without asking which user problem it solves.

## Go deeper
Read the [market research and competitive analysis section of the SBA's planning guide](https://www.sba.gov/counseling/plan-your-business/). Revisit your comparison and add one indirect alternative you missed. Use a short task-based interview to check how people choose between the alternatives instead of asking which feature they want copied.

## Sources
[S45]
