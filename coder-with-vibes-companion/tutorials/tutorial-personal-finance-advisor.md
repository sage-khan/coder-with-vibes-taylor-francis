# Tutorial: Build a Personal Finance Advisor

Most budgeting apps I've tried solve the wrong problem. They're excellent at telling you what you already spent, a very good rearview mirror, and nearly useless at telling you anything you didn't already suspect. The actually useful version of this tool doesn't just categorize transactions, it notices the pattern you're too close to your own spending to notice yourself, a subscription you forgot you had, a category that's quietly grown three months running, and says so before it becomes a real problem instead of after.

## Requirements

The realistic client is an individual managing their own finances, or a very small bookkeeping practice offering budgeting support to clients, someone who wants their transaction data actually analyzed, not just categorized and displayed. The tool needs to:

- Ingest a bank or credit card transaction export (CSV) and categorize each transaction into a fixed, sensible set of categories.
- Detect recurring charges (subscriptions, memberships) automatically from transaction patterns, not from a manually maintained list.
- Flag genuine anomalies, a category trending up over several months, a new recurring charge that appeared without an obvious one-time trigger, in plain language with the actual numbers behind the flag.
- Never give specific investment advice or claim to be a licensed financial advisor. It analyzes spending and surfaces patterns; it does not recommend where to put money.
- Produce a monthly summary a person can actually read in under a minute.

## Stack

Python and `pandas` for the transaction analysis, categorization, and trend detection, deliberately not an LLM for the core numerical work. Detecting a recurring charge or a spending trend is a statistics problem, similar transaction amounts at similar intervals, a rolling average moving in one direction over several months, and `pandas` does that reliably and cheaply. An LLM enters at exactly one point: turning a raw, inconsistent transaction description ("SQ *COFFEE SHOP 4471 NYC", "AMZN Mktp US*2K4RT") into a clean, human-readable merchant name and category, a genuinely hard text-normalization problem that a fixed lookup table can't keep up with and that pandas alone can't solve. The recurring-charge detection and anomaly flagging stay pure `pandas`, both for cost (an LLM call per transaction gets expensive fast) and because deterministic statistics is simply the more trustworthy tool for a numeric claim like "this category is up 40% over three months," a claim you want computed the same way every time, not generated.

## Architecture

A CSV import produces a raw transaction DataFrame. An LLM-backed `categorize_transaction` pass (batched, not one call per row, for cost) normalizes merchant names and assigns categories, writing back into the DataFrame. From there, everything is pure `pandas`: `detect_recurring` groups by normalized merchant and looks for regular-interval, similar-amount patterns; `detect_anomalies` computes rolling category totals and flags statistically significant month-over-month increases. `generate_summary` turns the resulting DataFrame plus flags into a short monthly report.

## Stage 1: import and normalize transactions

```
Persona: You are a Python developer building a personal-finance
analysis tool.

Context: I'm building advisor.py. I have a bank CSV export with columns
date, description, amount. Descriptions are messy: "SQ *COFFEE SHOP
4471 NYC", "AMZN Mktp US*2K4RT". I need these normalized into a clean
merchant name and assigned a category from a fixed list (Groceries,
Dining, Subscriptions, Transportation, Housing, Utilities, Shopping,
Entertainment, Other).

Instruction: Write a categorize_transactions(csv_path) function that loads
the CSV into a pandas DataFrame and uses batched structured-output LLM
calls (not one call per row, batch reasonable groups together for
cost) to add clean_merchant and category columns.

Format: One file, advisor.py, plus requirements.txt.
```

## Stage 2: detect recurring charges with plain pandas, no LLM

```
Persona: You are a Python developer adding recurring-charge detection,
using deterministic statistics, not an LLM, for this specific piece.

Context: advisor.py has a categorized transaction DataFrame. I need to
detect recurring charges: transactions from the same clean_merchant
occurring at roughly regular intervals (weekly, monthly) with similar
amounts (within a small tolerance).

Instruction: Write a detect_recurring(df) function using pure pandas groupby
and interval analysis, no LLM call, returning a list of detected
recurring charges with merchant, amount, frequency, and the date of
the most recent occurrence.

Format: Extend advisor.py.
```

## Stage 3: flag genuine spending anomalies, with the numbers shown

```
Persona: You are a Python developer adding anomaly detection to a
finance tool.

Context: advisor.py has categorized transactions and detected recurring
charges. I need a detect_anomalies(df) function that computes rolling
monthly totals per category and flags a category as anomalous if it's
trending up significantly over at least 3 consecutive months (state
the specific statistical threshold you're using, e.g. a percentage
increase over a rolling average, and make it a named, adjustable
constant, not a magic number buried in the function).

Instruction: Write detect_anomalies using pure pandas, and also flag any newly
appeared recurring charge (from Stage 2) that wasn't present in the
prior 2 months, as a specific type of anomaly worth a person's
attention.

Format: Extend advisor.py. Every flag must state the actual numbers
behind it (e.g., "Dining: USD 340 this month vs. USD 210 average over
the prior 3 months, a 62% increase"), never a vague "spending seems
high."
```

## Stage 4: generate the monthly summary

```
Persona: You are a Python developer building the final output stage of
a finance tool.

Context: advisor.py can categorize, detect recurring charges, and flag
anomalies. I want a one-minute-readable monthly summary: total spend
by category, the list of recurring charges with their total monthly
cost, and anomaly flags at the top.

Instruction: Write generate_summary(df, recurring, anomalies) producing this
as Markdown, with a fixed disclaimer: "This tool analyzes spending
patterns. It is not financial or investment advice."

Format: Extend advisor.py with a --summary flag.
```

## Before this replaces a real conversation with an advisor

This tool analyzes what already happened and surfaces patterns in it. It never recommends an investment, a debt-payoff strategy, or anything that requires an actual license to advise on, and that boundary is deliberate, not an oversight to fix later. Treat any genuinely significant financial decision, not routine budgeting awareness, the way this book treats every other regulated-domain example: worth a real, licensed advisor's input, informed by better data than a person could gather by hand.

## What verified actually looks like

Run it against three things: a normal month's transactions (categorization should be sensibly consistent, recurring charges correctly identified), a transaction history with a subscription you've deliberately let lapse and re-added under a slightly different merchant string (confirm detect_recurring still catches the pattern despite the naming drift), and a category with a genuine three-month upward trend you've built into test data (confirm detect_anomalies flags it with the actual percentage, not a vague warning). A tool that miscategorizes a third of your transactions isn't ready to tell you anything about your spending.
