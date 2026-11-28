# Tutorial: Build an AI Financial Analyst

**Goal:** a tool that reads a real, messy spreadsheet, a profit-and-loss statement, a balance sheet, whatever a small business actually has lying around, and produces plain-English insights, real charts, and a simple forecast, without ever inventing a number that isn't actually in the source data.

**Definition of done:** you can point it at a real (or realistic sample) twelve-month P&L spreadsheet and get back a narrative that's entirely traceable to numbers actually present in the file, a chart of the real trend, and a forecast built with a named, reproducible method, not a number the model made up. You've also fed it a spreadsheet with a deliberate data problem, a formula error, a duplicated row, and confirmed it flags the anomaly instead of quietly incorporating the wrong number into its own insight.

## Requirements

The realistic user is a small business owner or a freelance bookkeeper without a dedicated analyst on staff, someone who has real spreadsheets and real questions ("is this month actually better than last month, and by how much") but no one to ask. The tool has to handle a spreadsheet the way real ones actually look: multiple sheets, a header row that isn't quite where you'd expect, inconsistent capitalization, the occasional merged cell. It must never state a number in its narrative that isn't actually traceable back to the source file; a financial tool that hallucinates a revenue figure is worse than useless, it's actively dangerous to whoever trusts it. And it needs to keep "here's what your actual numbers show" clearly separate from "here's a forecast," since those are different kinds of claim and conflating them is exactly how a business owner ends up making a real decision on a guess dressed up as a fact.

## Stack

Python, `pandas` and `openpyxl` for actually reading and normalizing the spreadsheet, and the Anthropic API for exactly one job: writing the plain-English narrative around numbers that have already been computed in code. This split matters more than it might look like at first: large language models are unreliable at doing real arithmetic across many rows of a spreadsheet, and asking one to "calculate the month-over-month change" directly from pasted spreadsheet text is asking it to do the one thing it's genuinely bad at. So the actual math, every percentage, every trend line, every forecasted number, gets computed in pandas, deterministically, the same way every time. The model only ever sees numbers that are already correct and is explicitly barred from inventing or "correcting" any of them itself. For the forecast specifically, use a simple, named, fully deterministic statistical method (a linear trend fit on the trailing months, computed with `numpy.polyfit` or equivalent) rather than asking the model to eyeball a trend, for the identical reason. `matplotlib` handles the charts.

## Architecture

Four stages, each doing exactly one job. `extract` reads every sheet in the workbook into a normalized pandas DataFrame, handling a header row that isn't row one and inconsistent column naming. `analyze` computes real metrics purely in code: month-over-month revenue change, gross margin, burn rate, whatever the specific spreadsheet supports; this stage never touches the LLM. `forecast` runs the named statistical method against the real historical numbers and produces both a number and a chart; also entirely code, no model involved. `narrate` is the only stage that calls the Anthropic API, and it receives only the already-computed output of the previous three stages as its Input, explicitly barred by a Rule from stating any number not present in that Input verbatim.

## Stage 1: extract and normalize a real spreadsheet

```
Persona: You are a Python developer building a financial-analysis
tool.

Context: I'm building analyst.py. The input is a real .xlsx workbook,
possibly multiple sheets, with a header row that might not be the
first row and column names that vary in capitalization and spacing
across real files.

Instruction: Write an extract function that loads every sheet with pandas and
openpyxl, detects the actual header row (the first row where most
cells look like column labels rather than data), normalizes column
names (lowercase, stripped whitespace), and returns a dict of
{sheet_name: DataFrame}. Print a clean summary of what was found
(sheet names, row counts, detected column names) so you can eyeball
whether the extraction actually got the real structure right.

Format: analyst.py, requirements.txt (pandas, openpyxl, numpy,
matplotlib, anthropic).
```

Run it against a real, messy workbook first and manually check the printed summary against what you know the file actually contains. Don't move on until extraction is trustworthy; every later stage is only as correct as this one.

## Stage 2: compute real metrics, entirely in code

```
Persona: You are a Python developer adding financial calculations to
an existing analysis tool.

Context: [paste current analyst.py]. Extraction now produces clean
DataFrames. I need actual metrics computed, in code, not by an LLM:
month-over-month revenue change, gross margin (if cost-of-goods data
exists), and a simple burn rate (if expense data exists).

Instruction: Write an analyze function that computes these metrics with
pandas, handling a missing column gracefully (skip that specific
metric rather than crashing the whole run), and returns a structured
dict of {metric_name: value_or_series}.

Format: Updated analyst.py. No LLM calls anywhere in this function.
```

Manually verify at least three of the computed numbers against the raw spreadsheet by hand or in a separate tool, exactly the same discipline as trusting any agent's self-report: check it against independent evidence before you build the next stage on top of it.

## Stage 3: forecast with a named, deterministic method

```
Persona: You are a Python developer adding a forecast to an existing
financial-analysis tool.

Context: [paste current analyst.py]. I want a simple, reproducible
forecast, not a black-box guess.

Instruction: Write a forecast function that fits a linear trend
(numpy.polyfit, degree 1) to the trailing 6 months of revenue, states
that method by name in its output, projects the next 3 months, and
plots the historical and forecasted values on one matplotlib chart
saved to disk. No randomness anywhere; the same input must always
produce the same output.

Format: Updated analyst.py, plus a saved forecast.png.
```

## Stage 4: narrate, with a hard rule against inventing numbers

```
Persona: You are a Python developer adding the narrative layer to an
existing financial-analysis tool, using the SCRIPT framework from
Appendix A because this prompt is generating something a real business
decision might get made from.

Context: analyze and forecast now produce real, verified numbers.
Here's their combined output: [paste a sample]. This is the only stage
that calls an LLM.

Instruction: Build a SCRIPT prompt. Situation: this is a small business's own
financial data, and the narrative is meant to be read by the owner
directly, not a finance professional. Cast: a plain-spoken financial
analyst who explains numbers rather than a formal report generator.
Rules: never state a number that is not present verbatim in the Input;
if asked to explain an anomaly the given data doesn't actually explain,
say so rather than guessing a plausible-sounding cause. Input: the
exact structured output from analyze and forecast, nothing else.
Product: three to five plain-English sentences highlighting what
actually changed and why it matters. Test: before returning, confirm
every number mentioned appears verbatim in the Input.

Format: Updated analyst.py with a narrate function that builds and
sends this prompt.
```

## Stage 5: test the failure mode on purpose

Build a small test spreadsheet with a deliberate problem, a duplicated month, a cell with an obvious formula error producing an impossible number, and run the full pipeline against it.

If `analyze` silently produces a wrong metric because of the bad input, that's the actual failure to fix, add a sanity check (a month-over-month change beyond, say, 500% almost always means a data problem, not real performance) that flags the anomaly back to the user instead of quietly feeding a wrong number into the narrative stage.

## What verified actually looks like

Run the full pipeline against a real or realistic twelve-month P&L. Confirm every number in the narrative output can be found, verbatim, in the analyze and forecast stage's own output, no exceptions. Confirm the forecast is genuinely reproducible: running it twice on the same file produces identical numbers. And confirm the deliberately broken test spreadsheet from Stage 5 actually gets flagged rather than silently producing a confident, wrong insight, since that specific failure is the one this entire tool exists to prevent.
