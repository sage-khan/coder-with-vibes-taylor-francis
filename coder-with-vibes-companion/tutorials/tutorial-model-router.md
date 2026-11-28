# Tutorial: Build a Model Router

Every team I've watched adopt more than one LLM provider hits the same realization eventually: routing every single request to your most capable, most expensive model is exactly the "always give the AI more freedom" default this book keeps warning against, applied to model choice instead of agent permissions. A model router is the fix, sending simple, well-defined requests to a fast, cheap model and reserving genuine reasoning-heavy or high-stakes requests for the expensive one, the same triage judgment Chapter 16 already taught you to make by hand, built into infrastructure instead of left to whoever happens to be writing the call that day.

## Requirements

The realistic client runs several distinct LLM-backed features (a simple FAQ classifier, a complex multi-step research assistant, a code review tool) currently all pointed at the same single, expensive model out of convenience rather than deliberate choice. They need:

- A routing layer that sits between the application and the actual model calls, so switching which model handles a given request type doesn't require touching application code.
- A routing policy based on the actual task, not a global setting, classification and simple extraction go to a cheap, fast model; multi-step reasoning and anything customer-facing where quality really matters goes to a more capable one.
- Support for at least two distinct providers (not just two models from the same vendor), since a genuine cost or capability advantage often comes from a different provider entirely, and a routing layer that only switches models within one vendor's lineup isn't solving the real problem.
- A fallback path: if the primary model for a given route is unavailable or rate-limited, the router retries against a secondary model rather than failing the request.
- Visibility into which model actually handled each request, logged alongside the response, so the routing policy itself can be reviewed and tuned later.

## Stack

LiteLLM is a real, actively maintained open-source library that already provides a single, unified calling interface across OpenAI, Anthropic, Google, and most other major providers, translating each one's distinct API into one consistent call shape. Building that translation layer yourself would be pure reinvention, so this tutorial adopts LiteLLM for that part outright, the same "don't build what you can adopt" judgment this book keeps coming back to. What LiteLLM does not do for you is decide *which* model a given request should go to, that routing policy is inherently specific to your own features and cost tolerance, and that's the actual piece this tutorial builds.

## Architecture

A `route_config.yaml` maps named task types (`classification`, `extraction`, `reasoning`, `customer_facing`) to a primary model and a fallback model, expressed in LiteLLM's own model-naming convention so the same config works across providers. A thin `route(task_type: str, messages: list) -> str` function loads that config, calls LiteLLM with the primary model, catches provider errors and retries against the fallback, and logs which model actually served the request. Application code calls `route("classification", messages)` instead of hardcoding a specific model anywhere.

## The build

```
Persona: You are a backend engineer building a routing layer on top of
an existing multi-provider LLM library.

Context: I'm using LiteLLM, which already lets me call
litellm.completion(model="gpt-4o-mini", messages=[...]) or
litellm.completion(model="claude-3-5-haiku", messages=[...]) with the
same call shape regardless of provider. I need a routing policy on top
of this, not a new calling interface.

Instruction: Write a route_config.yaml with four task types (classification,
extraction, reasoning, customer_facing), each mapping to a primary and
fallback model name in LiteLLM's format. Then write a route(task_type,
messages) function that loads this config, calls litellm.completion
with the primary model, and on any exception, retries once with the
fallback model.

Format: route_config.yaml and router.py.
```

```
Persona: You are the same engineer, adding logging so the routing
policy itself can be reviewed later.

Context: router.py from the previous stage exists.

Instruction: Extend route() to log, for every call, the task_type, which
model actually served it (primary or fallback), the token count, and
the latency. Write this to a structured log line, not print statements.

Format: Updated router.py with the logging added inline, plus a short
note on what fields the log line contains.
```

```
Persona: You are adding a cost-awareness check, since a routing table
that never gets revisited drifts out of date as pricing changes.

Context: router.py logs which model served each call.

Instruction: Write a small script, route_cost_report.py, that reads the
structured logs from the previous stage over a given time window and
prints total calls and estimated cost per task_type, using a
model-name-to-price-per-1k-tokens lookup table.

Format: route_cost_report.py plus the price lookup table as a
constant, with a comment noting it needs manual updates as provider
pricing changes, since no library reliably tracks this automatically.
```

## What verified actually looks like

Send a simple classification request and confirm the log shows it routed to the cheap model. Send a request tagged `reasoning` and confirm it routed to the capable one. Then simulate the primary model being unavailable (an invalid API key or a deliberately wrong model name for one route) and confirm the request still succeeds via the fallback, logged as such, rather than failing outright. Finally run the cost report and confirm the numbers roughly match what you'd expect given the actual mix of task types you sent, if they don't, the price lookup table is stale.
