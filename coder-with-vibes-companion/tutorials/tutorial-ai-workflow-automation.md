# Tutorial: Build AI Workflow Automation

**Goal:** a single service that watches for one real trigger, a new client-onboarding submission, and fans that one event out to the three places a human currently has to copy it by hand: a Notion page, a Slack announcement, and a calendar kickoff event, with an LLM deciding which of those three actually need to fire rather than blindly running all three every time.

**Definition of done:** submitting a real test onboarding form creates a correctly-filled Notion page, posts a Slack message in the right channel, and creates a calendar event, all three tied back to the same submission, and a second, deliberately incomplete submission (missing a required field) fires nothing rather than three half-filled artifacts across three tools.

## Requirements

The realistic client is a small agency's ops lead who onboards a new client every week or two and currently does this by hand: read the intake form, open Notion, create the client's page, open Slack, write the announcement, open the calendar, book the kickoff. None of that is hard. All of it is exactly tedious enough that it slips; a announcement forgotten, a kickoff never booked. The tool needs to treat "a new client came in" as one event with three downstream effects, not three separate manual chores, and it needs to be honest with itself about incomplete data rather than creating three inconsistent half-records across three different tools.

## Stack

Python and FastAPI for the receiving service, the official `notion-client`, `slack_sdk`, and `google-api-python-client` (Calendar) libraries, and the Anthropic API for exactly one decision: given the free-text notes field on the intake form, does this client actually need an expedited kickoff (same-week calendar slot, an `@channel` Slack ping) or a standard one. Everything else here is deterministic plumbing, not a job for an LLM: pulling fields out of a structured form submission doesn't need a model guessing at intent, it needs a Pydantic model validating what's actually there.

Worth naming the alternative directly: a tool like n8n or Zapier would get this exact workflow running visually, without writing Python at all, and for a client who wants to maintain the workflow themselves without an engineer on call, that's a completely reasonable choice. The reason this tutorial builds it in code instead is the same reason the rest of this book prefers a git repository to a black-box SaaS config: every version of this workflow is a commit, every change is reviewable in a diff, and it's testable the same way any other code in your stack is, which a visual workflow tool's exported JSON generally isn't. If your actual client wants the visual tool, that's not a wrong answer, it's a different tradeoff, know that going in rather than defaulting to code out of habit.

## Architecture

One FastAPI endpoint receives the trigger (a webhook from your form provider, or, for this tutorial, a simple `POST /onboard` you'll call yourself with test data), validates it against a shared Pydantic `OnboardingEvent` model, and only once validation passes does the event get handed to three independent action functions, `create_notion_page`, `post_slack_announcement`, `create_calendar_event`, each of which can fail without corrupting the other two. The one LLM call sits between validation and the action functions, reading the event's free-text notes and returning a structured `{expedite: bool, reason: str}` decision that the action functions read to decide their own behavior (which Slack channel, how soon the calendar slot).

## Stage 1: the event contract and a stub trigger

Nothing downstream should ever see a client record until it's actually valid. Build the model and the endpoint first, no external calls yet.

```
Situation: I'm building an onboarding-automation service. A form
submission for a new client needs to become one validated internal
event before anything else happens to it.

Cast: A Python developer who treats the incoming webhook payload as
untrusted input, not a Python developer who assumes the form always
sends what it's supposed to.

Rules: Use Pydantic for the OnboardingEvent model (client_name,
contact_email, plan_tier, notes: str = ""). Reject with a 422 and a
specific field-level error if client_name, contact_email, or
plan_tier is missing, don't silently default them.

Input: [paste an example real form payload from your actual form
provider, or a realistic mock one if you don't have a live form yet]

Product: A FastAPI app, main.py, with one POST /onboard endpoint that
validates and echoes back the parsed event.

Test: Before returning the code, trace through what happens if
contact_email is present but empty string rather than missing
entirely, and confirm your validation actually catches that case too.
```

Run it with a valid payload and a deliberately broken one (missing `plan_tier`). Confirm the broken one gets rejected with a specific, useful error, not a generic 500.

## Stage 2: the Notion action

```
Persona: A Python developer wiring the notion-client library into an
existing FastAPI service.

Context: main.py already validates an OnboardingEvent. Here's that
code: [paste it]. I need a create_notion_page function that creates a
new page in a specific Notion database, one property per event field.

Instruction: Write create_notion_page(event: OnboardingEvent) -> str
(returning the new page's URL), using the Notion API's databases
endpoint. Read the target database ID from an environment variable,
never hardcoded.

Format: Extend main.py, call this function from the /onboard handler,
and return the created page URL in the response.
```

Run this against a real (or sandbox) Notion workspace first, by itself, before wiring in the other two actions. Confirm the page actually appears with every field correctly mapped, not just that the call returned 200.

## Stage 3: the Slack and Calendar actions

Same pattern, twice, and it's worth building them independently rather than as one combined function, so a Slack outage doesn't prevent the calendar event from being created.

```
Persona: The same Python developer, adding two more independent
action functions to the same service.

Context: create_notion_page already works. Here's main.py as it
stands: [paste it].

Instruction: Add post_slack_announcement(event, notion_url) using slack_sdk,
posting to a channel read from an environment variable, including the
Notion page URL in the message. Add create_calendar_event(event) using
the Calendar API, creating a 30-minute kickoff event one business day
out by default.

Rules: Each function must catch and log its own exceptions without
raising, so one action's failure doesn't prevent the /onboard handler
from attempting the other two.

Format: Extend main.py. The /onboard response should report which of
the three actions actually succeeded, not just "200 OK."
```

## Stage 4: the one real AI decision

This is the actual reason an LLM belongs in this pipeline at all, not glue code dressed up as AI.

```
Situation: The onboarding service creates a Notion page, a Slack
post, and a calendar event for every new client, always the same way
regardless of what the client's intake notes actually say.

Cast: An operations-minded assistant reading a single client's
free-text intake notes to flag anything that changes how this
onboarding should actually run.

Rules: Only ever return expedite: true if the notes contain an
explicit urgency signal (a stated deadline, an explicit "ASAP" or
"urgent," a stated contract start date within 5 business days). Do
not infer urgency from tone or enthusiasm alone.

Input: [the notes field from the validated OnboardingEvent]

Product: JSON: {"expedite": bool, "reason": str}. reason must quote
the specific phrase from the notes that justified the decision, or
state plainly that nothing in the notes justified expediting.

Test: Before returning your answer, check that your stated reason
actually appears verbatim in the input notes, not paraphrased from
your own judgment about what "sounds urgent."
```

Wire this decision into stages 2 and 3: `expedite: true` picks the `#onboarding-urgent` channel instead of `#onboarding` and books the calendar slot for the same day instead of the next business day.

## What verified actually looks like

Submit three test events: one complete and unremarkable (should produce all three artifacts, standard channel and timing), one complete with an explicit deadline in the notes (should produce all three artifacts, expedited channel and same-day slot, and the LLM's stated `reason` should quote the actual deadline text), and one missing a required field (should be rejected at Stage 1 and never reach any of the three actions). Then kill your Slack token temporarily and resubmit a valid event, confirming the Notion page and calendar event still get created and the response honestly reports that Slack failed rather than silently succeeding.
