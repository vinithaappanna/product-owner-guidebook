# Day 21: Technical fluency: APIs and data models

**Level:** Practitioner  **Time:** 75 min  **Output:** a one-page API and data model sketch for one ClinicFlow feature, with the questions you will take to engineering

## Learn
You do not need to design APIs. You need enough vocabulary to ask good questions and to notice when an answer does not fit the requirement. Two ideas cover most conversations: what the system stores (the data model) and how other software asks it to change or read that data (the API).

**Data model.** List the things your product keeps records about (entities), what each record holds (fields), and how they connect (relationships). An author heuristic: write each entity as a noun, each relationship as a sentence ("one patient has many appointments; an appointment has zero or more reminders"), and each field with an example value. If a requirement cannot be phrased as a change to one of these sentences, it is probably missing a piece of the model.

**API.** An HTTP API lets one program ask another to read or change a resource. HTTP defines request methods that say what the request is for, and each has its own meaning [S29]. The ones you will hear most:
- `GET` requests a representation of a resource and should only retrieve data [S29].
- `POST` submits an entity to a resource, often causing a change in state or side effects on the server [S29].
- `PUT` replaces the current representations of the target resource with the request content [S29].
- `PATCH` applies a partial modification, and `DELETE` deletes the resource [S29].

The same page classifies methods as safe, idempotent or cacheable. `GET` and `PUT` are idempotent, `POST` and `PATCH` are not [S29]. Idempotent means that sending the same request twice leaves the server in the same state as sending it once. This matters because a client that times out cannot tell whether the server saw the request, so it often sends it again.

**Responses.** Status codes are grouped in classes: `200` to `299` successful, `400` to `499` client error, `500` to `599` server error [S30]. Individual codes include `201 Created` and `404 Not Found` [S30]. For a product owner the class is the useful part: a 4xx means the request was wrong or refused and the user may be able to fix it; a 5xx means the server failed and the team needs to look. An author heuristic: ask what the user sees for each class, because "something went wrong" for both is rarely the right design.

Questions to bring to engineering (author heuristics, not a standard): What are the entities and who owns each one? Which requests can be retried safely? What happens to a record when the request fails halfway? Which errors will users see and what will the message say? Is a field required, optional or derived?

Run `retry` below to see idempotency as numbers. This is a teaching toy, not a real API. Real APIs are described in their own documentation, which your engineers can show you.

## Example (ClinicFlow)
ClinicFlow sends a text reminder for each appointment. The model: a patient has many appointments; an appointment has zero or more reminders; a reminder has a channel (sms or email), a send time and a status.

A phone network hiccup makes the reminder service time out, so the scheduler sends the request again:

```bash
PYTHONPATH=src python -m pogs.cli retry post 2
PYTHONPATH=src python -m pogs.cli retry put 2
```

With `post`, three requests create three reminder records, so the patient may get three texts. With `put` to an id the client chose (patient, appointment and channel together), three requests leave one record. The model decides which design is possible: if a reminder has no natural key that identifies "this patient, this appointment, this channel", the client cannot pick an id and you must ask engineering how else duplicates are prevented.

The requirement "never text a patient twice for the same appointment" is a statement about retries and keys, not only about the scheduler.

## Exercise
1. Run both `retry` commands with 0, 1 and 5 retries. Write down the record counts and one sentence on what a retry means for the patient.
2. Draw the ClinicFlow model above with its fields and example values. Add one entity the reminder feature needs that is not listed (for example a cancellation or an opt-out) and say how it connects.
3. Pick another ClinicFlow action (cancel an appointment, update a phone number). Name the method you would expect, say whether repeating it is safe, and what the user sees on a 4xx and on a 5xx.
4. Write five questions for engineering from the list in Learn, rewritten for your chosen action.
5. Add a test for `simulate_retry` with a case you can compute by hand.

## Check yourself
- Why can a client not simply "not retry" after a timeout?
- Which of `GET`, `POST`, `PUT` is a poor fit for "create a record, and repeats must not duplicate it" without extra design, and why?
- What is the product difference between a 4xx and a 5xx response?

## Common mistakes
Specifying screens without the entities behind them. Assuming every action can be repeated safely. Treating all errors as one error message. Asking engineers to "just add a field" without saying who fills it and what happens to old records. Taking a toy example as a description of your real API.

## Go deeper
[HTTP request methods, MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods) and [HTTP response status codes, MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status). Ask your engineers for the real API documentation of one feature you own and find its entities and retry behaviour.

## Sources
[S29] [S30]
