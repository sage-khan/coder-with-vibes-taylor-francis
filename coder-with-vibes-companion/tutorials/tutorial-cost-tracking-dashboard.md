# Tutorial: Build a Cost Tracking Dashboard

The bill arrives at the end of the month as one number from your LLM provider, and that number tells you nothing about which feature, which team, or which customer actually drove it. I've watched that exact gap turn into a real argument between two teams, each convinced the other's feature was the expensive one, with no data on either side to settle it. A cost tracking dashboard exists to make that argument boring: every call gets attributed, and the number stops being a mystery.

## Requirements

The realistic client runs several LLM-backed features across a couple of teams, and finance is asking for a monthly cost breakdown the engineering team currently can't produce without manually parsing provider invoices. They need:

- Every LLM call logged with enough detail to compute its actual cost: model used, input tokens, output tokens, and which feature or team it belongs to.
- A running cost total, queryable by day, by feature, and by team, not just a single cumulative number.
- Alerting when a specific feature's spend crosses a threshold within a time window, so a runaway loop or an unexpectedly popular feature gets caught in hours, not at the end of the billing cycle.
- A dashboard a non-engineer (a finance lead, a product manager) can actually read without needing to query a database directly.

## Stack

Helicone is a real, existing observability platform built specifically for this, LLM call logging with built-in cost calculation, and it's a legitimate buy-not-build choice for a team comfortable routing calls through a third party. This tutorial builds the self-hosted version instead, because the same client-data-residency concern that shows up elsewhere in this book, a client whose policy won't allow request content leaving their own infrastructure, applies just as much to cost tracking as it does to prompt storage.

TimescaleDB (Postgres with a time-series extension) for the log store, since cost data is fundamentally time-series data and Timescale gives you efficient time-bucketed aggregation without a separate specialized database. Grafana for the dashboard itself, since it connects directly to Postgres/Timescale and is the same tool this book's own README already points to for metrics visualization elsewhere, no reason to introduce a second charting tool just for this.

## Architecture

A lightweight logging wrapper around every LLM call writes one row per call to a `llm_calls` table: timestamp, model, input_tokens, output_tokens, feature_tag, team_tag. A separate `model_pricing` table holds the current per-model price per 1k input/output tokens, updated manually as providers change pricing (no library tracks this reliably, so this has to be an explicit, maintained table). A view joins the two to compute cost per call, and Grafana queries that view directly for the dashboard panels.

## The build

```
Persona: You are a backend engineer adding cost-tracking instrumentation
to existing LLM calls.

Context: I have a call_llm(prompt, feature_tag, team_tag) function used
across several features. I need every call logged with enough detail
to compute cost later.

Instruction: Write a Postgres schema for an llm_calls table (id, timestamp,
model, input_tokens, output_tokens, feature_tag, team_tag) and a
model_pricing table (model, price_per_1k_input, price_per_1k_output,
effective_date). Then wrap call_llm so every call inserts a row into
llm_calls using the actual token counts returned by the API response.

Format: schema.sql and the updated call_llm wrapper in Python.
```

```
Persona: You are the same engineer, building the cost aggregation.

Context: llm_calls and model_pricing tables exist and are being
populated.

Instruction: Write a SQL view, llm_costs, that joins llm_calls to the
currently-effective row in model_pricing for each call's model, and
computes cost = (input_tokens/1000 * price_per_1k_input) +
(output_tokens/1000 * price_per_1k_output) per row.

Format: A migration adding the view, plus three example queries: total
cost by day, total cost by feature_tag, total cost by team_tag over the
last 30 days.
```

```
Persona: You are adding the threshold alert, since a dashboard nobody
watches in real time doesn't catch a runaway cost spike fast enough.

Context: The llm_costs view from the previous stage exists.

Instruction: Write a script, cost_alert_check.py, that queries llm_costs for
each feature_tag's total cost over the last hour, compares it against a
configured per-feature threshold, and sends a Slack webhook alert if
any feature exceeds its threshold. Design it to run on a 15-minute
schedule via cron.

Format: cost_alert_check.py, a thresholds.yaml config file, and a note
on the cron schedule to add.
```

## What verified actually looks like

Generate a burst of calls tagged to one specific feature, deliberately enough to cross a low test threshold, and confirm the Slack alert actually fires within one 15-minute cycle, not just that the query would theoretically return the right number. Then check the Grafana dashboard and confirm the per-feature cost panel reflects that same burst. Finally, update a price in model_pricing and confirm historical costs for calls before that date don't retroactively change, only new calls should use the new price, matching the effective_date column's whole purpose.
