# Tutorial: Build an AI Observability Platform

Guardrails stop bad behavior. Observability is the different, earlier discipline of actually being able to see what happened, which matters even when nothing technically went wrong, because "the response was fine but I have no idea why the model decided that" is its own real problem once something eventually does go sideways and you need to reconstruct what happened. This is the same three-pillars argument this book's own README already gestures at for ordinary systems, logs, metrics, traces, aimed specifically at the parts of an LLM-backed system that don't show up in an ordinary application trace: which retrieved documents actually fed the prompt, which tool calls the model made and in what order, what the model's actual reasoning looked like before it acted.

## Requirements

The realistic client has an LLM-backed feature complex enough that "check the logs" no longer answers the question when something goes wrong, a RAG pipeline, an agent making multiple tool calls, a multi-step workflow. They need:

- Every request traced end to end as a single unit, not scattered log lines that have to be manually correlated by timestamp.
- Each trace showing every step: the retrieval query and what it returned, the exact prompt sent to the model, the model's raw response, any tool calls made and their results.
- Traces searchable and filterable, by user, by feature, by whether the request eventually errored, so investigating a specific bad interaction doesn't mean scrolling through everything.
- Latency broken down per step within a trace, not just a single end-to-end number, so a slow request can actually be diagnosed (was it the retrieval step, the LLM call itself, a downstream tool call) instead of just flagged as slow.

## Stack

OpenTelemetry is the real, vendor-neutral standard for distributed tracing this book's own README already points to for general observability, and it has genuine, growing support for LLM-specific span types (capturing prompt, completion, and token counts as span attributes) rather than treating an LLM call as an opaque network request. Langfuse is a real, actively maintained, and notably self-hostable LLM observability platform built specifically around this kind of tracing; for a team with the same data-residency constraints that show up elsewhere in this book, an internal client whose prompt and completion content can't leave their own infrastructure, self-hosting Langfuse is a legitimate, fast path to this whole tutorial's worth of functionality. This tutorial builds the OpenTelemetry-based version directly, both because it's genuinely instructive to see what a trace actually contains, and because a from-scratch OpenTelemetry pipeline plugs into whatever the client's existing observability stack already is, rather than requiring a new, LLM-specific tool.

## Architecture

Every request creates a root span. Each meaningful step inside it, retrieval, the LLM call itself, each tool call, creates a child span with attributes specific to that step (retrieval: query, number of results, top result's relevance score; LLM call: prompt, model, completion, token counts, latency; tool call: tool name, arguments, result). Spans export to a trace backend (Jaeger, or a hosted OpenTelemetry-compatible service) where they can be searched and viewed as a single connected trace per request.

## The build

```
Persona: You are a backend engineer adding distributed tracing to an
existing LLM pipeline using OpenTelemetry.

Context: I have a function, handle_request(user_query), that calls
retrieve_context(query), then call_llm(prompt), then optionally
call_tool(name, args) one or more times based on the model's response.

Instruction: Instrument handle_request with an OpenTelemetry root span, and
wrap retrieve_context, call_llm, and call_tool each in their own child
span. Set span attributes: for retrieval, the query and number of
results; for the LLM call, model name, token counts, and latency; for
tool calls, the tool name and arguments.

Format: An instrumented version of handle_request and its three helper
calls, plus the OpenTelemetry SDK setup code (exporter configuration
pointed at a local Jaeger instance for testing).
```

```
Persona: You are the same engineer, adding the actual prompt and
completion content to the trace, since attributes alone don't let
someone read what was actually said.

Context: The LLM call span from the previous stage has token counts and
latency but not the actual prompt or completion text.

Instruction: Add the full prompt and completion text as span attributes on the
LLM call span, with a configurable flag to redact or truncate this
content in environments where storing full request/response text isn't
allowed, defaulting to redacted for safety and requiring an explicit
opt-in to store full content.

Format: Updated instrumentation code with the redaction flag and its
default.
```

```
Persona: You are adding error handling so a failed step is visible in
the trace, not just a broken response.

Context: The instrumented handle_request from the previous stages
doesn't currently record what happens when a step raises an exception.

Instruction: Wrap each child span so that if its wrapped function raises, the
span is marked as an error span with the exception message as an
attribute, and the exception is re-raised after being recorded, so the
trace shows exactly which step failed without swallowing the actual
error.

Format: Updated instrumentation code with error handling on all three
spans.
```

## What verified actually looks like

Send a request through the full pipeline and open the resulting trace in Jaeger. Confirm you can see the retrieval step, the LLM call with its prompt and completion (or a clear redaction marker if that flag is off), and any tool calls, all as one connected trace, with a per-step latency breakdown that actually sums to something close to the total request time. Then deliberately break the retrieval step (point it at a nonexistent index) and confirm the resulting trace clearly marks that specific span as an error, with the actual exception message visible, rather than showing a generic failed request with no indication of where.
