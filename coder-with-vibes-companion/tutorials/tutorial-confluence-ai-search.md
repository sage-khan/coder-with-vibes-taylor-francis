# Tutorial: Build a Confluence AI Search Assistant

Every engineering org past a certain size has the same Confluence problem: thousands of pages, a new hire who needs an answer that's genuinely in there somewhere, and a native search that's built for finding a page by its title, not for answering "how do we actually handle a production database migration here." This is that search tool.

## Requirements

The realistic client is an engineering team, thirty to two hundred people, with a Confluence space that's grown for years without much pruning. Concrete capabilities:

- Answer a plain-English question by searching one or more specified Confluence spaces and returning the actual answer, cited to the specific page and section, not just a page title.
- Summarize a single page on request.
- Flag, explicitly, when two retrieved sections that both look relevant actually contradict each other, a real, common failure mode in a wiki nobody's pruned: a 2023 onboarding doc and a 2026 rewrite that quietly disagree, both still live.
- Never fabricate an answer when nothing relevant was actually found.

Done means: a new hire asks a real onboarding question and gets an answer sourced to an actual, current page, with a visible warning if the assistant found conflicting guidance rather than silently picking one side.

## Stack

**Confluence Cloud REST API**, authenticated with an **API token plus the account email as Basic Auth over HTTPS**, the straightforward path for a single-tenant internal tool built for one company's own Confluence instance. The alternative, OAuth 2.0 three-legged authorization, exists specifically for building an app you'll distribute to other companies' Confluence instances through the Atlassian Marketplace, real overhead this project doesn't need for an internal tool with one known account behind it.

**Section-level extraction**, not whole-page chunks. A Confluence page's body comes back in Confluence's own storage format, XHTML with Confluence-specific macros, and pages here run long, sometimes thousands of words. Chunking by heading section, not by raw character count, is what makes a citation actually point at the specific section that answered the question instead of "somewhere in this 4,000-word runbook."

**CQL (Confluence Query Language) as a coarse pre-filter, embeddings for the actual ranking.** CQL can narrow a search to a specific space, label, or date range cheaply before anything gets embedded or compared, and skipping that step means re-searching the entire instance's embedding index on every query even when the user already told you which space they mean.

## Architecture

A sync job pulls pages per configured space using the content endpoint with `expand=body.storage`, strips Confluence's storage-format markup down to plain text while preserving heading boundaries, splits each page into per-section chunks, and embeds them with metadata (page ID, section heading, space key, last-modified date). A query first applies a CQL-scoped pre-filter if the user named a space, then does an embedding search over the resulting subset, then composes an answer with citations. The contradiction check runs as a distinct second pass: if the top retrieved sections disagree on a factual point, the answer says so explicitly instead of silently favoring whichever chunk scored marginally higher.

## Stage 1: auth and space listing

```
Persona: You are a Python developer building a Confluence integration.

Context: I have a Confluence Cloud API token and the account email it
belongs to. I need to confirm Basic Auth works before building
anything on top of it.

Instruction: Write a smoke-test script that calls the /wiki/rest/api/space
endpoint and lists every space the account can see, by key and name.

Format: main.py, requirements.txt, a .env.example (never the token
itself).
```

## Stage 2: section-level extraction and the index

```
Persona: You are a Python developer building a content-extraction
pipeline against a wiki's storage-format HTML.

Context: Space listing works. Here's that code: [paste it]. I need to
pull every page in a given space (expand=body.storage), strip the
Confluence storage-format markup to plain text, and split it into
chunks by heading section rather than by raw character count.

Instruction: Write an extract_page(page_id) function that returns a list of
(heading, section_text) pairs for a page, and a sync function that
walks a space's pages, extracts sections, and stores them with
embeddings and metadata (page ID, space key, heading, last-modified
date) in a vector index.

Format: Extend the project with sync.py and an index/ directory for
the vector store.
```

## Stage 3: CQL pre-filter plus retrieval

```
Persona: You are a Python developer combining a structured pre-filter
with semantic search.

Context: The index is populated. I want a search that, when the user
names a specific space, first narrows results with a CQL query
(space = "ENG" order by lastmodified desc) before doing embedding
comparison, rather than searching the whole index every time.

Instruction: Write a search(question, space=None) function that applies the
CQL pre-filter when a space is given, embeds the question, retrieves
the closest matching sections from the (possibly pre-filtered) set,
and asks the model to answer using only that retrieved context with
citations (page title, section heading, direct Confluence URL).

Format: Extend the project with assistant.py and a CLI loop accepting
an optional --space flag.
```

## Stage 4: the contradiction check

```
Persona: You are a Python developer adding a distinct verification
pass, using the SCRIPT framework from Appendix A since this pass has
a real non-negotiable rule to enforce.

Situation: The assistant currently answers from the single best-scoring
retrieved section. I want it to check, explicitly, whether its other
top candidate sections actually agree with the one it's about to cite,
before answering.

Cast: A careful analyst who'd rather flag uncertainty than confidently
pick a side between two conflicting internal docs.

Rules: Do not silently prefer the more recently modified page as
automatically correct, staleness is a signal to surface, not a rule to
resolve the conflict by. Do not suppress the contradiction warning to
keep the answer looking clean.

Input: The top 3-5 retrieved sections for the current query, each with
its text, page title, and last-modified date.

Product: An answer that includes an explicit "these sources disagree"
note, naming both pages, whenever the top candidates make conflicting
factual claims, or a normal cited answer when they agree.

Test: Before returning, confirm the contradiction check actually
compared claims, not just checked whether the pages have different
titles, a genuinely different thing.
```

## What verified actually looks like

Ask a question with a known, unambiguous answer sourced to one current page and confirm the citation is correct. Deliberately leave two pages in a test space that disagree on the same fact, ask a question that surfaces both, and confirm the contradiction warning actually fires instead of silently picking one. Ask something genuinely absent from the indexed spaces and confirm it says so. A search tool that can't tell you when its own sources disagree is more dangerous in a technical wiki than one that's simply slow.
