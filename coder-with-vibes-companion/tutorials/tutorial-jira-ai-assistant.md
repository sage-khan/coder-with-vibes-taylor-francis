# Tutorial: Build a Jira AI Assistant

An engineering lead I'd actually want as a client doesn't need Jira explained to them, they need relief from it: a backlog with hundreds of open issues, a standup that eats twenty minutes summarizing what's actually moved, and a stale-issue problem nobody has time to audit by hand. This tutorial builds the assistant that does the boring parts of that job.

## Requirements

The realistic client is an engineering team lead managing a Jira project with real backlog sprawl. Concrete capabilities:

- Answer a plain-English question about the current state of work ("what's blocked in the current sprint") by translating it into a real Jira query, not by guessing from memory.
- Summarize a sprint's issues into a standup-ready digest: what moved, what's stuck, what's new.
- Flag issues that look stale, no update in a defined number of days, at a priority level that should have seen movement by now.
- Draft a new issue from a plain-English bug report, submitted as a real Jira issue but always landing in a fixed "Needs Triage" status so nothing skips human review.

Done means: a team lead asks a real question about their real backlog and gets an answer that traces back to actual issues, not invented ticket numbers or a plausible-sounding guess at sprint velocity.

## Stack

**The Jira Cloud REST API with JQL (Jira Query Language) as the actual retrieval mechanism, not a vector index.** This is a deliberately different architecture from the Notion and Confluence tutorials in this same directory, and the difference is the actual lesson: issue data is already highly structured, status, assignee, priority, sprint, labels, so a natural-language question translated into a real JQL query is both more accurate and far cheaper than embedding every issue and hoping semantic similarity finds the right one. Chapter 20's database decision table makes exactly this call for structured versus unstructured data, and this project is where that decision shows up in a prompting context instead of a storage one.

**API token plus account email as Basic Auth over HTTPS**, the same internal-tool authentication path as the Confluence tutorial, appropriate for a single company's own Jira instance rather than a distributed, multi-tenant app.

## Architecture

A natural-language question gets translated by the model into a JQL query, constrained by an explicit allowlist of fields and projects the translator is permitted to filter on, so it can't wander into projects or fields outside the tool's intended scope. The generated JQL runs against the real Jira API, and the results, real issues with real fields, get summarized into the answer. The stale-issue flag and the standup digest are separate, scheduled queries with their own fixed JQL templates rather than freehand model-generated queries, since those are recurring, well-defined jobs that don't need to be reinvented by the model every single run. Issue creation is a distinct, explicit write action, and it always lands in a fixed status precisely so a human reviews it before it enters the real workflow.

## Stage 1: auth and a first real query

```
Persona: You are a Python developer building a Jira integration.

Context: I have a Jira Cloud API token and the account email it
belongs to, for one specific Jira Cloud site.

Instruction: Write a smoke-test script that runs a fixed JQL query
(project = "ENG" ORDER BY updated DESC) against the /rest/api/3/search
endpoint and prints the first 10 issues, key and summary.

Format: main.py, requirements.txt, a .env.example (never the token
itself).
```

## Stage 2: natural-language to JQL, with a fence around it

```
Persona: You are a Python developer building a natural-language query
translator, using the SCRIPT framework from Appendix A because this
step generates a real query against real production data.

Situation: I have working Jira API access. I need to translate a
plain-English question into a valid JQL query the assistant can
actually run.

Cast: A careful Jira power user who writes precise, narrowly scoped
queries, not a user who'd rather cast a wide net and filter later.

Rules: Only reference these fields: project, status, assignee,
priority, sprint, labels, updated. Only query these projects: [list].
Never generate a query containing an ORDER BY on anything other than
updated or created. Never write a query that would return more than
100 issues without an explicit user request for "all."

Input: The plain-English question, plus the fixed field/project
allowlist above.

Product: A single JQL string, plus a one-sentence plain-English
restatement of what the query actually searches for, so a human can
sanity-check it before it runs.

Test: Before returning, confirm every field and project name used in
the generated JQL actually appears in the allowlist, not just
something that sounds plausible.
```

Run the translator against five or six real questions you'd actually ask about your own backlog, and read the generated JQL yourself before trusting it to run unattended.

## Stage 3: the standup digest and the stale-issue flag

```
Persona: You are a Python developer building two fixed, recurring
reports on top of working Jira access.

Context: I need two specific, scheduled queries, not freehand
translation: a standup digest (issues updated in the last 24 hours in
the active sprint, grouped by moved-to-done, still-in-progress, and
newly-created), and a stale-issue flag (issues at Highest or High
priority with no update in more than 5 days).

Instruction: Write digest() and stale_flag() functions, each using a fixed
JQL template with parameters, not model-generated JQL, and format each
into a short, readable summary.

Format: Extend the project with reports.py, runnable as a scheduled
job (cron or GitHub Actions) that posts the output somewhere the team
actually reads it, Slack or email.
```

## Stage 4: draft issue creation, fenced to Needs Triage

```
Persona: You are a Python developer adding a scoped write action.

Context: I want to create a real Jira issue from a plain-English bug
report, but it must always be reviewable before it enters the actual
workflow.

Instruction: Write a create_draft_issue(description) function that extracts a
title, description, and suggested labels from the plain-English input,
and creates the issue via the API with status forced to "Needs
Triage" regardless of what the project's default status would
otherwise be.

Format: Extend the project with a create_draft_issue() function and a
CLI command distinct from the query commands above.
```

## What verified actually looks like

Ask it a question about your real current sprint and check the answer against what you already know to be true from looking at the board yourself. Read five or six generated JQL queries before trusting the translator unattended, confirm none of them reach outside the allowlisted fields or projects. Run the stale-issue flag against a project you know has a genuinely stale ticket in it and confirm it actually gets caught. Create a draft issue and confirm, in Jira itself, that it landed in Needs Triage and not directly in the active sprint.
