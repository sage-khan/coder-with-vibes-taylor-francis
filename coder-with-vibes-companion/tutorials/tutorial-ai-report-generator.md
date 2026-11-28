# Tutorial: Build an AI Report Generator

Every small business I've worked with has the same person doing the same thing on the same schedule: pulling last week's numbers into a spreadsheet, writing three sentences about what changed, and emailing it to a handful of people who skim it in under a minute. It's real work, and it's exactly the kind of real work that shouldn't need a human doing it manually every single week. This tutorial builds the thing that replaces that Friday-afternoon ritual, with one hard rule baked in from the first line of code: the numbers get computed in code, never by the model, because a report that occasionally hallucinates its own revenue figure is worse than the manual spreadsheet it's replacing.

## Requirements

The realistic client is a small business owner or operations lead who currently compiles a recurring report by hand, weekly, monthly, or quarterly, from data that already lives somewhere real: a database, a CSV export, a connected spreadsheet. The tool needs to do four concrete things:

1. **Pull the actual data** for the current period from a real source, not a hand-typed summary of it.
2. **Compute the real metrics deterministically**, totals, period-over-period change, whatever the business actually tracks, using code, not a language model, because arithmetic over real numbers is exactly the kind of task an LLM gets subtly wrong often enough that it's not worth the risk here.
3. **Generate a short narrative** explaining what the numbers mean and what changed, grounded strictly in the numbers that were already computed, not free to recalculate or invent anything.
4. **Run on a schedule** without a human kicking it off manually every period, and land the result somewhere a human actually reads it.

Definition of done: point the tool at two consecutive periods of real (or realistic sample) data with a known, deliberate change between them, a sales spike, a cost increase, and confirm the generated report both states the correct number and explains the actual change correctly, then confirm the whole thing fires automatically on a schedule without you running it by hand.

## Stack

**pandas for every number that ends up in the report**, full stop. This is the one non-negotiable decision in this whole tutorial: the LLM never computes a total, a percentage change, or an average. It only ever writes sentences about numbers that have already been computed correctly in Python. Language models are unreliable at multi-step arithmetic over real data, confident and wrong in a way that's genuinely hard to catch by skimming a paragraph of narrative text, and a report is exactly the kind of document where a wrong number does real damage before anyone notices. Keeping computation and narration as two separate, clearly bounded steps is the actual fix, not a more careful prompt asking the model to "double check its math."

**The Anthropic API for the narrative layer only**, given the pre-computed metrics as structured input, never given the raw underlying data to summarize freely. This keeps the model's job narrow: explain what these specific numbers mean, don't determine what the numbers are.

**APScheduler for the recurring run**, over a bare cron entry, because the report-generation logic and its schedule living in the same Python process makes the whole thing portable to wherever this eventually runs, a small VPS, a container, a serverless function, without depending on the host machine's own crontab being configured correctly. For a genuinely simple weekly job on a machine you already control directly, a real cron entry calling `python generate_report.py` is a perfectly reasonable simpler alternative, and I'll note where that swap happens.

**Jinja2 plus Markdown for the output format**, rendered to a `.md` file by default and optionally through a Markdown-to-PDF step (WeasyPrint) when the client specifically needs something that looks like a document rather than a chat message. Markdown first because it's the format every other tool in this book already assumes, and because a report a human can read in a text editor or a Slack message doesn't need a heavier document pipeline until someone actually asks for one.

## Architecture

```
data source (CSV / DB)  -->  load_period_data()
                                    |
                                    v
                          compute_metrics()  [pure Python, no LLM, this period + prior period]
                                    |
                                    v
                          generate_narrative()  [LLM, reads ONLY the computed metrics]
                                    |
                                    v
                          render_report()  [Jinja2 -> report.md]
                                    |
                                    v
                          APScheduler  (fires on the configured cadence)
```

The hard boundary in this diagram is the line between `compute_metrics()` and `generate_narrative()`. Everything left of that line is deterministic Python that produces the same output every time given the same data. Everything right of it is the model, and the model is never allowed to see raw data, only the numbers `compute_metrics()` already decided were correct.

## Stage 1: load the data and compute this period's real numbers

```
Persona: You are a Python developer building a data-reporting tool,
focused entirely on correctness of computation right now, not on
anything the model will eventually write.

Context: I'm building report_generator.py. Business data lives in a
CSV with columns date, revenue, new_customers, refunds. I need to
compute metrics for a given period (e.g. "the most recent 7 days")
and the immediately prior period of the same length, so I can compare
them.

Instruction: Write a compute_metrics(df, period_days) function using pandas
that returns a dict with total_revenue, new_customers, refund_rate
(refunds / (revenue + refunds)), for both the current period and the
immediately prior period of equal length, plus the percent change for
each metric between the two.

Format: One file, report_generator.py, plus a requirements.txt
pinning pandas, anthropic, apscheduler, and jinja2.
```

Run this against real (or realistic sample) data first, and check the arithmetic yourself with a calculator on at least one metric. This is the one stage in the whole tutorial where "looks plausible" isn't good enough; these are the numbers everything downstream trusts without question.

## Stage 2: write the narrative, strictly from the computed numbers

```
Persona: You are a business analyst writing the three or four
sentences that go at the top of a weekly report, the part a busy
owner actually reads.

Context: Here are this period's computed metrics and the prior
period's, plus the percent change for each, from compute_metrics():
[paste the dict]. You are not being given the underlying raw data,
only these already-correct numbers.

Instruction: Write a short narrative explaining what changed and, where you
can reasonably infer it from the numbers alone, why it might matter.
State every number exactly as given, do not round differently than
the input, do not recalculate a percentage yourself.

Format: 3-5 sentences, plain prose, no bullet points, suitable as the
opening paragraph of an email.

Instruction: If a metric's percent change is null or undefined
(e.g. the prior period had zero of something), say so plainly rather
than inventing a percentage.
```

Wire this into a `generate_narrative(metrics)` function. Test it against a period with a genuinely large swing in one direction and a stable, boring period with almost no change, and confirm the narrative's tone actually reflects that difference rather than reading the same regardless of what the numbers say.

## Stage 3: render the report

```
Persona: You are a Python developer wiring the computed metrics and
generated narrative into a shareable document.

Context: report_generator.py has metrics from Stage 1 and a narrative
string from Stage 2.

Instruction: Write a render_report(metrics, narrative, period_label) function
using a Jinja2 template that produces a Markdown report: a title with
the period label, the narrative paragraph, then a table of every
metric with its current value, prior value, and percent change.

Format: report.md written to disk, plus the Jinja2 template as a
separate .md.j2 file so the report's layout can be edited without
touching Python code.
```

Open the rendered file and read it exactly as the eventual recipient would, not as a developer checking that code ran without an error. Confirm the table's numbers match Stage 1's raw output exactly, and confirm the narrative doesn't quietly contradict a number sitting two lines below it in the same document.

## Stage 4: put it on a schedule

```
Persona: You are a Python developer adding scheduling to an existing
script.

Context: report_generator.py currently runs end to end when called
directly: load data, compute metrics, generate narrative, render
report. I want this to run automatically every Monday at 8am without
anyone starting it by hand.

Instruction: Wire the existing pipeline into an APScheduler BlockingScheduler
with a cron trigger for Monday 8am, and add a --run-now flag that
executes the pipeline immediately once, for testing, without waiting
for the schedule to fire.

Format: Extend report_generator.py. Log a timestamped line to a
report_log.txt file every time the pipeline actually runs, scheduled
or manual, so a missed run is something you can check for rather than
just something you'd eventually notice by absence.
```

**If you're running this on a machine you already control directly and don't need it portable**, a real cron entry, `0 8 * * 1 python /path/to/report_generator.py`, does the identical job with one less dependency; APScheduler earns its place specifically when this needs to run somewhere without reliable access to the host's own crontab.

## What verified actually looks like

Feed the tool two consecutive periods of data with a deliberate, known change you built into the sample data yourself, a clear revenue spike, a refund-rate jump, and confirm three things: the computed percentage in Stage 1's raw output is arithmetically correct (check it by hand), the narrative in Stage 2 states that exact same number rather than a paraphrased or re-rounded one, and the narrative's explanation of "why" actually matches the direction of the real change rather than hedging vaguely regardless of what happened. Then run `--run-now` and confirm `report_log.txt` picks up the entry, and if you have the time, let the scheduled trigger actually fire once rather than trusting the cron expression by inspection alone. A report generator that's never actually watched itself fire on schedule is a report generator you're trusting on faith.
