# Sources

Every external framework claim in a lesson carries a source ID like [S1]. Each source below was opened
and read on 2026-11-29. "Supports" says what this guide relies on it for. If a claim is a teaching
heuristic of this guide, the lesson says so. `scripts/check_curriculum.py` fails the build when a
lesson cites an ID that is not listed here.

| ID | Source | Supports |
|---|---|---|
| S1 | [The Scrum Guide (2020)](https://scrumguides.org/scrum-guide.html) | The Product Owner is accountable for maximizing the value of the product and for effective Product Backlog management. The Product Owner is one person, not a committee, who may represent many stakeholders. A Scrum Team has one Scrum Master, one Product Owner and Developers, focused on one Product Goal. Sprints inspect and adapt progress toward the Product Goal at least monthly. |
| S2 | [Principles behind the Agile Manifesto](https://agilemanifesto.org/principles) | Highest priority is satisfying the customer through early, continuous delivery of valuable software; welcome changing requirements; deliver working software frequently. |
| S3 | [The Mom Test, Rob Fitzpatrick](https://www.momtestbook.com/) | A short book about how to talk to customers and learn whether an idea is good when people are being polite. The guide points to it as further reading. The interview rules in Day 3 are this guide's own teaching advice. |
| S4 | [Jobs to Be Done, Christensen Institute](https://www.christenseninstitute.org/theory/jobs-to-be-done/) | JTBD is a lens on the circumstances and forces that push people toward and away from decisions, beyond demographics and product attributes. |
| S5 | [What is a Product Goal?, Scrum.org](https://www.scrum.org/resources/what-product-goal) | Each Scrum artifact has a commitment; the Product Goal is the commitment for the Product Backlog. |
| S6 | [INVEST in Good Stories, Bill Wake](https://xp123.com/invest-in-good-stories-and-smart-tasks/) | INVEST: stories should be Independent, Negotiable, Valuable, Estimable, Small, Testable. Stories are a card, a conversation and confirmation. |
| S7 | [Introduction to the Increment, Scrum.org](https://www.scrum.org/resources/introduction-increment) | Once a backlog item meets the Definition of Done, the Scrum Team has created an Increment; a version that stops meeting the DoD is not the Increment. |
| S8 | [The New Backlog, Jeff Patton](https://jpattonassociates.com/the-new-backlog/) | A story map arranges user stories as a map: big user activities across the top, detail beneath. |
| S9 | [Scrum Glossary, Scrum.org](https://www.scrum.org/Resources/Scrum-Glossary) | Product Backlog refinement is the activity where the Product Owner and Developers add granularity to the backlog. |
| S10 | [RICE: Simple prioritization for product managers, Intercom](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers) | RICE = (Reach x Impact x Confidence) / Effort. Impact scale 3, 2, 1, 0.5, 0.25. Confidence 100%, 80%, 50%. Effort in person-months, whole numbers, minimum 0.5. Reach is people or events per time period, from real measurements where possible. |
| S11 | [User stories with examples and a template, Atlassian](https://www.atlassian.com/agile/project-management/user-stories) | Common format "As a [user], I want [goal] so that [reason]" plus acceptance criteria so the story is testable. |
| S12 | [MoSCoW in the GOV.UK Service Manual](https://www.gov.uk/service-manual/agile-delivery/deciding-on-priorities) | Prioritize regularly (weekly for the sprint backlog, quarterly for the roadmap) using performance analysis, user research and stakeholder input; MoSCoW helps build consensus within a team. |
| S13 | [Kano model overview (Hinterhuber et al., PDF)](https://hinterhuber.com/wp-content/uploads/2021/04/Delight_your_customers_HH_JoPBM_1996.pdf) | Kano distinguishes must-be, one-dimensional and attractive requirements by how they affect satisfaction. |
| S14 | [Amplitude: What is a North Star metric?](https://amplitude.com/blog/product-north-star-metric) | A North Star metric is the key measure of success for the product team, linking customer problems solved to the revenue the business aims for. |
| S15 | [Google re:Work: Set goals with OKRs](https://rework.withgoogle.com/intl/en/guides/set-goals-with-okrs) | Objectives are ambitious; key results are measurable and graded 0 to 1.0; 60 to 70 percent is described as the sweet spot; low grades are data for the next cycle. |
| S16 | [Kerry Rodden: The HEART framework](https://www.kerryrodden.com/heart/) | HEART = Happiness, Engagement, Adoption, Retention, Task success, paired with the Goals-Signals-Metrics process. |
| S17 | [Product Talk: Opportunity Solution Tree](https://www.producttalk.org/opportunity-solution-tree-origin/) | An opportunity solution tree visualizes what the team learns in discovery and the decisions it makes. |
| S18 | [Product Talk: Getting started with discovery](https://www.producttalk.org/getting-started-with-discovery/) | Discovery is the work to decide what to build; delivery is building, shipping and maintaining. Continuous discovery means at least weekly customer touchpoints by the team building the product. |
| S19 | [SVPG: The Four Big Risks, Marty Cagan](https://www.svpg.com/four-big-risks/) | Value, usability, feasibility and business viability risk. Business viability covers fit with go-to-market, legal and compliance constraints, cost, monetization and brand. |
| S20 | [Introduction to Sprint Planning, Scrum.org](https://www.scrum.org/resources/introduction-sprint-planning) | Sprint Planning selects Product Backlog items; the Sprint Backlog holds the selected items plus the Developers' plan. |
| S21 | [Scrum Guide, Product Owner and Sprint Planning sections](https://scrumguides.org/scrum-guide.html) | The Product Owner ensures attendees can discuss the most important backlog items and how they map to the Product Goal. (Same page as S1, kept separate so lessons can cite the planning claim.) |
| S22 | [Story Mapping PDF, release slices](https://storymaps.io/resources/story_mapping.pdf) | Release slices: the smallest set of tasks that lets target users reach their goal forms a viable release; slices can be small experiments or a walking skeleton. |
| S23 | [GOV.UK Service Standard, point 1: understand users and their needs](https://www.gov.uk/service-manual/service-standard/point-1-understand-user-needs) | Public-sector standard that makes understanding users and their needs the first point of building a service. |
| S24 | [How to create a product requirements document, Atlassian](https://www.atlassian.com/agile/product-management/requirements) | A PRD gives "just enough" context; recommended parts include participants, status, target release, goals and business objectives, background, assumptions, user stories, design, questions, and "what we're not doing". Lists anti-patterns: whole project spec'd before engineering, iron-clad sign-off, requirements never updated, Product Owner writing requirements without the team. |
| S25 | [SQLite aggregate functions](https://www.sqlite.org/lang_aggfunc.html) | `count(*)` returns the number of rows in a group; `count(X)` counts rows where X is not NULL; `count(DISTINCT X)` counts distinct values. Read 2026-12-01. |
| S26 | [Segment: Data Collection Best Practices (tracking plan)](https://www.twilio.com/docs/segment/protocols/tracking-plan/best-practices) | Document business objectives first; start with fewer events tied to them; pick a casing convention and enforce it (Segment recommends Title Case for event names and snake_case for property names); Segment uses an Object + Action event name structure. Read 2026-12-02. |

## Resource links

Free tutorials, videos and dashboard tools are in [RESOURCES.md](RESOURCES.md). They are verified to exist
and to match their description at the date shown there. They are learning aids, not authorities.
