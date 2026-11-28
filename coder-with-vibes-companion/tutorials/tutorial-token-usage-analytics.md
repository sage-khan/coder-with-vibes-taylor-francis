# Tutorial: Build a Token Usage Analytics System

Cost tracking answers "how much did we spend." A genuinely different question sits right next to it: "what's actually consuming our tokens, and is that pattern changing." A feature can be cheap in absolute dollar terms and still be worth investigating if its token usage per request has quietly tripled over a month, that's a signal something changed, a prompt got bloated, a retrieval step started pulling in too much context, well before it shows up as a real cost problem. This tutorial builds the usage-pattern side of that pair, deliberately separate from the cost-tracking dashboard tutorial in this same directory, because attribution and spend are different questions even though they share a data source.

## Requirements

The realistic client already has (or is building) basic cost tracking, and wants a deeper view specifically into usage patterns: which prompts are consuming disproportionate context, whether usage per request is trending up over time, and which specific requests are outliers worth investigating individually. Concretely:

- Token counts (input and output, tracked separately) logged per call, broken down by feature and, where available, by the specific prompt template used.
- Trend visualization: average tokens per request over time, per feature, so a slow creep is visible before it becomes a spike.
- Outlier detection: a specific call using dramatically more tokens than that feature's normal range gets flagged, not buried in an average.
- A breakdown of input token usage by source, how much is the system prompt, how much is retrieved context, how much is actual user input, since "why did this call use so many tokens" is usually answerable once you can see the breakdown instead of just the total.

## Stack

This reuses the same `llm_calls` logging table from the Cost Tracking Dashboard tutorial rather than standing up a second logging pipeline, since the raw data (token counts per call) is identical, only the analysis differs. The new piece is a `token_breakdown` column set (or a related table) that records the token count contributed by each component of the prompt, system instructions, retrieved context, user input, which requires the application code to report that breakdown at call time rather than just the final total. Python with pandas for the trend and outlier analysis, since this is exploratory, ad hoc analysis work more than a fixed dashboard, matching the actual way a team investigates a usage anomaly.

## Architecture

Every call already logs to `llm_calls` (from the cost-tracking tutorial). This adds a `token_components` table (call_id, component_name, token_count) so a single call can report "system_prompt: 200, retrieved_context: 1400, user_input: 50" instead of one opaque total. A scheduled job computes rolling 7-day average tokens-per-request per feature and flags any feature whose current average is more than a configured multiple of its own 30-day baseline, a genuine trend detector rather than a fixed threshold, since "normal" usage differs wildly by feature.

## The build

```
Persona: You are a backend engineer extending existing call
instrumentation to break down token usage by component.

Context: I have a function that builds a prompt from three parts:
system instructions, retrieved context (for RAG-backed features), and
user input, then calls the LLM. The existing call_llm wrapper logs a
single total input_tokens value.

Instruction: Modify the prompt-building function to also return a breakdown
dict, e.g. {"system_prompt": 200, "retrieved_context": 1400,
"user_input": 50}, computed by tokenizing each component separately
before concatenation. Write these to a token_components table linked
to the call's id in llm_calls.

Format: schema.sql addition for token_components, and the updated
prompt-building and logging code.
```

```
Persona: You are the same engineer, building the trend detector.

Context: llm_calls now has enough history to compute trends, and
token_components exists for the breakdown.

Instruction: Write a Python script, usage_trend_report.py, using pandas, that
computes each feature's rolling 7-day average total tokens per
request, compares it against that feature's own trailing 30-day
baseline average, and flags any feature where the 7-day average
exceeds 1.5x its baseline.

Format: usage_trend_report.py, printing a table of feature, 7-day avg,
30-day baseline, and a flagged column.
```

```
Persona: You are adding outlier detection for individual calls, not
just feature-level trends.

Context: usage_trend_report.py handles the feature-level trend. Now I
need to catch individual anomalous calls.

Instruction: Extend usage_trend_report.py with a second function that, for a
given feature, computes the mean and standard deviation of
tokens-per-request over the last 7 days, and lists any individual call
more than 3 standard deviations above the mean, along with its
token_components breakdown so it's immediately clear what drove the
outlier.

Format: Updated usage_trend_report.py with the outlier function and
its own section in the printed report.
```

## What verified actually looks like

Feed the system a normal week of realistic traffic, then deliberately send one request with an unusually large retrieved-context payload, ten times a typical call's size. Confirm the outlier detector flags that specific call and that its `token_components` breakdown correctly shows `retrieved_context` as the dominant contributor, not just a large total. Then simulate a genuine trend, gradually increasing average context size over several days, and confirm the trend detector flags the feature once its 7-day average crosses the 1.5x threshold, not before and not never.
