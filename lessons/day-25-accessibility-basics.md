# Day 25: Accessibility basics

**Level:** Practitioner  **Time:** 60 min  **Output:** a one-page accessibility check for one ClinicFlow screen: what to test, what to write into the story, and who to confirm with

## Learn
Accessibility means people with disabilities can use the product. For a product owner it is a quality rule you write into stories and acceptance criteria, not a late polish step. The shared reference for web content is the Web Content Accessibility Guidelines (WCAG), developed by the W3C, which explains how to make web content more accessible to people with disabilities [S34].

**How WCAG is built.** WCAG 2.2 has 13 guidelines under four principles: perceivable, operable, understandable and robust. Each guideline has testable success criteria at three levels, A, AA and AAA, and the success criteria are what decide whether content conforms [S34]. W3C describes WCAG as a technical standard, not an introduction to accessibility [S34], so treat it as the thing your team tests against, not as a reading list for you.

**Two criteria you can write into a story.**
- Text alternatives (level A). Non-text content that the user sees has a text alternative that serves the equivalent purpose, and a control or input has a name that describes its purpose. Pure decoration should be built so assistive technology can ignore it [S35]. For a screen reader user, that is how a picture or an icon button gets a meaning.
- Contrast (level AA). Text has a contrast ratio of at least 4.5:1 against its background, and large-scale text at least 3:1. Logos, pure decoration and inactive controls have no contrast requirement [S36]. The aim is that people with moderately low vision can read the text [S36].

**Versions.** Later WCAG versions add success criteria and do not change existing ones, so existing criteria carry over and WCAG 2.2 adds 9 more to test [S34]. Ask your team which version they target.

Author heuristics, not part of the sources: (1) Put "meets WCAG 2.2 AA for this screen" in the definition of done, and name the screen. (2) Ask engineering and design which criteria they already test automatically, and which need a person. Automated checks catch only some problems, so keep a manual pass with a keyboard and a screen reader. (3) Add accessibility to refinement, when a change is still cheap. (4) Include people who use assistive technology in research when you can. (5) Do not claim the product "is compliant" until someone qualified has tested it.

**Law.** Whether a rule such as a national accessibility law or a procurement requirement applies to your product depends on the country, the sector and the customer. This lesson does not cover that. Confirm with your legal or compliance contact before you state any legal obligation.

## Example (ClinicFlow)
The appointment reminder screen has a bell icon button with no label and grey text on a light grey background. Using the two criteria above: the button needs a name that describes its purpose, such as "Reminder settings" [S35], and the grey text needs a contrast ratio of at least 4.5:1, or 3:1 if it is large text [S36]. You do not pick the colours. You write the acceptance criteria: "The reminder settings button has an accessible name. Body text meets 4.5:1 contrast. A tester completes the screen with a keyboard only." Engineering and design measure and fix.

The decorative illustration at the top of the page needs no description, but it should be built so a screen reader skips it [S35]. You write that down so it is not "fixed" later by adding noise.

## Exercise
1. Pick one ClinicFlow screen, for example the reminder settings.
2. List its non-text content (icons, images, charts) and say which are meaningful and which are decoration.
3. List the text and where its colour could be too faint. Ask design for the actual contrast ratios and compare them with 4.5:1 and 3:1.
4. Write three acceptance criteria for the screen: one on text alternatives, one on contrast, one on keyboard-only use.
5. Write one line naming who confirms legal or compliance questions for this product.

## Check yourself
- What are the four WCAG principles, and what do levels A, AA and AAA mean?
- What contrast ratio does the level AA criterion ask for, for normal text and for large text?
- Why should decoration be built so assistive technology can ignore it?

## Common mistakes
Treating accessibility as a final polish step. Saying "we are compliant" without testing. Relying on automatic checks alone. Describing decoration in detail. Stating a legal requirement without confirming it.

## Go deeper
[WCAG 2 Overview, W3C WAI](https://www.w3.org/WAI/standards-guidelines/wcag/). Ask your team to try the reminder screen with only a keyboard and report what blocks them.

## Sources
[S34] [S35] [S36]
