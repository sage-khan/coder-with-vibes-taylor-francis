# Tutorial: Build a Salesforce AI Integration

Sales reps at a real B2B company ask the same question of Salesforce ten times a day in ten different words: what's actually going on with this account. The data's all in there. What's missing is a fast, trustworthy way to ask for it in plain English and get back real numbers, not a summary the model half-remembered from a similar-looking deal.

## Requirements

The realistic client is a sales operations lead at a mid-size B2B company with a genuinely used Salesforce instance, real Accounts, Opportunities, and Contacts, not a mostly-empty trial org. Concrete capabilities:

- Answer a plain-English status question about an account ("what's the status with Acme Corp") with real figures pulled from Salesforce, not an approximation.
- Flag opportunities with no logged activity in a defined number of days, a stale-deal warning sales managers actually want.
- Draft a call-prep summary for an upcoming meeting given an account name, pulling recent activity, open opportunities, and past notes into one document, never sent anywhere automatically.

Done means: a rep asks a real question about a real account and gets back numbers that match what they'd see clicking into Salesforce themselves, with the call-prep draft actually useful enough to open before a real call.

## Stack

**The Salesforce REST API with SOQL (Salesforce Object Query Language)**, not a vector index, for the core status and stale-deal queries, the same lesson as the Jira tutorial in this same directory applied to a different platform: Accounts, Opportunities, and Contacts are structured, relational data with real fields and real relationships, and a translated SOQL query beats semantic search on both accuracy and cost for exactly that kind of data.

**OAuth 2.0 JWT Bearer Flow**, not the interactive Web Server flow, because this runs unattended as a backend service with no user present to click through a login. The JWT bearer flow requires registering a connected app in Salesforce and uploading a certificate the service signs its requests with, a genuinely more involved setup than the simple API tokens the Shopify and WooCommerce tutorials use, and it's worth being honest about that up front rather than discovering it mid-build. This is the correct tradeoff for a server-to-server integration that has to keep running without anyone present to re-authenticate it.

## Architecture

A plain-English question gets translated into a SOQL query, constrained by an explicit allowlist of objects and fields the translator may reference (Account, Opportunity, Contact, and a fixed field list on each), the same fenced-translation pattern as the Jira tutorial. The stale-deal flag runs on a fixed, scheduled SOQL template rather than freehand translation, since it's a recurring, well-defined job. The call-prep draft is the one place this project does something the Jira and Shopify tutorials don't: it composes results from multiple related objects (the account, its open opportunities, its recent activity history) into one synthesized document, which is exactly the kind of multi-object join a hand-written, tested query handles better than asking the model to freehand something SOQL-join-equivalent on every single run.

## Stage 1: connected app and JWT bearer auth

```
Persona: You are a Python developer building a Salesforce integration.

Context: I need a server-to-server connection to Salesforce with no
interactive login step. I'll register a connected app in Salesforce
Setup, enable OAuth with the JWT Bearer Flow, and upload a
self-signed certificate.

Instruction: Write an auth module that signs a JWT with the private key
matching the uploaded certificate, exchanges it for an access token
via the OAuth token endpoint, and a smoke-test function that runs a
single SOQL query (SELECT Id, Name FROM Account LIMIT 10) to confirm
the token actually works.

Format: main.py, requirements.txt, a .env.example naming which
variables hold the client ID, username, and private-key path (never
the key itself, and add it to .gitignore explicitly).
```

This is the one stage in this tutorial genuinely worth not rushing. Confirm the connected app's OAuth scopes and the SOQL smoke test both actually work before building anything on top of them.

## Stage 2: natural-language to SOQL, with a fence around it

```
Persona: You are a Python developer building a query translator, using
the SCRIPT framework from Appendix A because this generates a real
query against real customer data.

Situation: I have working Salesforce API access. I need to translate a
plain-English question about an account into a valid SOQL query.

Cast: A careful sales-ops analyst who writes precise, narrowly scoped
queries rather than pulling more than the question actually needs.

Rules: Only reference these objects: Account, Opportunity, Contact.
Only reference these fields per object: [explicit list]. Never
generate a query without a WHERE clause naming a specific account,
this tool answers questions about one account at a time, not
company-wide exports. Never include fields not in the allowlist even
if the question seems to imply them.

Input: The plain-English question, plus the object/field allowlist
above.

Product: A single SOQL string, plus a one-sentence plain-English
restatement of what it actually queries.

Test: Before returning, confirm every object and field referenced in
the generated SOQL is actually present in the allowlist.
```

## Stage 3: the stale-deal flag

```
Persona: You are a Python developer building a fixed, scheduled report.

Context: I need a job that finds open Opportunities with no logged
Activity (Task or Event) in more than a defined number of days.

Instruction: Write a stale_deal_flag() function using a fixed SOQL template
(not freehand translation) that joins Opportunity to its related
Activities, filters by last-activity date, and formats a summary
grouped by owner.

Format: Extend the project with reports.py, runnable on a schedule,
output to wherever sales management actually reads it.
```

## Stage 4: the call-prep draft

```
Persona: You are a Python developer composing a synthesized document
from multiple related Salesforce objects.

Context: Given an account name, I need to pull the account record,
its open opportunities, its recent activity history (last 90 days),
and any notes, and compose a single call-prep summary. This uses fixed,
tested SOQL for each piece rather than one freehand query trying to
join everything at once.

Instruction: Write a call_prep(account_name) function that runs the four
fixed queries, composes the results into a one-page summary (account
overview, open deals and stage, recent activity timeline, key notes),
and saves it as a draft document. It must never be emailed, posted, or
sent anywhere automatically.

Format: Extend the project with callprep.py and a CLI command that
outputs the draft to a local file.
```

## What verified actually looks like

Ask a status question about a real account and confirm the figures match what you see clicking into that account in Salesforce directly. Read ten or so generated SOQL queries from Stage 2 before trusting the translator unattended, confirm none reach outside the object/field allowlist. Run the stale-deal flag against a pipeline you know has a genuinely stale deal in it and confirm it's caught. Generate a call-prep draft for an account you know well and judge honestly whether you'd actually open it before a real call, or whether it's technically correct and practically useless.
