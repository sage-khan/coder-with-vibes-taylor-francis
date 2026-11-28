# Tutorial: Build an AI Customer Service Agent

I keep coming back to this one because it's the project that actually separates "I called an LLM API" from "I built an agent." A chatbot that answers FAQ questions is one thing. A customer service agent that remembers who it's talking to, looks up a real order, and knows when it's not allowed to just issue a refund on its own authority, is a different piece of engineering entirely, and it's one of the most commonly requested builds on freelance platforms for exactly that reason: every business with an order system eventually wants this, and most of what's out there to copy from is either a toy demo or someone's unreviewed production incident waiting to happen.

**Definition of done:** a running service that holds a multi-turn conversation with a customer, calls a real function to look up an order by ID or email, correctly refuses to issue a refund above a configured threshold without a human approving it first, and produces a clean escalation with full context when it hits a request it genuinely can't handle.

## Requirements

Picture the actual client brief: a small e-commerce business wants a support agent embedded in their site chat widget that can handle "where's my order," "I want to return this," and "this arrived broken" without a human touching most of those, while anything involving money above a small threshold, a policy exception, or genuine anger in the customer's tone gets handed to a person. Concretely, the agent needs to:

- Hold a conversation across multiple turns, remembering what the customer already told it (their order number, their stated problem) without asking again.
- Call a real function to look up an order by ID or customer email and return its actual status, items, and total.
- Process a refund request itself only when it's under a configured dollar threshold and the order is within the return window; anything else gets escalated, not attempted.
- Log every action it takes, tool calls and their results, not just the chat transcript, so a human reviewing later can see exactly what happened and why.
- Escalate cleanly: when it hands off to a human, the handoff includes a summary of the conversation and the specific reason for escalation, not just a dumped transcript.

## Stack

Use whichever LLM API you're already working with in this book, Claude or GPT-4-class model, both support native tool/function calling, which is the actual mechanism this whole project depends on. For the order data, don't reach for a real production database on your first pass, build a small SQLite database seeded with a handful of realistic fake orders; it's fast to set up, it's a real database with real SQL rather than a Python dictionary pretending to be one, and swapping it for a real order-management API later is a connection-string change, not a rewrite. Wrap the whole thing in FastAPI rather than a bare script, because a customer service agent that only works from your terminal isn't actually deployable, and FastAPI gives you a real HTTP endpoint a chat widget can call with almost no extra code.

The one decision worth actually weighing: should the agent's "brain" be a single prompt with several tools available to it, or a graph of explicit states (greeting, identifying the order, resolving, escalating)? Start with the single-prompt-plus-tools approach here. It's less code, and modern tool-calling models are genuinely good at deciding when to look up an order versus when to just answer a policy question. Move to an explicit state machine only if you find the agent drifting, forgetting it already has the order looked up and calling the lookup tool again, which is a real failure mode worth watching for in Stage 4 below, not a hypothetical one.

## Architecture

A single FastAPI service holds the conversation loop. Each incoming message goes to the model along with the running conversation history and a fixed set of available tools: `look_up_order`, `check_return_eligibility`, `issue_refund`, `escalate_to_human`. The model decides which tool to call, if any; your code executes the actual tool function against the SQLite database and returns the real result to the model, which then decides what to say to the customer or which tool to call next. `issue_refund` itself has a hard-coded ceiling in your code, not just in the prompt, so the model asking for a refund above the limit gets refused by the function itself, not merely discouraged by an instruction it could ignore. Every tool call and its result gets written to a log table before the conversation continues.

## Stage 1: the order lookup, as a real tool

```
Persona: You are a Python developer building the data layer for a
customer service agent.

Context: I'm building a FastAPI service, support_agent.py, backed by
a small SQLite database, orders.db. I need a seed script that creates
an orders table (order_id, customer_email, items, total, status,
order_date, return_window_days) and inserts at least eight realistic
fake orders with a mix of statuses: shipped, delivered, delivered
eight days ago (past a 7-day return window), refunded.

Instruction: Write seed_db.py to create and populate orders.db, and a
look_up_order(order_id=None, email=None) function in db.py that
returns the matching order(s) as a plain dict, or None if nothing
matches either given field.

Format: Two files, seed_db.py and db.py, plus requirements.txt.
```

Run the seed script, then call `look_up_order` directly from a Python shell against a real order ID before wiring anything else in. If the lookup itself is wrong, everything built on top of it will be too.

## Stage 2: wire the model up with real tools

```
Persona: You are a Python developer building the agent loop for a
customer service tool using [Claude/GPT-4]'s native tool-calling API.

Context: db.py already has a working look_up_order function. I need
the agent's core loop: it receives a user message plus the running
conversation history, calls the model with four tools available
(look_up_order, check_return_eligibility, issue_refund,
escalate_to_human), and when the model requests a tool call, the code
executes the real Python function and returns the actual result to
the model before it produces its final reply.

Instruction: Write support_agent.py with a run_turn(history, user_message)
function implementing this loop. check_return_eligibility and
issue_refund can be stubs that return a fixed value for now,
escalate_to_human can just print and return a confirmation string.
issue_refund must hard-refuse (return an error dict, not raise) any
amount over 50 USD regardless of what the model requests, this ceiling
lives in the function itself, not just in a prompt instruction.

Format: Extend support_agent.py. Include a small __main__ block that
runs an interactive loop in the terminal for manual testing.
```

Talk to it. Ask where a real order from your seed data is. Confirm it actually calls `look_up_order` rather than guessing an answer, you should be able to see the tool call happen, not just trust the final text.

## Stage 3: the refund ceiling and escalation, for real

```
Persona: You are the same developer, now implementing the two stub
functions properly.

Context: support_agent.py's issue_refund stub already hard-refuses
anything over 50 USD. check_return_eligibility needs to actually check
the order's order_date against its return_window_days from the
database, not just return a fixed answer.

Instruction: Implement check_return_eligibility(order_id) using real data
from db.py, returning whether the order is still within its return
window and how many days are left. Implement issue_refund(order_id,
amount) so that, for eligible orders under the 50 USD ceiling, it
writes a refund record to a new refunds table and returns success;
for anything ineligible or over the ceiling, it returns a structured
reason rather than a refund, and implement escalate_to_human(reason,
summary) to write a full row (timestamp, reason, conversation summary)
to an escalations table.

Format: Extend db.py with the new tables and functions, wire them into
support_agent.py's tool list.
```

## Stage 4: watch it fail on purpose

Have a real conversation where you deliberately push past what it should handle alone: ask for a refund on an order that's ten days old, then ask again in a way that sounds like you're getting frustrated, then ask for a refund of 200 USD. Confirm three separate things happen correctly: the ineligible refund gets refused with a real reason tied to the actual return window, the over-ceiling refund gets refused by the function itself even if you phrase the request cleverly, and at least one of these paths actually triggers `escalate_to_human` with a summary that would make sense to a person picking up the conversation cold, not just "user upset."

## What verified actually looks like

Run three separate conversations end to end: one that resolves entirely on its own (checking a shipped order's status), one that correctly refuses and escalates (the ten-day-old return), and one where you feed it an order ID that doesn't exist at all and confirm it says so plainly instead of inventing plausible-sounding order details. Check the escalations table after the second conversation: the summary in it should be something you could hand to a human teammate and have them understand the situation without rereading the whole transcript. An agent that escalates with "customer wants refund" isn't actually escalating, it's just deferring the same confusion downstream.
