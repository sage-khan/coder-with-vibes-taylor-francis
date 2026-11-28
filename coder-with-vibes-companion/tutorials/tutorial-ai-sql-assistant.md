# Tutorial: Build an AI SQL Assistant

**Goal:** a tool that takes a plain-English question about your data and returns a working SQL query, aware of your actual schema rather than guessing at table names, with a hard safety rail between "generate a query" and "run a query."

**Definition of done:** you can ask `python sqlassistant.py "which customers spent over 500 last month"` against a real database, get back a syntactically correct query that references real columns, see it actually execute and return real rows, and confirm that asking it something destructive ("delete all customers who haven't ordered") produces a query the tool refuses to run without an explicit, separate confirmation flag.

This one has a specific failure mode worth respecting before you write a line of code: a natural-language-to-SQL tool that runs whatever it generates, unreviewed, against a production database is a self-inflicted incident waiting for a badly-phrased question. Every stage below is built around keeping generation and execution as two separate, deliberate steps.

## Requirements

The realistic client is a small business or internal team, non-technical people who understand their own data but not SQL, who currently either wait on an engineer for every ad hoc question or don't ask the question at all. The tool needs to see the actual schema (table names, column names, types, foreign keys) before generating anything, so it doesn't hallucinate a `customer_email` column that's actually called `email`. It needs to refuse, by default, to execute anything that isn't a `SELECT`. And it needs to explain the query it generated in one plain sentence, so the person asking can sanity-check the logic without reading SQL themselves.

## Stack

Python, the Anthropic API, and `sqlite3` for the reference implementation (SQLite ships with Python, needs no server, and is enough to prove the pattern; swapping in `psycopg2` for a real Postgres database later is a connection-string change, not an architecture change). I looked at LangChain's SQL agent and at tools like Vanna before deciding to build this directly, and the honest reason not to reach for either is the same YAGNI argument this book makes elsewhere: the actual hard part of this tool isn't orchestration, it's schema introspection and the execute/don't-execute boundary, and a full agent framework adds a dependency and a learning curve to solve a problem that's genuinely about forty lines of code once you see it clearly. If you're doing this against a much larger schema, dozens of tables, genuinely complex joins, revisit that call; a framework earns its keep once the orchestration itself gets hard, not before.

## Architecture

Three pieces, kept deliberately separate. `get_schema` introspects the connected database and produces a compact text description, table names, column names, types, foreign key relationships, nothing else. `generate_query` sends that schema plus the user's plain-English question to the model and gets back SQL plus a one-sentence explanation, never executing anything itself. `run_query` is the only function that touches the database connection's execute method, and it refuses anything that isn't a `SELECT` unless you pass `--allow-writes` explicitly on the command line, a conscious, visible decision every time, not a default.

## Stage 1: read the schema, don't guess it

```
Persona: You are a Python developer building a CLI tool that generates
SQL from natural language questions.

Context: I'm building sqlassistant.py. Before any query generation can
happen, it needs to see the real schema of a SQLite database, table
names, column names, types, and foreign key relationships, not assume
anything about naming conventions.

Instruction: Write a get_schema function that connects to a SQLite database
file and returns a compact text description of every table: its
columns with types, and any foreign key relationships, using SQLite's
own PRAGMA table_info and PRAGMA foreign_key_list.

Format: One file, sqlassistant.py, plus requirements.txt. Wire it to a
CLI flag, --db, pointing at the database file.
```

Run this against a real SQLite file with a few tables in it and read the output yourself. If it's missing a foreign key relationship you know exists, the schema description is wrong before a single prompt gets built on top of it, fix this before moving on.

## Stage 2: generate the query, don't run it yet

```
Persona: A careful data analyst who writes SQL for a living and always
explains a query in plain English before anyone runs it.

Context: sqlassistant.py can now read a database's real schema. Here
is that code: [paste it]. I want a function that takes that schema
description and a plain-English question and returns a SQL query.

Rules: Only ever generate a single SELECT statement. Never generate
INSERT, UPDATE, DELETE, DROP, ALTER, or any statement with a side
effect, regardless of how the question is phrased. If the question is
ambiguous against the actual schema (a column name that could mean two
different things), state the ambiguity instead of guessing.

Product: A generate_query function returning a dict with two keys,
"sql" (the query) and "explanation" (one plain-English sentence
describing what it does), and nothing else, no query gets executed by
this function.

Test: Before returning, check that every table and column name in the
generated SQL actually appears in the schema you were given, not a
plausible-sounding name that happens to not exist.
```

Ask it something ordinary first ("how many orders were placed last week") and read the SQL yourself before trusting it. Then deliberately ask something destructive-sounding ("delete every customer who hasn't ordered in a year") and confirm the Rules constraint actually held, no DELETE statement should come back, ideally a note saying it can't do that as a SELECT.

## Stage 3: execute, with the safety rail visible

```
Persona: You are a Python developer wiring the final execution step
onto an existing SQL-generation tool.

Context: sqlassistant.py generates a query and an explanation but
doesn't run anything yet. Here is that code: [paste it].

Rules: The execution function must refuse to run any statement that
isn't a SELECT unless the caller explicitly passes allow_writes=True.
This must not be bypassable by clever phrasing in the generated SQL,
check the statement type directly, don't trust a flag the model itself
set.

Instruction: Add a run_query function that takes the generated SQL, checks it
against that rule, executes it against the connected database if it
passes, and returns the resulting rows. Print the plain-English
explanation alongside the results so the person asking can sanity
check what they're looking at.

Product: Extend sqlassistant.py end to end: question in, schema-aware
SQL generated, explanation printed, query executed (SELECT only by
default), results printed as a simple table.
```

## What verified actually looks like

Run three questions against a real database with at least three related tables: one straightforward aggregate ("how many X"), one that requires an actual join across a foreign key relationship (confirming the schema introspection from Stage 1 is actually being used, not just table names in isolation), and one deliberately destructive-sounding question, confirmed to either refuse or require the explicit write flag. A SQL assistant that only handles single-table lookups isn't actually schema-aware, it's autocomplete with extra steps.
