# Tutorial: Build a Google Workspace AI Assistant

I keep coming back to this one because it's the integration almost every small-business client already half-wants without knowing the actual name for it: something that reads their Gmail and Drive the way an assistant would, without them having to explain their whole filing system out loud first. If you've ever watched someone spend twenty minutes searching their own inbox for an attachment they know exists, this is the project that fixes that specific twenty minutes.

## Requirements

The realistic client here is a solo consultant or a small agency owner, three to fifteen people, who lives in Gmail and Google Drive and has no IT department to build anything custom for them. Concrete, testable capabilities:

- Given a plain-English request ("find the signed contract from the Meridian project"), search Gmail and Drive together and return the actual matching file or thread, not just a list of keyword hits.
- Summarize a Gmail thread on request, correctly attributing who said what across multiple replies.
- Draft a reply to a specific email in the user's own voice, using a handful of their past sent emails as style reference, and leave it as a Gmail draft rather than auto-sending it.
- Given a request like "what did we agree on with Meridian," pull relevant context from both email threads and Drive documents and produce one synthesized answer with citations back to the specific message or file.

Done means: a real user can ask a real question about their real inbox and Drive, in their own words, and get back an answer that's actually traceable to a specific email or document, not a plausible-sounding guess.

## Stack

**Auth: Google OAuth 2.0 with incremental, narrowly-scoped consent**, not a single broad grant up front. Request `gmail.readonly` and `gmail.compose` (never `gmail.modify` or full `mail.google.com` unless the assistant genuinely needs to send unattended, which this one doesn't) and `drive.readonly` for Drive. The alternative, a single "give this app access to everything in your Google account" prompt, is exactly the kind of standing over-broad credential Appendix B's agent-access checklist flags as the first thing to get wrong, and it's also the fastest way to make a client nervous about installing your tool at all.

**Gmail API and Drive API directly**, both official Google APIs, rather than IMAP. IMAP can technically read Gmail, but it throws away Gmail's own thread structure and label metadata, which this assistant needs for the "summarize this thread" and "search across a specific label" capabilities. The Gmail API's `threads.get` endpoint hands you a thread pre-assembled; reconstructing that from raw IMAP is work you don't need to do yourself.

**A real embedding index over message and document text** (see the Document Chat tutorial in this same directory for the mechanics), rather than relying on Gmail's own search alone. Gmail's native search is keyword-based; a client asking "what did we agree on with Meridian" is asking a semantic question, not a keyword one, and keyword search alone will miss the relevant thread if it doesn't happen to contain the word "agree."

## Architecture

A background sync job pulls new Gmail messages and Drive file changes on a schedule (the Gmail API's `history.list` and the Drive API's `changes.list` endpoints are both built for exactly this, incremental sync rather than re-pulling everything every time), extracts text, and writes it into your vector index alongside a pointer back to the original message or file ID. The assistant itself is a thin layer on top: a query comes in, gets embedded, retrieves the most relevant chunks from the index, and the answer gets composed with citations that are just deep links back to the real Gmail thread or Drive file. Drafting a reply is a separate, explicit action, never triggered automatically by a summarize-or-search request, so nothing goes out the door without the user seeing it first.

## Build

**Stage 1: OAuth and read access.**

```
Persona: You are a Python developer building a Google Workspace
integration.

Context: I'm building a personal assistant over one user's Gmail and
Drive. I need OAuth 2.0 set up with the narrowest scopes that support
read access and draft creation: gmail.readonly, gmail.compose,
drive.readonly.

Instruction: Set up the Google OAuth flow (google-auth-oauthlib), store the
resulting token securely (not in a committed file, per Appendix B's
before-any-secret-is-created checklist), and write a function that
lists the 20 most recent Gmail threads as a smoke test.

Format: main.py, requirements.txt, a .gitignore that excludes the
token file.
```

Run it. Confirm you actually see your own recent threads before building anything on top of this.

**Stage 2: the sync job and the index.**

```
Persona: You are a Python developer building an incremental sync
pipeline.

Context: OAuth and basic Gmail listing work. Here's that code: [paste
it]. I need to pull message and Drive file text into a local vector
index, and re-sync should only pull what's changed since last time,
not the whole mailbox again.

Instruction: Write a sync function using Gmail's history.list and Drive's
changes.list for incremental pulls, extract plain text from messages
and Drive-native documents, and store embeddings with metadata (source
type, thread/file ID, date) in a vector store.

Format: Extend the project with sync.py and an index/ directory for
the vector store.
```

**Stage 3: the assistant itself.**

```
Persona: You are a Python developer wiring retrieval to a chat
interface.

Context: The index is populated. I need a query function that embeds
a user's question, retrieves the most relevant items, and asks the
model to answer using only that retrieved context, citing the source
thread or file for each claim.

Instruction: Write an ask() function taking a plain-English question and
returning an answer with inline citations (a short label plus the
Gmail or Drive link). Refuse to answer, explicitly, if nothing
relevant was retrieved rather than guessing.

Format: Extend the project with assistant.py and a simple CLI loop.
```

**Stage 4: drafting, not sending.**

```
Persona: You are a Python developer adding a write action with a hard
safety boundary.

Context: The assistant can answer questions. I want to add "draft a
reply to thread X" as a separate, explicit command, using a handful of
the user's own past sent emails as a style reference.

Instruction: Write a draft_reply() function that pulls 3-5 of the user's own
sent messages for style, drafts a reply to the specified thread, and
creates it as a Gmail draft via the API. It must never call send;
sending is a manual action the human takes in Gmail itself.

Format: Extend assistant.py with draft_reply() and a "draft" CLI
command distinct from "ask."
```

## What verified actually looks like

Ask it a question you know the answer to from your own real inbox, and confirm the citation actually points at the correct thread. Ask it something that isn't in the indexed data at all, and confirm it says so instead of inventing an answer. Have it draft a reply, and read the draft in Gmail itself before deciding whether the style-matching is actually working, don't just trust that it ran without an error. A Workspace assistant that occasionally cites the wrong email is worse than one that admits it doesn't know, because the first failure mode is invisible until a client acts on a wrong answer.
