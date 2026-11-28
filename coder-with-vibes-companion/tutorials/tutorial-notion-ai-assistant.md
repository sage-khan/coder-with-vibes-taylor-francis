# Tutorial: Build a Notion AI Assistant

Every startup I've watched grow past about ten people ends up with the same problem inside Notion: a wiki that's genuinely full of the right answer, and a team that can't find it, because Notion's own search is fine for a page title and useless for "didn't we already decide this." This tutorial builds the thing that actually answers that second kind of question.

## Requirements

The realistic client is a small team, ten to thirty people, using Notion as their wiki of record, docs, meeting notes, decisions, specs, all living there and nowhere else. Concrete capabilities:

- Answer a plain-English question by searching across every page and database the assistant has access to, returning the actual answer plus a link to the specific page and, ideally, the specific block.
- Summarize a single page or a database view on request.
- Flag when it can't find an answer, rather than inventing something plausible from a page that's only tangentially related.
- As an extension: create a new page from a defined template when explicitly asked, never automatically.

Done means: someone asks "what did we decide about the pricing tier change" and gets back the actual decision, sourced to the actual page, not a hallucinated summary of the general vibe of several unrelated docs.

## Stack

**The Notion API**, using an **internal integration token** rather than building a public OAuth integration. Notion draws a real distinction here: an internal integration is scoped to one workspace, set up in a few minutes by an admin, and requires no OAuth consent flow or App Directory listing, which is exactly right for a single-client freelance build. A public OAuth integration only earns its complexity if you're planning to distribute this same tool across many different Notion workspaces you don't control, which this job isn't.

**Recursive block-tree extraction**, not a naive page-content pull. Notion doesn't store a page as one blob of text, it's a tree of typed blocks, paragraphs, headings, toggles, nested pages, and `blocks.children.list` only returns one level at a time. The extraction has to walk that tree itself, page by page, or you silently lose everything inside a toggle or a nested block.

**A real embedding index**, chunked at the block or small-section level rather than the whole page, specifically so a citation can point at the actual paragraph that answered the question, not just "somewhere in this 40-block page."

## Architecture

A sync job walks every page the integration has been shared with (an admin has to explicitly share each top-level page or database with the integration, Notion doesn't grant blanket workspace access even to internal integrations, which is a genuinely good default), recursively extracts block text preserving heading structure, and stores embeddings with a pointer back to the page ID and, where practical, the specific block ID. The assistant is a thin retrieval-and-compose layer on top, same shape as every other assistant in this directory. Notion's documented rate limit is an average of roughly three requests per second, so the sync job needs to pace itself rather than firing requests as fast as the API will accept them, one line of actual engineering this tutorial won't let you skip.

## Stage 1: integration setup and access

```
Persona: You are a Python developer building a Notion integration.

Context: I've created an internal Notion integration and gotten an API
token. An admin has shared our top-level "Team Wiki" page with it. I
need to confirm the integration can actually see it before building
anything further.

Instruction: Write a smoke-test script that calls the Notion search endpoint
and lists every page and database the integration currently has access
to, by title and ID.

Format: main.py, requirements.txt, a .env.example showing which
variable holds the token (never the token itself).
```

Run it. If the list is empty, the fix is sharing pages with the integration inside Notion itself, not a code problem, confirm that before writing another line.

## Stage 2: recursive extraction and the index

```
Persona: You are a Python developer building a content-extraction
pipeline against a block-tree API.

Context: The integration can list accessible pages. Here's that code:
[paste it]. Notion pages are a tree of typed blocks, and
blocks.children.list only returns one level. I need every page's full
text extracted, headings preserved, and paced to respect roughly a
3-request-per-second average rate limit.

Instruction: Write a recursive extract_page(page_id) function that walks the
full block tree, converts each block type to plain text (preserving
heading levels and list structure), and returns chunked text with each
chunk's source block ID attached. Add basic rate-limit pacing (a small
sleep between calls, and retry-with-backoff on a 429 response).

Format: Extend the project with extract.py, and store the resulting
chunks with embeddings in a vector index alongside page ID, block ID,
and page title.
```

## Stage 3: the assistant itself

```
Persona: You are a Python developer wiring retrieval to a question-
answering interface.

Context: The index is populated with block-level chunks. I need a
query function that embeds a question, retrieves the closest chunks,
and asks the model to answer using only that context, citing the
source page (and block, where the chunk maps to a specific one) for
each claim.

Instruction: Write an ask() function that returns an answer with inline
citations formatted as a page title plus a direct Notion URL
(notion.so/{page_id}). Explicitly refuse to answer if nothing relevant
was retrieved, rather than answering from general knowledge.

Format: Extend the project with assistant.py and a CLI loop.
```

## Stage 4: page creation from a template, on request only

```
Persona: You are a Python developer adding a scoped write action.

Context: The assistant currently only reads. I want "create a new
[template name] page" as a separate, explicit command, never triggered
by an ask() call, using one of a small, fixed set of page templates
(page structure and property schema) I define myself.

Instruction: Write a create_page(template_name, values) function that creates
a new page under a specified parent using the Notion API's page-create
endpoint, populated from a fixed template, not model-improvised
structure.

Format: Extend assistant.py with create_page() and a "new" CLI command
distinct from "ask."
```

## What verified actually looks like

Ask it something you know the real answer to, sourced from a specific page you can go check, and confirm the citation actually points there. Ask it something genuinely not in the wiki and confirm it says so rather than synthesizing a plausible-sounding non-answer from unrelated pages. Delete or archive a test page in Notion, re-run the sync, and confirm the assistant stops citing content that no longer exists, a stale index is a worse failure mode than a slow one.
