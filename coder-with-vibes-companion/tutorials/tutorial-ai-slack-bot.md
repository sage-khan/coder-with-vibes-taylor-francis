# Tutorial: Build an AI Slack Bot

**Goal:** a Slack bot that answers real company questions from an indexed knowledge base, summarizes a channel on demand, and schedules a meeting from a natural-language request, deployed as an actual installable Slack app, not a script running on someone's laptop.

**Definition of done:** in a real Slack workspace, `@bot what's our PTO policy` returns a correct answer grounded in an actual indexed document, with no answer at all (an honest "I don't know") for a question that isn't covered by anything indexed. You've also run `/summarize` in a real channel with real message history and gotten back an accurate summary, and booked one real test meeting through it and confirmed it actually appears on a calendar.

## Requirements

The realistic client here is a company somewhere between 20 and 200 people, small enough that there's no dedicated internal-tools team, big enough that the same five questions (where's the PTO policy, what's our VPN setup, how do I expense something) get asked in Slack every single week. The bot has to answer only from real, indexed company documents, never invent a policy that sounds plausible, since a wrong answer about PTO or an expense policy is a genuinely worse outcome than no answer. It has to respect Slack's own rate limits rather than hammering the API. And it has to behave like a good coworker in a shared channel: answer in a thread, not a new top-level message every time, so it doesn't bury the actual conversation.

## Stack

Python, and Slack's own Bolt for Python SDK, the officially maintained framework for building Slack apps, rather than hand-rolling request-signature verification and the Events API subscription yourself; Bolt handles both correctly out of the box, and getting signature verification wrong is a real security mistake, not a style preference. For local development, Bolt's Socket Mode connects outbound to Slack with no public URL needed at all, which is the right way to develop and test. For production, switch to HTTP mode, which requires a real public endpoint and Slack's request-signature check on every incoming event, the actual production path, since Socket Mode's persistent connection isn't the deployment model Slack recommends at scale. For the knowledge-base piece, reuse the same document index this companion repository's Full RAG System tutorial already builds, rather than building a second, separate retrieval pipeline; a company's Slack bot and its RAG system should be reading from the same source of truth, not two that can silently drift apart.

## Architecture

A single Bolt app listens for `app_mention` events and two slash commands, `/summarize` and `/schedule`. An `@mention` routes to the RAG-answer handler, which queries the shared document index (see the Full RAG System tutorial for how that index gets built) and replies in a thread with an answer plus which document it came from. `/summarize` pulls recent channel history via Slack's `conversations.history` API, paginated, capped at a fixed message count per call to respect rate limits, and summarizes it. `/schedule` parses a natural-language time and attendee list and creates a real calendar event (see the Google Workspace AI Assistant tutorial for the actual OAuth and Calendar API flow, reused rather than rebuilt here). Nothing in this bot holds conversation memory across separate requests; each Slack event is handled independently, which is the right default until you've actually confirmed a specific feature needs a thread-scoped memory.

## Stage 1: scaffold the app in Socket Mode

```
Persona: You are a Python developer building a Slack app with the
Bolt for Python SDK.

Context: I'm building a company Slack bot. Before any AI or document
retrieval is involved, I need the basic app running and responding to
a mention, in Socket Mode for local development.

Instruction: Write a minimal Bolt app that responds to any app_mention event
by replying, in a thread, with "I heard you." Use environment
variables for the bot token and app-level token, never hardcoded.

Format: app.py, requirements.txt, a short README section on how to
create the Slack app itself in api.slack.com/apps and get both tokens.
```

Install the app in a real (test) workspace, mention it, confirm the threaded reply actually shows up before adding anything else.

## Stage 2: wire the RAG-answer path

```
Persona: You are a Python developer connecting a Slack app to an
existing document index.

Context: The Slack app responds to mentions. Here's the current code:
[paste it]. I also have an existing document index and query function
from the companion repo's Full RAG System tutorial: [paste that
function's signature and a short description]. I need mentions to
query that index and answer using SCRIPT: Situation states this is a
workplace Slack bot answering from company docs, not general
knowledge; Rules state it must never answer from anything outside the
retrieved documents, and must say plainly "I don't have anything on
that" rather than guessing when retrieval comes back empty or
low-confidence.

Instruction: On app_mention, strip the bot's own @mention out of the message
text, query the shared document index with the remaining text, and
reply in-thread with the grounded answer plus which source document it
came from.

Format: Updated app.py.
```

Ask it something you know is genuinely covered by an indexed document, and confirm the answer and citation are both correct. Then ask something you know isn't covered, and confirm it says so honestly instead of producing a confident-sounding guess.

## Stage 3: add /summarize

```
Persona: You are a Python developer adding a slash command to an
existing Bolt app.

Context: [paste current app.py]. I want a /summarize command that
summarizes the last N messages in the channel it's run from.

Instruction: Register a /summarize slash command. Fetch recent messages with
conversations.history, paginating as needed but capped at 200 messages
per invocation to stay well inside Slack's rate limits, and summarize
them with a SCRIPT prompt whose Rules state: attribute claims to
specific people where the channel history actually supports it, and
never invent a decision or action item that wasn't actually said.

Format: Updated app.py.
```

Run it against a real channel with real history and read the summary against the actual messages. Anything attributed to the wrong person, or a decision that was never actually made in the thread, is a real failure worth fixing before trusting this against a channel you actually rely on.

## Stage 4: add /schedule

```
Persona: You are a Python developer adding calendar scheduling to an
existing Slack app.

Context: [paste current app.py]. I have an existing
create_calendar_event function from the companion repo's Google
Workspace AI Assistant tutorial: [paste its signature]. I want a
/schedule command that takes natural language like "meeting with
@alice and @bob tomorrow at 2pm about the Q3 roadmap" and creates a
real event.

Instruction: Parse the natural-language request into a structured time,
attendee list, and title using SCRIPT, with a Rule that the bot must
reply with the parsed interpretation and ask for explicit confirmation
before actually calling the calendar API, never book silently on the
first pass.

Format: Updated app.py, requiring a thumbs-up reaction or a "yes"
reply before the event is actually created.
```

## Stage 5: move from Socket Mode to HTTP mode for production

```
Persona: You are a Python developer preparing a Slack app for
production deployment.

Context: [paste current app.py, currently running in Socket Mode].

Instruction: Convert this to HTTP mode: a Flask or FastAPI endpoint that
verifies Slack's request signature on every incoming event using the
signing secret, rejecting anything that fails verification, before
handing the event to the same Bolt handlers already written.

Format: Updated app.py plus a short deployment note (a real host that
can serve a public HTTPS endpoint, e.g. a small VPS or a managed
container service).
```

## What verified actually looks like

In a real workspace with a real indexed document set: a question that's genuinely answered by an indexed document comes back correct, with the right source cited. A question that isn't covered comes back as an honest "I don't know," not a hallucinated policy. `/summarize` on a real, busy channel produces a summary you'd actually trust to skim instead of reading the whole thread. `/schedule` asks for confirmation before booking, and the event you confirm actually shows up on the real calendar afterward. And a deliberately malformed request to the HTTP-mode endpoint, missing or wrong signature, gets rejected rather than processed.
