# Tutorial: Build a GitHub AI Assistant

This is a different job from the AI Code Reviewer tutorial in this same directory. That one is a CLI a developer runs against a single diff before merging. This one runs at the org level, unattended, watching every new issue come in across a set of repositories and doing the tedious first pass, suggesting labels, flagging likely duplicates, before a maintainer ever looks at it. If you've maintained an active open-source project or a busy internal repo, you already know the actual cost this solves: good issues getting lost in a backlog nobody triages fast enough.

## Requirements

The realistic client is a team or an open-source maintainer with enough repository traffic that manual issue triage has become a real bottleneck. Concrete capabilities:

- On every new issue, suggest labels from the repository's actual existing label set, not invented ones.
- Flag likely duplicates by searching existing open issues semantically, not just by title keyword match.
- Post these as a comment for a human to act on, never apply labels or close issues automatically.
- Produce a weekly digest of stale pull requests, no activity in a defined number of days, posted somewhere the team actually reads it.

Done means: a new issue gets a genuinely useful first-pass comment within minutes of being opened, and a maintainer's actual job shrinks to confirming or correcting a suggestion instead of doing the first read themselves.

## Stack

**A GitHub App, not a personal access token.** This is the same scoped-credential discipline as everywhere else in this book, applied to its most concrete GitHub-specific form: a GitHub App gets its own identity, its own narrowly defined repository permissions (issues: read and write, contents: read, pull requests: read), and it isn't tied to any individual maintainer's personal account, which matters because a PAT-based bot silently breaks the day that person leaves the org or rotates their token. Appendix B's before-any-AI-agent-repo-access checklist is written for exactly this kind of standing, unattended credential.

**Webhooks**, not polling. GitHub's `issues.opened` and `pull_request` webhook events push exactly the moment something happens, so the assistant reacts within seconds instead of running on a poll schedule and either missing the "just opened" window or hammering the API checking for changes that usually haven't happened.

**The GitHub REST API for the actual reads and writes** (listing labels, posting comments, searching issues), simple enough here that the extra abstraction of the GraphQL API isn't earning its complexity for what this tool actually does.

## Architecture

A small webhook receiver (a lightweight web framework, FastAPI is a reasonable default) listens for `issues.opened` events, verifies the webhook signature (GitHub signs every payload with a shared secret, and skipping that check means accepting requests from anyone who finds your endpoint, not just GitHub), then runs the new issue's text against an embedding index of existing open issues to find likely duplicates, and asks the model to suggest labels from the repository's real, fetched label list. Both results get posted as a single comment. The stale-PR digest is a separate, scheduled job, not triggered by any webhook, that queries open PRs with no activity past the threshold and posts a summary.

## Stage 1: app registration and webhook skeleton

```
Persona: You are a Python developer building a GitHub App integration.

Context: I've registered a GitHub App with issues:write, contents:read,
and pull_requests:read permissions, subscribed to the issues webhook
event, and installed it on a test repository.

Instruction: Write a FastAPI receiver that verifies the GitHub webhook
signature (X-Hub-Signature-256, HMAC-SHA256 against the shared secret)
and, on an issues.opened event, simply logs the issue title and number
as a smoke test.

Format: main.py, requirements.txt, a .env.example holding the webhook
secret and app credentials (never the values themselves).
```

Open a real test issue on the installed repository and confirm the webhook actually fires and gets verified before building anything further.

## Stage 2: duplicate detection

```
Persona: You are a Python developer building a semantic duplicate-issue
finder.

Context: The webhook receiver works. Here's that code: [paste it]. I
need an index of existing open issues (title plus body, embedded) that
a new issue's text can be compared against.

Instruction: Write a sync function that pulls all open issues via the REST
API and stores them with embeddings, and a find_duplicates(new_issue)
function that returns the top 3 most similar existing open issues
above a similarity threshold, or an empty list if nothing scores high
enough to be worth flagging.

Format: Extend the project with dupes.py and an index/ directory for
the vector store, refreshed on a schedule since issues open and close
constantly.
```

## Stage 3: label suggestion and the triage comment

```
Persona: You are a Python developer wiring label suggestion into the
webhook flow, using the SCRIPT framework from Appendix A since this
step posts real, visible output to a real repository.

Situation: A new issue just came in. I need to suggest labels from the
repository's actual existing label set and combine that with any
likely duplicates found, then post one comment.

Cast: An experienced maintainer doing a fast, honest first triage
pass, comfortable saying "not sure" rather than forcing a confident
guess.

Rules: Only suggest labels that actually exist in this repository's
label list, fetched live, never invented ones. Never apply a label or
close the issue directly, only comment. If confidence in every
suggested label is low, say so explicitly in the comment rather than
suggesting anyway.

Input: The new issue's title and body, the repository's real label
list, and the duplicate-detection results from Stage 2.

Product: One issue comment: suggested labels with a one-line reason
each, and, if any were found, a note listing likely duplicate issue
numbers.

Test: Before posting, confirm every suggested label string exactly
matches one already in the fetched label list, character for
character.
```

## Stage 4: the stale-PR digest

```
Persona: You are a Python developer building a scheduled reporting job.

Context: I need a weekly summary of open PRs with no activity (no new
commits, comments, or reviews) in the last 7 days.

Instruction: Write a stale_pr_digest() function that queries open pull
requests via the REST API, filters by last-activity date, and formats
a short summary, then post it to wherever the team actually reads
digests, a dedicated tracking issue or a Slack webhook.

Format: Extend the project with digest.py, runnable as a scheduled
GitHub Actions workflow.
```

## What verified actually looks like

Open a real test issue that's a near-duplicate of an existing one and confirm the duplicate gets flagged. Open one with no real duplicate and confirm nothing gets force-flagged just to have something to say. Check that every suggested label across several test issues actually exists in the repository, none invented. Confirm, in the GitHub App's own settings, that its granted permissions match exactly what Stage 1 requested and nothing broader crept in along the way.
