# Day 10: Prioritization with RICE, MoSCoW and Kano

**Level:** Practitioner  **Time:** 90 min  **Output:** a ranked backlog with written reasoning and a list of what you will test first

## Learn
Prioritization should happen regularly, for example weekly for the sprint backlog or quarterly for the roadmap, and rest on performance analysis, user research and stakeholder input [S12].

**RICE** scores ideas as (Reach x Impact x Confidence) / Effort [S10]. In Intercom's version, reach is people or events per time period, taken from real measurements where possible. Impact uses a scale of 3, 2, 1, 0.5, 0.25. Confidence is 100%, 80% or 50%. Effort is in person-months, in whole numbers, with 0.5 as the minimum [S10]. Confidence is the honest brake: it discounts ideas you only believe in.

**MoSCoW** sorts items into Must have, Should have, Could have and Won't have, and helps a team build consensus [S12]. It answers "what is in this release," where RICE answers "what first."

**Kano** classifies requirements by how they affect satisfaction: must-be (absence hurts, presence is expected), one-dimensional (more is better) and attractive (delights when present, not missed when absent) [S13]. Use it to explain why fixing basics beats adding delight.

Scores start a conversation. They do not make the decision. Check the top three: if one has low confidence, run a cheap test before you build.

## Example (ClinicFlow)
```bash
PYTHONPATH=src python -m pogs.cli rice data/clinicflow_backlog.csv
```
CF-10 (consent and opt-out handling for texts) ranks first because reach and impact are high and effort is low. In Kano terms it is must-be: nobody praises it, everyone is hurt without it. The tool also warns when a top-3 item rests on low confidence. It stays quiet on this sample (CF-03 ranks sixth), so try changing CF-03 reach to 10000 and see the warning.

## Exercise
1. Run the command above. Argue with at least two ranks. Change an input only if you can name the evidence.
2. Make your own `templates/backlog.csv` for your product, with a source note for each reach number.
3. Tag each item Must/Should/Could/Won't and Kano type. Where do RICE and Kano disagree?
4. Write the three-sentence rationale you would give a stakeholder whose item ranked low.

## Check yourself
- Where did your reach numbers come from?
- Which item would you build even though RICE ranks it low? Why is that okay or not okay?
- What would change the top rank?

## Common mistakes
Gaming the inputs to get the answer you want. Mixing reach periods. Using RICE across unlike work (security, compliance) without a separate track. Everything is a Must.

## Go deeper
[Intercom's RICE article](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers). [GOV.UK: deciding on priorities](https://www.gov.uk/service-manual/agile-delivery/deciding-on-priorities).

## Sources
[S10] [S12] [S13]
