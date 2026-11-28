# Tutorial: Build a Browser Agent

**Goal:** an agent that opens a real web page, reads what's actually on it, and either extracts structured data from it or fills in a form on it, without you hand-writing a CSS selector for every single site it needs to handle.

**Definition of done:** running the agent against a real product page pulls out the current price and stock status correctly, running it a second time after you manually change something on a test page detects and reports the change, and the form-filling stage never actually submits anything without an explicit human confirmation step in between.

## Requirements

The realistic client is a solo operator who needs to track a handful of competitors' pricing pages, or fill out the same repetitive form on a vendor or government portal every week, and doesn't want to pay for a scraping SaaS subscription for a job that's genuinely this small. The two real capabilities this needs are reading a page well enough to pull out specific facts even when you haven't hardcoded exactly where they live on that page, and, separately and more carefully, acting on a page (clicking, typing, submitting) with a hard stop before anything irreversible happens. Those are different levels of risk and this tutorial treats them that way.

## Stack

Playwright, not Selenium: it drives modern JavaScript-heavy sites more reliably, has a genuinely good async Python API, and includes its own headless-browser install step so you're not separately managing a driver binary. The LLM's job here is narrow and specific: interpreting a page's actual content to extract or locate something, not driving the browser's mouse and keyboard directly, that's still Playwright's job, called with coordinates or selectors the LLM helped identify.

Be honest with yourself about when the LLM step is even necessary. If you're scraping one specific, known page whose layout doesn't change often, a hardcoded Playwright selector (`page.locator("span.price")`) is faster, cheaper, and more reliable than asking a model to find the price every single run. The LLM earns its place specifically when you're pointed at a page whose structure you don't know in advance, or one that changes often enough that a hardcoded selector keeps breaking. This tutorial builds both paths so you can see the actual tradeoff rather than being told about it.

## Architecture

Playwright drives a headless Chromium instance. A `perceive` step either tries a known selector first (fast path) or, if that fails or wasn't set, extracts a simplified text outline of the page's visible content and hands it to the LLM to locate the relevant fact (fallback path). An `act` loop handles form-filling specifically, with a hard maximum step count and a mandatory pause-and-confirm before any `click()` on something that looks like a submit button, the exact human-checkpoint discipline this book's own `before-ai-agent-repo-infra-access.md` checklist requires for any destructive action, applied here to "submitting a form on the open internet" instead of infrastructure access.

## Stage 1: prove the harness with no AI involved yet

```
Cast: A Python developer setting up Playwright for the first time in
this project.

Rules: Use the async Playwright API, headless by default with a
--headed flag for debugging, and always close the browser context in
a finally block so a crash doesn't leave zombie browser processes
running.

Instruction: Write a script that launches a headless browser, navigates to a
URL passed on the command line, and prints the page's visible text
content (not raw HTML).

Format: One file, scrape.py, plus a requirements.txt (playwright,
and remember playwright install still needs to run once separately).
```

Run this against a real page you're allowed to scrape. Confirm you're seeing actual rendered content, not a loading skeleton, some sites need an explicit wait for a specific element before the real content is present.

## Stage 2: the LLM extraction fallback

```
Situation: scrape.py can pull a page's visible text. I don't know the
exact HTML structure of every page I'll point this at, so I need the
model to locate a specific fact inside that raw text rather than me
hardcoding a selector per site.

Cast: A careful extraction assistant that reports exactly what it
found and where, not one that guesses at a plausible-sounding number
when the fact genuinely isn't on the page.

Rules: If the requested fact (price, stock status) isn't present in
the text at all, say so explicitly rather than returning a
best-guess value.

Input: [the extracted page text from Stage 1]

Product: JSON: {"found": bool, "value": str or null, "confidence":
"high"|"low", "quote": the exact substring you based this on}.

Test: Before answering, confirm the quote field actually appears
verbatim in the input text, not a paraphrase or a value from your own
general knowledge of what this product usually costs.
```

Run this against the same real page. Then deliberately mangle the input (feed it a page that doesn't actually contain a price at all) and confirm `found: false` comes back instead of an invented number.

## Stage 3: form-filling, with the confirmation gate first

This is the stage that actually touches something. Build the confirmation gate before you build anything that can click submit.

```
Persona: A Python developer adding form-filling to an existing
scraping tool, treating "submit" as a genuinely different, riskier
action than "read."

Context: scrape.py can already extract page content. I want to add a
mode that fills a known form's fields from a dict of values.

Rules: Fill every field first, take a screenshot of the completed
form, and then STOP. Do not call any submit-like action until a
human has reviewed the screenshot and passed a separate
--confirm-submit flag on a second run.

Instruction: Write fill_form(page, field_values: dict) that locates fields
by label text (not brittle CSS selectors where avoidable) and fills
them, then a separate submit_form(page) that's only ever called when
--confirm-submit is explicitly passed.

Format: Extend scrape.py with a --fill and --confirm-submit flag pair.
```

Test this against a real, low-stakes form first (something like a public test form, not a live vendor portal), confirming the screenshot-then-stop behavior actually holds before you ever point it at something that matters.

## Stage 4: run it on a schedule and only alert on change

```
Instruction: Add a --compare-to previous_result.json flag that, after
extracting the current value, compares it against a saved prior
result and only prints an alert if the value actually changed.

Format: Save each run's result to a timestamped JSON file, and print
"no change" quietly when nothing changed rather than reprinting the
same value every scheduled run.
```

Wire this into `cron` (Chapter 4's discipline) running once a day.

## What verified actually looks like

Run the extraction path against a real page twice, a week apart, with nothing changed, confirming it correctly reports no change both runs. Then manually edit a local test HTML file to change a price and confirm a run against that local file correctly detects and reports the change. For the form-filling path, confirm on a real test form that a run without `--confirm-submit` fills every field and produces a screenshot but genuinely never calls anything submit-shaped, and that a second run with `--confirm-submit` does. A browser agent that occasionally submits something you didn't mean to submit isn't a convenience, it's a liability, so this last check is the one that actually matters most.
