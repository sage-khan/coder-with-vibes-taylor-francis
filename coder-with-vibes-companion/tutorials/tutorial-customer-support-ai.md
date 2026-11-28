# Tutorial: Build a Customer Support AI

A support inbox is a strange kind of workload. Most tickets are the same handful of questions asked in slightly different words, a handful are genuinely urgent, and the cost of getting either category wrong is asymmetric: auto-replying confidently to something that needed a human is far worse than a slow response. A support team drowning in ticket volume doesn't actually want a chatbot bolted onto their site. They want something that reads a new ticket, checks it against what's already documented, drafts a reply grounded in that documentation, and knows the specific difference between "I can draft this with confidence" and "this needs a human right now." That's the tool this tutorial builds.

## Requirements

- Pulls new tickets from a real helpdesk platform (Zendesk, Freshdesk, or Intercom, pick one to build against; the pattern transfers) rather than a fake queue you invented for the demo.
- Retrieves relevant knowledge from the team's actual help-center articles or internal docs before drafting a reply, the same grounded-retrieval discipline as the RAG tutorial in this directory, not a reply generated purely from the model's general knowledge of "how support replies usually sound."
- Drafts a reply for human review by default. It does not send anything automatically in this build; auto-send is a deliberate, separate decision a real support team makes only after trusting the drafts for a while.
- Scores every incoming ticket's sentiment and urgency, and flags anything angry, urgent, or mentioning a refund, legal threat, or safety issue for immediate human attention ahead of the normal queue, rather than treating every ticket as equally routine.
- Escalates explicitly, with a stated reason, whenever the retrieved documentation doesn't actually cover the customer's question, instead of drafting a vague or hallucinated reply anyway.

The realistic client is a small SaaS company's two-person support team, currently answering the same six questions by hand thirty times a day, who need triage and draft replies, not a fully autonomous bot they don't yet trust.

## Stack

**Helpdesk integration**: Zendesk's REST API directly, via `requests`, rather than a heavier SDK. Zendesk, Freshdesk, and Intercom all expose a comparable REST API for reading tickets and posting draft replies or internal notes; Zendesk is the one used here because its API documentation and webhook support are the most mature of the three, but swapping the `requests` calls in Stage 1 for a different platform's endpoints is a small, contained change, not a redesign.

**Knowledge grounding**: the same retrieval pattern as this directory's RAG tutorial, a vector store over the team's actual help-center articles. If you've already built that tutorial, reuse its `retrieve.py` directly rather than rebuilding retrieval from scratch; a support tool and a document-chat tool have the identical retrieval requirement underneath a different front end.

**Sentiment and urgency scoring**: the LLM itself, via a structured classification prompt, rather than a separate sentiment-analysis model. A dedicated sentiment model (like a fine-tuned BERT classifier) is faster and cheaper per call, and worth switching to at real scale, but for a tool this size the LLM call you're already making to draft the reply can also classify sentiment and urgency in the same pass, one API call doing two jobs instead of two separate systems to maintain.

**Escalation logic**: plain, deterministic Python, not another model call. Whether to escalate is decided by simple rules, an urgency score above a threshold, specific keywords, or the retrieval step returning no confident match, evaluated in code after the model's structured output comes back. Keeping the actual escalation decision outside the model's own judgment is the same principle Chapter 17 argues for permission-scoping generally: the model proposes, and a deterministic check disposes.

## Architecture

A webhook or polling job pulls new tickets from the helpdesk API. Each ticket is scored for sentiment and urgency, and its question is used to retrieve relevant knowledge-base articles. If retrieval finds a confident match and the urgency score is below the escalation threshold, a draft reply is generated, grounded in the retrieved articles, and posted back to the ticket as an internal draft or private note, never sent directly. If either condition fails, the ticket gets flagged and moved to a human-priority queue instead, with the reason for escalation attached so the human doesn't have to re-diagnose why the tool punted.

## Stage 1: pull tickets and post draft replies

```
Persona: You are a Python developer integrating with the Zendesk API.

Context: I'm building a support tool that reads new Zendesk tickets
and posts draft replies as internal notes (visible only to agents,
never sent to the customer automatically). I have a Zendesk API token
and subdomain.

Instruction: Write a zendesk_client.py with two functions: get_new_tickets()
that polls for tickets in "new" or "open" status created since the
last check, and post_internal_note(ticket_id, note_text) that adds a
private comment to a ticket, using Zendesk's REST API with
requests and basic auth (email/token).

Format: One file, zendesk_client.py, plus a requirements.txt, and a
.env.example listing ZENDESK_SUBDOMAIN, ZENDESK_EMAIL, and
ZENDESK_API_TOKEN as required environment variables. Never hardcode
credentials in the file itself, per Chapter 10's discipline.
```

Test this against a real (or free trial) Zendesk sandbox account before building anything on top of it. Confirm a note you post shows up as an internal note, not a public reply, since posting to the wrong visibility is exactly the kind of mistake you want caught in Stage 1, not after a real customer sees a draft.

## Stage 2: score sentiment and urgency

```
Persona: You are a Python developer building a ticket triage step.

Context: I have tickets from zendesk_client.py. I need each one
scored for sentiment and urgency before deciding whether it's safe
to auto-draft a reply.

Instruction: Write a triage.py with a function that sends a ticket's subject
and body to the LLM with a structured prompt asking for: sentiment
(positive, neutral, negative, angry), urgency (low, medium, high,
urgent), and a boolean flag for whether the ticket mentions a refund,
legal action, or a safety issue. Return this as a structured object,
not free text, using the model's structured-output / function-calling
mode so the result is reliably parseable rather than requiring you to
regex a natural-language response.

Format: One file, triage.py, using a Pydantic model to define and
validate the structured output shape.
```

Run this against ten real or realistic tickets, including at least two you've deliberately written to be angry or urgent, and confirm the flags actually trip correctly before trusting it on live traffic.

## Stage 3: retrieve and draft, with an explicit escalation rule

```
Persona: You are a Python developer wiring together triage, retrieval,
and reply drafting into the full pipeline.

Context: I have triage.py for scoring tickets and a retrieve.py
(reused from the RAG tutorial in this same companion repo) for
searching help-center articles. I need the full pipeline: pull a
ticket, triage it, retrieve relevant articles, and either draft a
reply or escalate with a stated reason.

Instruction: Write a main.py that: (1) for each new ticket, runs triage.py;
(2) if urgency is "urgent" or the refund/legal/safety flag is true,
skip drafting and post an internal note reading "ESCALATED: [reason]"
instead; (3) otherwise, run retrieve.py against the ticket's
question; (4) if retrieval returns no chunk above a similarity
threshold, post "ESCALATED: no matching documentation found" instead
of drafting; (5) otherwise, draft a reply grounded strictly in the
retrieved articles and post it as an internal note prefixed "DRAFT
REPLY (needs review):".

Format: Extend main.py to run as a scheduled job (a simple
while-loop-with-sleep is fine for this tutorial's scope; note in a
comment that a production version would use Zendesk's webhook
support instead of polling).
```

## What verified actually looks like

Run a full week of your own team's real ticket volume (or a realistic simulated batch covering your actual six most common questions) through the pipeline with posting enabled only to internal notes, never to customers. Have an actual support agent review every draft and every escalation for that week and score three things: did the tool draft confidently when it shouldn't have, did it escalate something it could have safely drafted, and were the drafts that did go out actually accurate against the source documentation. A tool that escalates too eagerly just becomes an ignored queue nobody trusts; a tool that drafts too eagerly is the failure mode this whole build exists to prevent. Only after a real team has reviewed a real week of drafts and trusts the pattern is auto-send worth even discussing as a future step, and that's a decision for the team, not something this tutorial makes for you.
