# Tutorial: Build an AI Accessibility Assistant

Web accessibility lawsuits under the ADA have been climbing for years, and most small businesses only find out their site has a problem when a demand letter arrives. This tutorial builds a tool that catches it earlier, and it's built around a specific discipline worth stating up front: the actual rule-checking, is this contrast ratio legal, is this input missing a label, has to come from a real, deterministic accessibility-testing engine, never from an LLM's own judgment. The model's real job here is writing the fix, an actual piece of alt-text, a plain-language explanation of why something matters, not deciding whether a violation exists in the first place.

## Requirements

The realistic client is a small business or agency that needs to fix real accessibility issues on their site without an accessibility specialist on staff. The tool needs to:

- Run a real, industry-standard automated accessibility audit against a live page, not an LLM guessing at WCAG violations from a screenshot.
- Generate genuinely descriptive alt-text for images that are missing it, specific to what's actually in the image, not a generic placeholder.
- Explain each violation in plain language, what it actually breaks for a real user and why it matters, not just the raw rule ID.
- Produce a prioritized remediation report, since a small business fixing this themselves needs to know what to fix first, not a flat, unordered list of forty issues.
- Be explicit about what automated testing can't catch (things like whether reading order is genuinely logical for a screen-reader user), so the client doesn't mistake a clean automated scan for a fully accessible site.

## Stack

`axe-core`, run through Playwright, is the right call for the actual rule-checking, it's the real, open-source, industry-standard automated accessibility testing engine (the same engine behind Chrome DevTools' own accessibility panel and most professional accessibility auditing tools), and it deterministically checks against actual WCAG success criteria rather than guessing. An LLM never touches the rule-checking step at all. Where the LLM earns its place is exactly where axe-core's output stops being enough: axe-core can tell you an image is missing alt-text, it cannot look at the image and write a good description of what's actually in it, and axe-core's raw output ("color-contrast: serious, 3 nodes") means nothing to a small-business owner without translation into plain language and a sense of what to fix first.

## Architecture

A `run_audit` step launches Playwright, loads the live page, injects and runs axe-core, and returns its raw, deterministic violation list, this is ground truth and nothing downstream is allowed to override it. A `generate_alt_text` step takes any image the audit flagged as missing alt-text, pulls the actual image, and asks a vision-capable LLM to describe it specifically. A `prioritize_and_explain` step takes the raw violation list and, for each one, writes a plain-language explanation and assigns it to a priority tier, based on axe-core's own real severity rating (critical, serious, moderate, minor), not a rating the LLM invents itself.

## Stage 1: the real audit, no LLM involved yet

```
Persona: You are a Python developer building an accessibility auditing
tool.

Context: I'm building a11yassist.py. The first piece is running a real
axe-core scan against a live URL using Playwright.

Instruction: Write a run_audit(url) function that launches a headless
Chromium browser with Playwright, navigates to the URL, injects the
axe-core script, runs it, and returns the raw violations list (each
with its rule ID, severity impact, the affected HTML nodes, and
axe-core's own description).

Format: One file, a11yassist.py, plus a requirements.txt (playwright,
axe-core-python or the axe-core JS bundle invoked via
page.evaluate).
```

Run this against a real live URL first and print the raw results. Confirm it's returning genuine, specific violations, not an empty list from a page that failed to load correctly, before building anything on top of it.

## Stage 2: descriptive alt-text for real flagged images

```
Persona: You are writing alt-text for a website image, following WCAG
guidance: specific and concise, describing the image's actual content
and purpose in context, not a generic label.

Context: This image was flagged by an automated accessibility scan as
missing alt-text. Page context: "[what section/purpose this image
serves on the page, e.g. 'a product thumbnail in an e-commerce
grid']".

Instruction: Write alt-text for this specific image, under 125 characters,
describing what's actually shown and relevant to its purpose on the
page. If the image is purely decorative and conveys no real
information, say so explicitly instead of inventing a description.

Format: Just the alt-text string, or the literal word "decorative" if
that's the honest assessment.
```

Wire this into `a11yassist.py` as `generate_alt_text(image_url, page_context)`, called only for images `run_audit` actually flagged. Run it against five or six real flagged images and read the results against the actual images.

## Stage 3: plain-language explanation and prioritization

```
Context: Here is a raw axe-core violation: rule ID
"[color-contrast]", severity "[serious]", description
"[axe-core's own text]", affected element "[the HTML]".

Instruction: Explain, in plain, non-technical language, what this violation
actually breaks for a real user (be specific: "a user with low vision
relying on screen magnification" not "some users"), and why it
matters. Use axe-core's own severity rating to assign a priority tier
(Critical, High, Medium, Low), do not invent a different severity
assessment than what axe-core already reported.

Format: JSON: {"plain_explanation": "", "priority": "", "who_its_for":
""}
```

## Stage 4: the full report

```
Context: a11yassist.py has run_audit, generate_alt_text, and the
per-violation explanation step. Here is that code: [paste it].

Instruction: Write generate_report(url) tying all three together: run the
audit, generate alt-text for every missing-alt-text violation,
generate a plain-language explanation for every other violation, and
group the final output by priority tier (Critical first). Include an
explicit closing note stating that this automated scan does not
verify subjective concerns like logical reading order or genuine
usability with an actual screen reader, and a manual review is still
recommended for a site handling real transactions.

Format: A Markdown report: one section per priority tier, each
violation with its plain-language explanation and, for missing
images, the generated alt-text.
```

## What verified actually looks like

Run `generate_report` against a real live page with known accessibility issues (a page with at least one missing alt-text image and one contrast problem is easy to find on most sites that haven't been audited before) and confirm every violation in the report traces back to an actual axe-core finding, not something the model added on its own. Check the generated alt-text against the actual images for accuracy. Confirm the report's honest-limitations note survives in the final output, don't let a client walk away thinking a clean report means a fully accessible site.
