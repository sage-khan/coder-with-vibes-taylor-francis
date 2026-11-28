# Tutorial: Build a Real Estate Assistant

Every real estate agent I've talked to about their actual daily work says some version of the same thing: showings and negotiation are the job they signed up for, and answering the same eleven questions about square footage, school districts, and HOA fees for the fortieth time this month is not. That second category is exactly the kind of high-volume, well-defined, low-judgment work worth automating, freeing an agent's actual attention for the parts of the job that genuinely need a human.

## Requirements

The realistic client is a solo agent or a small brokerage that wants a first-line assistant for listing inquiries, someone fielding the same repeated questions across dozens of active listings and needing consistent, accurate answers without retyping them by hand each time. The tool needs to:

- Answer a buyer's question about a specific listing (price, square footage, bedrooms, school district, HOA fees, recent updates) using only that listing's actual data, never invented specifics.
- Compare two or more active listings side by side on request, using the same grounded data.
- Schedule a showing request by checking a simple availability calendar and proposing real open slots, not inventing times.
- Escalate to a human agent immediately for anything involving price negotiation, an offer, or a question it can't answer from the listing data it has.
- Log every conversation so the agent can review what was asked and answered.

## Stack

Python, an LLM with function/tool calling (not just chat completion) so the assistant can actually call a `lookup_listing` function and a `check_availability` function rather than guessing at answers from training data, and a simple structured store for listing data, a SQLite database with one row per listing, not a full CRM integration, since this tutorial's realistic client doesn't yet have one. Function calling specifically, over just stuffing all listing data into the prompt every time, because a brokerage with dozens of active listings will blow past a useful context budget fast, and because grounding every factual answer in an actual function call, not the model's general sense of the conversation, is what makes "never invented specifics" enforceable rather than aspirational.

The real decision worth explaining: this uses one single-turn tool-calling assistant rather than a multi-agent setup with separate "listing agent" and "scheduling agent" roles, even though that split is tempting. For this scope, one assistant with two well-defined tools (`lookup_listing`, `check_availability`) is simpler, easier to debug when something goes wrong, and genuinely sufficient, the same YAGNI judgment this book applies to architecture generally. A multi-agent split would earn its complexity only once the assistant needs to coordinate several independent, stateful workflows at once, which a listing-inquiry bot doesn't.

## Architecture

Listing data lives in SQLite, one row per property, populated once from the agent's actual listings (a CSV import script is Stage 1). A single chat loop takes a buyer's message, gives the model access to two tools, `lookup_listing(address_or_id)` and `check_availability(date_range)`, and lets the model call them as needed rather than answering from memory. Every factual claim in a response has to trace back to a tool call's actual return value. Anything outside the assistant's scope, an offer, a negotiation, gets a fixed escalation response instead of an attempted answer. Every exchange is logged to a conversation table.

## Stage 1: load listing data and build the lookup tool

```
Persona: You are a Python developer building a real estate inquiry
assistant.

Context: I'm building assistant.py. Listings live in a CSV with
columns: address, price, bedrooms, bathrooms, square_feet,
school_district, hoa_fee, recent_updates. I need this loaded into
SQLite and a lookup function the assistant can call.

Instruction: Write a load_listings(csv_path) function that populates a SQLite
database, and a lookup_listing(address_or_id) function returning the
matching row as a dict, or an explicit "not found" rather than a
partial guess.

Format: One file, assistant.py, plus requirements.txt.
```

## Stage 2: wire up function-calling so answers are grounded, not guessed

```
Persona: You are a Python developer adding LLM tool-calling to an
existing lookup function.

Context: assistant.py has lookup_listing. I want a chat function that
gives the model this tool and instructs it to call it for any factual
question about a specific listing rather than answering from the
conversation alone, so no factual claim about square footage or price
is ever invented.

Instruction: Write a handle_message(user_message, conversation_history)
function using the LLM's native tool-calling (Claude's tool use or
OpenAI's function calling), registering lookup_listing as an available
tool, and returning the model's grounded response.

Format: Extend assistant.py. If lookup_listing returns "not found," the
response should say so plainly, never fill in a plausible guess.
```

## Stage 3: add availability checking and side-by-side comparison

```
Persona: You are a Python developer adding scheduling and comparison
features.

Context: assistant.py can answer grounded single-listing questions. I
need a check_availability(date_range) function reading from a simple
calendar table (fixed showing slots per listing), and the assistant
should be able to compare two listings side by side when a buyer asks,
using two lookup_listing calls, not one merged guess.

Instruction: Write check_availability and register it as a second tool.
Confirm the model calls lookup_listing twice, not once, for a
comparison question, so both listings' data is actually grounded.

Format: Extend assistant.py.
```

## Stage 4: build the escalation boundary

```
Persona: You are a Python developer adding a hard escalation boundary
to an inquiry assistant.

Context: assistant.py handles grounded factual and scheduling
questions. Anything involving an offer, price negotiation, or a
question that isn't answerable from lookup_listing or
check_availability needs to escalate to a human agent immediately, not
attempt an answer.

Instruction: Write a classify_and_route function that runs before the main
tool-calling response: if the message contains negotiation or offer
language, or if two tool-calling attempts both come back empty, return
a fixed escalation message with the human agent's contact info instead
of continuing the conversation. Log every exchange, including
escalations, to a conversations table.

Format: Extend assistant.py.
```

## What verified actually looks like

Run it against three things: a straightforward single-listing question (the answer should trace to an actual lookup_listing call, verify by checking the logged tool call, not just the response text), a comparison question across two listings (confirm two separate lookups happened), and a message that mentions "offer" or "negotiate" (confirm it escalates immediately rather than attempting an answer). An assistant that answers a price-negotiation question instead of escalating it isn't saving the agent time, it's creating a liability.
