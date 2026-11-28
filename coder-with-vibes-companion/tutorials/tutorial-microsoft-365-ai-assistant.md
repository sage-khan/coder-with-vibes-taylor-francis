# Tutorial: Build a Microsoft 365 AI Assistant

This is the Google Workspace tutorial's mirror image for the huge share of small and mid-size businesses that live in Outlook, OneDrive, and Teams instead. The underlying problem is identical, someone spending twenty minutes hunting for a file or a decision buried three email threads deep, but Microsoft's own API surface is different enough, and unified in a way Google's isn't, that it's worth its own walkthrough rather than a search-and-replace of the Google one.

## Requirements

The realistic client is a small business, ten to fifty people, running Microsoft 365 for email, file storage, and Teams chat, with no in-house developer. Concrete, testable capabilities:

- Given a plain-English request, search Outlook mail and OneDrive/SharePoint files together and return the actual matching message or document, not a list of keyword hits.
- Summarize an Outlook thread or a Teams channel's recent messages, correctly attributing who said what.
- Draft a reply to a specific email in the user's own voice, left as an Outlook draft, never auto-sent.
- Answer a synthesis question ("what did we agree with Acme on pricing") by pulling from both mail and files, with citations back to the specific message or document.

Done means: a real user asks a real question in their own words and gets an answer traceable to a specific email or file, not a confident-sounding guess.

## Stack

**Microsoft Graph API**, not the older Exchange Web Services (EWS) or separate SharePoint CSOM APIs. Graph is Microsoft's own actively developed, unified endpoint, one API surface and one OAuth token covers Outlook mail, OneDrive and SharePoint files, and Teams messages at once, where the older APIs each had their own separate authentication and object model. Building on three legacy APIs to do what one modern one already does is exactly the kind of unnecessary complexity this book's YAGNI discussion warns against.

**Azure AD (Entra ID) app registration with OAuth 2.0 delegated permissions**, narrowly scoped: `Mail.Read` and `Mail.ReadWrite` (the latter only for creating drafts, not sending), `Files.Read.All`, `ChannelMessage.Read.All`. Never `Mail.Send` unattended, and never the broader `full_access_as_app` application-level grant when a delegated, user-context permission does the job, the same scoped-credential discipline Appendix B's agent-access checklist asks for everywhere else in this book.

**A real embedding index** over extracted mail and document text (see the Document Chat tutorial in this same directory for the mechanics), because Microsoft Search's own relevance ranking is tuned for keyword and metadata matching, not for a synthesis question like "what did we agree on," which is a semantic question dressed up as a keyword one.

## Architecture

A scheduled sync job pulls new items using Graph's delta query endpoints (`/me/messages/delta`, `/me/drive/root/delta`), which are built specifically for incremental sync, so a re-run only pulls what actually changed rather than re-reading the whole mailbox every time. Extracted text gets embedded and stored with a pointer back to the original Graph item ID. The assistant itself stays thin: a query comes in, gets embedded, retrieves the closest matches, and the answer is composed with citations that are deep links back to the real Outlook message or OneDrive file. Drafting a reply is its own explicit, separately-invoked action, never triggered automatically by a search or summarize request.

## Stage 1: app registration and read access

```
Persona: You are a Python developer building a Microsoft 365 integration.

Context: I'm building a personal assistant over one user's Outlook mail,
OneDrive files, and Teams messages. I've registered an Azure AD app with
delegated permissions: Mail.Read, Mail.ReadWrite, Files.Read.All,
ChannelMessage.Read.All.

Instruction: Set up the OAuth 2.0 authorization code flow (msal library), store
the resulting token securely, not in a committed file, per Appendix B's
before-any-secret-is-created checklist, and write a function that lists
the 20 most recent Outlook messages as a smoke test.

Format: main.py, requirements.txt, a .gitignore that excludes the token
cache file.
```

Run it. Confirm you actually see your own recent messages before building anything on top of this.

## Stage 2: delta sync into the index

```
Persona: You are a Python developer building an incremental sync
pipeline against Microsoft Graph.

Context: OAuth and basic message listing work. Here's that code: [paste
it]. I need to pull mail and OneDrive file text into a local vector
index, and re-sync should only pull what changed since the last run.

Instruction: Write a sync function using the /me/messages/delta and
/me/drive/root/delta endpoints, storing the delta link returned by each
call so the next sync resumes from there instead of starting over.
Extract plain text from messages and common OneDrive file types, and
store embeddings with metadata (source type, item ID, date) in a vector
store.

Format: Extend the project with sync.py and an index/ directory for the
vector store.
```

## Stage 3: the assistant itself

```
Persona: You are a Python developer wiring retrieval to a question-
answering interface.

Context: The index is populated. I need a query function that embeds a
user's question, retrieves the most relevant items, and asks the model
to answer using only that retrieved context, citing the source message
or file for each claim.

Instruction: Write an ask() function taking a plain-English question and
returning an answer with inline citations (a short label plus the
Outlook or OneDrive deep link). Refuse to answer, explicitly, if
nothing relevant was retrieved.

Format: Extend the project with assistant.py and a simple CLI loop.
```

## Stage 4: drafting, not sending

```
Persona: You are a Python developer adding a write action with a hard
safety boundary.

Context: The assistant can answer questions. I want "draft a reply to
message X" as a separate, explicit command, using a handful of the
user's own past sent messages as a style reference.

Instruction: Write a draft_reply() function that pulls 3-5 of the user's own
recent sent messages for style, drafts a reply to the specified
message, and creates it as an Outlook draft via the Graph API
(POST /me/messages/{id}/createReply, then PATCH the body, never
POST /send).

Format: Extend assistant.py with draft_reply() and a "draft" CLI
command distinct from "ask."
```

## What verified actually looks like

Ask it a question you know the answer to from your own real mailbox and confirm the citation actually points at the correct message or file. Ask it something not in the indexed data and confirm it says so instead of inventing an answer. Have it draft a reply and read the draft inside Outlook itself before trusting the style match, don't just trust that the function ran without an error. Confirm, directly in the Azure portal, that the app's granted permissions match exactly what Stage 1 requested, nothing broader got added along the way.
