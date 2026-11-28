# Tutorial: Build an AI Email Assistant

**Goal:** a tool that reads your inbox, summarizes what's actually urgent, classifies the rest, and drafts replies for you to review, without ever sending anything on its own.

**Definition of done:** you can run `python emailbot.py digest` and get a plain-language summary of your last day's unread mail sorted into categories, run `python emailbot.py draft <message-id>` and get a reply sitting in your Gmail Drafts folder that you'd actually consider sending with light editing, and confirm, by checking the OAuth consent screen yourself, that the tool never requested permission to send mail on your behalf.

This is the first tutorial in this directory to touch a real third-party account rather than local files, which makes it the right place to actually practice Appendix B's least-privilege checklist instead of just reading it.

## Requirements

The realistic client is anyone whose inbox is the actual bottleneck in their day, a freelancer fielding client requests, a small business owner triaging support questions, a consultant who can't get to email until the evening and needs a reliable digest of what happened. Four capabilities, stated concretely: summarize the unread inbox into a short digest, classify each message into a small set of categories (needs a response, FYI only, likely spam or promotional, urgent), draft a reply for a message the user picks, and extract anything that reads like an action item into a plain list. Every one of those has to work against a real inbox, not a folder of sample `.eml` files, because the actual hard part of this project is the OAuth and API plumbing, not the prompting.

## Stack

Google's own `google-api-python-client` and `google-auth-oauthlib`, talking to the Gmail API, not IMAP. This is a deliberate choice worth explaining rather than assuming: an IMAP app password is typically all-or-nothing, full read and send access to the account, the exact "standing broad access" failure Appendix B's agent-access checklist warns against. The Gmail API, by contrast, lets you request narrow, specific OAuth scopes, `gmail.readonly` for reading and `gmail.compose` for creating drafts, and nothing broader. This tool requests exactly those two scopes and nothing else. It never requests `gmail.send`, on purpose, because a tool that can draft and a tool that can send unattended are two very different risk levels, and the whole value of a human-reviewed draft evaporates the moment the tool can skip that review itself.

## Architecture

Three independent stages sharing one authenticated Gmail client: fetch (pull unread messages from the last N hours), classify-and-summarize (one Claude call per batch, not per message, to keep this affordable), and draft (a separate, explicit call the user triggers for one specific message at a time, never automatic). The classify stage writes nothing back to Gmail, it only prints. Only the draft stage writes anything, and it writes exclusively to the Drafts folder via the API's `drafts.create` endpoint, which is a genuinely different, safer operation than `messages.send`.

## Stage 1: authenticate with the narrowest scope that works

```
Persona: You are a Python developer setting up Google API OAuth for a
personal tool, not a production multi-user service.

Context: I'm building emailbot.py, a CLI tool that reads my own Gmail
inbox and drafts replies. I need to authenticate with the Gmail API
using OAuth2, requesting exactly two scopes:
https://www.googleapis.com/auth/gmail.readonly and
https://www.googleapis.com/auth/gmail.compose. It must never request
gmail.send or gmail.modify.

Instruction: Write an authenticate() function using google-auth-oauthlib's
InstalledAppFlow, caching the resulting token to a local token.json
(gitignored) so re-authentication isn't needed on every run, and
returning an authorized Gmail API client via googleapiclient.discovery.

Format: One file, emailbot.py, plus a requirements.txt, plus a
.gitignore that excludes token.json and any client_secret file.
```

Run it once and watch the actual OAuth consent screen in your browser. Read what it says you're granting access to. This is the verification step for the whole security argument above: if it asks for anything beyond "read your email" and "manage drafts," stop and fix the scopes before writing another line.

## Stage 2: fetch and classify the unread inbox

```
Persona: You are a Python developer building the read side of an email
tool.

Context: emailbot.py can authenticate with read-only and compose
scopes. Here is that code: [paste it]. I need a digest command that
pulls unread messages from the last 24 hours and classifies them.

Instruction: Write a fetch_unread function using the Gmail API's users.messages.list
and users.messages.get to pull unread messages from the last 24 hours
(subject, sender, snippet, message ID). Then write a classify_and_summarize
function that sends the batch to Claude in a single call, asking it to
sort each message into one of: needs_response, fyi_only, likely_spam,
urgent, and produce a one-line summary per message.

Format: A digest CLI command printing each category as a heading with
its messages listed underneath, message ID included so a later command
can reference a specific one.
```

**Practical task:** run this against your actual inbox and read the classifications critically. If something you'd call urgent lands in `fyi_only`, that's a prompt problem worth fixing now, before you build the draft stage on top of a classifier you don't trust.

## Stage 3: draft a reply, never send one

```
Persona: You are a Python developer wiring the Gmail API's draft
creation endpoint, which is deliberately distinct from its send
endpoint.

Context: emailbot.py can fetch and classify messages. Here is that
code: [paste it]. I need a draft command that takes a message ID, reads
the full message, and creates a draft reply using the Gmail API's
users.drafts.create, never users.messages.send.

Instruction: Write a draft_reply function that fetches the full message body
for a given ID, sends it to Claude with instructions to draft a
professional, concise reply matching the tone of the original message,
and creates a Gmail draft addressed correctly (In-Reply-To and
References headers set so it threads properly), leaving it unsent for
manual review.

Format: A draft <message-id> CLI command that prints the drafted text
to the terminal as well as creating the actual Gmail draft, so the user
can review it in both places.
```

## Stage 4: verify the safety boundary on purpose

Go into your Gmail account's own settings, under connected apps, and confirm the scopes this tool actually has match exactly what Stage 1 requested, nothing more. Then draft a reply to a real message, open it in Gmail's own Drafts folder, and confirm it's sitting there unsent. Try, deliberately, to find any code path in your own script that could call `messages.send`. If there isn't one, the safety property isn't a policy you're trusting yourself to follow, it's something the tool is structurally incapable of doing wrong.

## What verified actually looks like

Run `digest` against a real inbox with at least ten unread messages and confirm the categories roughly match your own judgment. Run `draft` against one real message and confirm the resulting draft is something you'd send with light editing, not something you'd rewrite from scratch. Confirm, by inspection of both the OAuth consent screen and your own code, that no send capability exists anywhere in the tool. All three together, not just the first two, are what "done" means here.
