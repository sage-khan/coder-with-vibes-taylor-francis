# Tutorial: Build an AI GitHub Assistant

**Goal:** a GitHub Action that gives first-pass triage on new issues and pull requests, applying real existing labels, generating a review checklist, and flagging when code changed but the docs that usually go with it didn't, all posted as a clearly-labeled bot comment. This is a different surface from this directory's AI Code Reviewer tutorial: that one is a standalone CLI tool you run yourself against a diff; this one lives inside GitHub's own automation and reacts to real issue and PR events on its own.

**Definition of done:** opening a real test issue in a repository gets it automatically labeled using only labels that already exist in that repository, within the workflow run's normal time. Opening a real test PR that touches a core file without a matching doc update gets a visible, correctly-flagged comment, and a second PR that includes the doc update does not get flagged. Triggering the same PR event twice edits the existing bot comment instead of posting a duplicate.

## Requirements

The realistic user is a maintainer, of an open-source project or an internal repo, drowning in issue and PR volume with no budget for a dedicated triage person. The assistant's job is a first pass, not a final judgment; a human still decides everything that actually matters. It has to run entirely inside CI with no separate server to host or maintain. It has to never apply a label that doesn't already exist in the repository's real label set, since inventing a plausible-sounding label that isn't part of the team's actual taxonomy is worse than no label at all. And it must never auto-merge, auto-close, or take any destructive action on its own; posting a comment and applying a label are the ceiling of what it's allowed to do without a human in the loop.

## Stack

A GitHub Actions workflow, triggered on `issues` and `pull_request` events, running a small Python script that uses the GitHub REST API (via PyGithub, a mature, actively maintained wrapper, rather than hand-building the raw HTTP calls and pagination yourself) plus the Anthropic API. This is genuinely a case worth comparing against the more powerful alternative: a persistent GitHub App with its own webhook server can react to more event types and hold its own state, but it needs somewhere to actually run, a real hosting cost and a real thing to keep online. A GitHub Action runs on GitHub's own runners, needs no hosting at all, and covers everything this specific job actually needs, issue and PR events firing a short-lived script. Reach for a full GitHub App only once you hit something a workflow trigger genuinely can't cover, not by default.

## Architecture

The workflow file declares the triggering events and calls a Python script with a GitHub token (the default `GITHUB_TOKEN` the Action already gets, scoped automatically to the triggering repository, never a broader personal access token) and the Anthropic API key as secrets. The script fetches the issue or PR body, and for PRs the actual diff, via the GitHub API. It builds a SCRIPT-style prompt (fetching the repository's real label list first, so the model is choosing from an actual constrained set rather than inventing names) and calls Anthropic. It posts the result as an issue or PR comment through the same API, first checking for an existing bot comment on that issue and editing it in place if one exists, rather than posting a new one on every run. The workflow always exits successfully regardless of what the model concludes; an AI opinion about a PR is never allowed to fail your CI check.

## Stage 1: scaffold the workflow and prove event access works

```
Persona: You are a developer building a GitHub Actions workflow in
Python.

Context: I'm building an Action that reacts to issue and PR events.
Before any AI is involved, I need to prove I can read the triggering
event's actual content.

Instruction: Write a workflow file (.github/workflows/ai-assistant.yml)
triggered on issues: [opened] and pull_request: [opened], and a
Python script that reads the event payload GitHub provides
(GITHUB_EVENT_PATH), prints the issue or PR title and body, and does
nothing else yet.

Format: .github/workflows/ai-assistant.yml, scripts/triage.py,
requirements.txt (PyGithub, anthropic).
```

Open a real test issue in a scratch repository and confirm the workflow run's logs actually show the right title and body before adding anything else.

## Stage 2: add label classification, using only real existing labels

```
Persona: You are a developer adding AI-assisted issue labeling to an
existing GitHub Action.

Context: [paste current triage.py]. This only runs on issues, not PRs,
for this stage. I need it to classify a new issue using only labels
that already exist in this specific repository, never an invented
one.

Instruction: Fetch the repository's actual current label list via the GitHub
API first. Build a SCRIPT prompt: Situation states this is first-pass
issue triage for a real repository; Rules state the model must choose
only from the fetched label list (verbatim names) or apply no label at
all if nothing genuinely fits, never invent a new one. Apply the
chosen label(s) via the API, and post a short comment explaining the
classification, clearly marked as posted by an automated assistant.

Format: Updated triage.py, running only on the issues: [opened]
trigger.
```

Test against a handful of real test issues covering different real categories in your test repo's actual label set, and confirm nothing gets a label that wasn't already there.

## Stage 3: add the PR review checklist

```
Persona: You are a developer adding PR-specific triage to an existing
GitHub Action.

Context: [paste current triage.py]. This part only runs on
pull_request: [opened].

Instruction: Fetch the PR's diff via the GitHub API. Build a SCRIPT prompt
generating a review checklist: does this PR include tests for the
change, does it touch anything that looks like an API surface without
updating a corresponding doc, is there anything that looks like a
breaking change not called out in the PR description. Post the
checklist as a PR comment, clearly labeled as an automated first pass,
not a substitute for human review.

Format: Updated triage.py, running on pull_request: [opened].
```

## Stage 4: add docs-staleness flagging

```
Persona: You are a developer adding a docs-staleness check to an
existing GitHub Action.

Context: [paste current triage.py]. I want a specific, configurable
check: if a PR touches files under a configured "core" path (e.g.
src/api/) without touching anything under a configured "docs" path
(e.g. docs/ or README.md), flag it explicitly as a possible missed doc
update.

Instruction: Add a CORE_PATHS and DOCS_PATHS configuration (a small YAML file
at the repo root, .github/triage-config.yml, so this is
repo-specific and not hardcoded), compare the PR's changed file list
against both, and add a specific line to the review checklist comment
when core files changed with no matching docs change.

Format: Updated triage.py plus a sample triage-config.yml.
```

## Stage 5: never post twice

```
Persona: You are a developer fixing a GitHub Action so it doesn't spam
an issue or PR with duplicate comments across repeated event triggers.

Context: [paste current triage.py]. Right now, if the same PR gets a
new commit and the workflow fires again, a brand new comment gets
posted every time.

Instruction: Before posting, search the issue or PR's existing comments for
one made by this bot's own account (matching a fixed marker string,
e.g. "<!-- ai-assistant-triage -->", included in every comment this
tool posts). If one exists, edit it in place via the API instead of
creating a new comment.

Format: Updated triage.py.
```

## What verified actually looks like

Open a real test issue in a scratch repository and confirm it gets labeled correctly, using only labels that actually existed in that repository beforehand. Open a real test PR that touches a core file with no matching doc update and confirm the staleness flag fires; open a second PR that includes the doc update and confirm it correctly does not flag. Push a second commit to the first PR and confirm the workflow edits its existing comment rather than posting a second one. And confirm, across all of the above, that the workflow itself always reports success in GitHub's UI regardless of what the AI concluded, since an opinion about code quality is never a reason to block a merge on its own.
