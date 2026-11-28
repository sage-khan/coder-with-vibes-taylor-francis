# Tutorial: Build an AI Knowledge Base Search Tool

Every company past about twenty people ends up with the same problem: institutional knowledge scattered across Google Drive, Confluence, Notion, and a Slack history nobody can search, and a new hire's first month spent asking the same three people the same questions because the actual answer is buried four folders deep in a doc titled "misc notes 2024." This tutorial builds the tool that fixes that: one search box in front of everything, with an answer that names exactly which document and which system it came from, so the new hire can go verify it themselves instead of trusting a bot blindly.

## Requirements

- Indexes documents from at least two real source systems (this build covers Google Drive and Notion; the pattern extends the same way to Confluence or SharePoint) and keeps the index current as documents change, not just as a one-time import.
- Preserves per-document permissions. A search result a given employee isn't actually allowed to see in the source system must not surface for them here either; a knowledge tool that leaks a restricted HR document because "the search index doesn't know about permissions" is a real, common, avoidable failure.
- Every answer names its source system, document title, and a direct link back to the original, not just a snippet, so a user can go check the primary source in one click.
- Re-indexes incrementally rather than re-crawling everything on every run, since a company with thousands of documents can't afford to fully rebuild the index every time one page changes.

The realistic client is a fifty-to-two-hundred-person company whose documentation is real, current, and scattered, not a startup with three clean docs and nothing to actually search.

## Stack

**Google Drive access**: the official `google-api-python-client` with a service account, since Drive's API is the standard, well-documented path and a service account (rather than a per-user OAuth flow) is the right choice for a backend indexing job that needs to run unattended on a schedule.

**Notion access**: the official `notion-client` Python SDK against a Notion integration token, scoped to only the specific workspaces or pages that integration has been explicitly shared with. This scoping is not optional. A Notion integration only sees pages a workspace admin has explicitly connected it to, which is the exact permission boundary this tool needs to respect rather than work around.

**Search index**: the same `pgvector`-backed hybrid approach as this directory's RAG tutorial, extended with a `permissions` column on every indexed chunk (a list of user or group IDs, or a source-system permission reference, pulled at index time from each platform's own permissions API) that gets checked before a result is ever returned to a specific user. Building a separate, standalone search engine (Elasticsearch, Algolia) is a reasonable choice at much larger scale, but for a first build, reusing the same Postgres-based retrieval this companion repo already teaches keeps the operational surface small.

**Incremental sync**: each source connector tracks a `last_synced` timestamp and asks its platform's API for only what changed since then (Drive's `changes.list` API and Notion's `last_edited_time` page property both support this directly), rather than re-fetching every document on every run.

## Architecture

A separate connector module exists per source system, Drive and Notion in this build, each responsible for pulling changed documents since the last sync and normalizing them into a common shape: title, body text, source URL, and a permissions reference. A shared indexing pipeline chunks and embeds that normalized output the same way the RAG tutorial's pipeline does, storing the permissions reference alongside each chunk. At query time, the search step retrieves candidates the same hybrid way as the RAG tutorial, then filters the result set against the querying user's actual permissions before anything reaches the model or the user, not after.

## Stage 1: connect to Drive and Notion, normalize the output

```
Persona: You are a Python developer building document connectors for
a search index.

Context: I need to pull documents from Google Drive and Notion and
normalize both into the same shape: title, body text, source URL,
last-edited timestamp, and a permissions reference specific to that
platform.

Instruction: Write two connector modules, drive_connector.py and
notion_connector.py. drive_connector.py should use a Google service
account to list and export Google Docs as plain text, capturing each
file's ID, name, webViewLink, modifiedTime, and the list of user
emails with view access (from the Drive permissions API).
notion_connector.py should use the Notion API to list pages the
integration has access to, extract their plain-text content, and
capture page ID, title, URL, last_edited_time, and the workspace ID
as the permissions reference (Notion doesn't expose granular
per-page ACLs to integrations the same way Drive does; note this
limitation directly in a comment rather than pretending otherwise).

Format: Two files, drive_connector.py and notion_connector.py, each
returning a list of normalized {title, body, url, source_system,
last_edited, permissions} records, plus a requirements.txt and a
.env.example for the required credentials.
```

Run each connector against a real (or sandbox) account and manually check that a document you know is restricted actually comes back with the right permissions data attached, before that data ever gets used to gate a search result.

## Stage 2: index with permissions attached

```
Persona: You are a Python developer building a permission-aware
search index.

Context: drive_connector.py and notion_connector.py return normalized
documents with permissions data attached. I have a Postgres database
with pgvector. I need an indexing pipeline that chunks, embeds, and
stores these with their permissions intact.

Instruction: Write index.py that: (1) calls both connectors for records
changed since the last sync (track last_synced per source in a small
sync_state table), (2) chunks each document's body text with overlap,
(3) embeds each chunk, (4) writes each chunk to a chunks table with
columns for the chunk text, embedding, source_system, title, url, and
a permissions JSON column holding whatever that source's connector
returned.

Format: Extend the pipeline with index.py and a schema.sql including
the chunks table and the sync_state table.
```

## Stage 3: search with permission filtering

```
Persona: You are a Python developer building the query side of a
permission-aware search tool.

Context: chunks are indexed with permissions data attached. I need a
search function that takes a query and a specific user's identity,
retrieves relevant chunks the same hybrid way as a standard RAG
system, and filters out any chunk the querying user isn't actually
permitted to see before an answer is generated.

Instruction: Write search.py with a function search(query, user_email) that:
(1) retrieves the top candidate chunks via hybrid vector and
keyword search, (2) filters out any chunk whose permissions data
doesn't include user_email (for Drive results) or whose workspace
the user isn't a member of (for Notion results), (3) generates an
answer strictly from the remaining permitted chunks, citing the
source system, document title, and URL for each claim, and (4)
returns "No accessible documents answer this question" if filtering
removes everything.

Format: One file, search.py, plus a main.py CLI: python main.py
search "question" --user someone@company.com.
```

## What verified actually looks like

Set up two test users in your sandbox accounts, one with access to a specific restricted document and one without. Run the identical query against both. The user with access should get an answer citing that document; the user without access should get either a different answer from a document they can see, or the explicit "no accessible documents" response, and should never see so much as a snippet of the restricted content. Run this permission check after every change to the connectors or the indexing pipeline, not just once at the start, since a permissions leak here is a categorically worse failure than a bad search result.
