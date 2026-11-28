# Tutorial: Build a Prompt Management Platform

I've watched a team ship a genuinely good prompt, then spend three days waiting on a deploy pipeline just to fix one word in it. That's the actual problem this tutorial solves: once a prompt is hardcoded into your application, changing it costs exactly as much as changing any other line of code, a code review, a deploy, a rollback plan, even though the actual change was a sentence a product manager wanted reworded five minutes ago. A prompt management platform separates "what the prompt says" from "when it ships," the same separation of concerns Chapter 2 already taught you for configuration in general, just aimed specifically at the one kind of text in your codebase that changes the most and gets reviewed the least carefully.

## Requirements

The realistic client here is a small AI product team, three or four engineers, shipping features that lean on five or six distinct prompts (a support-ticket classifier, a summarizer, a draft-reply generator) across two or three environments. They need:

- Every prompt stored outside the application's own deploy cycle, fetchable at runtime by name and environment (`dev`, `staging`, `prod`).
- A full version history per prompt: who changed it, when, and a diff against the previous version, not just the latest text.
- The ability to roll a single prompt back to a prior version without touching application code or triggering a full redeploy.
- A safe default: if the prompt store is unreachable at request time, the application falls back to its last successfully fetched version rather than failing the request outright.
- Basic A/B support: two versions of the same prompt can be live simultaneously, split by a percentage or a specific user cohort, so a team can test a reworded prompt against real traffic before fully committing to it.

## Stack

Postgres for the store itself, not a specialized vendor platform. The honest alternative here is a hosted prompt-management SaaS (LangSmith and PromptLayer both offer this), and for a team that's fine sending prompt text to a third party, that's a reasonable buy-not-build call. But a lot of real consulting engagements involve a client whose data policy won't allow prompt content, which often contains business logic and occasionally customer data in worked examples, to leave their own infrastructure. Postgres gives you an audit trail via ordinary row history, it's a dependency most teams already run, and it's boring in exactly the way you want a versioning system to be boring.

A thin FastAPI service sits in front of it, exposing `GET /prompts/{name}?env=prod` rather than having every application query Postgres directly. That indirection is what actually lets you add caching, A/B splitting, and the safe-fallback behavior in one place instead of reimplementing it in every service that consumes a prompt.

## Architecture

Three pieces: the Postgres schema (a `prompts` table for identity, a `prompt_versions` table holding every version ever saved, immutable once written), the FastAPI service that resolves "give me the current `prod` version of `support_classifier`" into an actual version row, and a small client library your applications import instead of talking HTTP directly, which is what implements the local fallback cache. A prompt is fetched once per process lifetime (or on a short TTL) and cached in memory, so a transient network blip against the prompt service doesn't take down every application depending on it.

## The build

```
Persona: You are a backend engineer designing a small internal service.

Context: I'm building a prompt management platform. The core data
model is two tables: prompts (id, name, description) and
prompt_versions (id, prompt_id, version_number, body, environment,
created_by, created_at, is_active). A prompt can have multiple active
versions across environments but only one active version per
environment at a time.

Instruction: Write the SQLAlchemy models and an Alembic migration for this
schema. Add a unique constraint that prevents two active versions in
the same environment for the same prompt.

Format: models.py, one Alembic migration file, and a short README
section explaining the is_active invariant.
```

```
Persona: You are the same engineer, now building the read path.

Context: Here is the schema from the previous stage: [paste models.py].

Instruction: Build a FastAPI endpoint, GET /prompts/{name}, accepting an env
query parameter, that returns the active prompt_version's body for
that name and environment. Return a 404 with a clear message if no
active version exists, rather than a generic 500.

Format: Extend the FastAPI app with this route and a Pydantic response
model.
```

```
Persona: You are building the client-side library other services will
actually import.

Context: The prompt service from the previous stage exists and is
reachable at PROMPT_SERVICE_URL. Applications need to fetch a prompt
by name without every call site handling HTTP errors individually.

Instruction: Write a PromptClient class with a get(name: str) method that
fetches from the service, caches the result in memory for a
configurable TTL (default 300 seconds), and on a request failure
returns the last successfully cached value for that name instead of
raising, logging a warning when it does so.

Format: prompt_client.py, plus a unit test that simulates a service
outage (mock the HTTP call to raise) and asserts the stale cached
value is still returned.
```

```
Persona: You are adding the versioning and rollback workflow.

Context: The write path doesn't exist yet, only reads.

Instruction: Add a POST /prompts/{name}/versions endpoint that creates a new
prompt_version, and a POST /prompts/{name}/rollback/{version_number}
endpoint that marks a prior version active again for a given
environment (deactivating the currently active one, never deleting
history). Both endpoints require a created_by field, no anonymous
writes.

Format: Extend the FastAPI app. Include a short CHANGELOG-style log
line: every write should be traceable back to who made it, matching
the audit-trail requirement from the URD above.
```

## What verified actually looks like

Create a prompt, fetch it through the client library, confirm the cache actually serves stale data when you kill the service mid-session, push a second version, confirm the read path immediately reflects it without an application restart, then roll back and confirm the first version is live again with the second version still visible in history, not deleted. If any of those four steps requires touching application code instead of just calling the prompt service, the platform hasn't actually decoupled prompt changes from deploys, which was the entire point.
