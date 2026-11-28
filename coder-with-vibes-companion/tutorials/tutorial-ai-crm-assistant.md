# Tutorial: Build an AI CRM Assistant

I've watched sales reps lose entire mornings to their CRM without closing a single deal, not because the CRM is broken, but because reading through forty account histories to figure out who actually needs a follow-up today is its own full-time job. This tutorial builds the thing that should have existed the whole time: an assistant that reads your CRM data for you, tells you which accounts actually need attention, drafts the email, and leaves the sending to a human.

## Requirements

The realistic client here is a small B2B sales team, three to eight reps, already living inside HubSpot or Salesforce, who cannot justify an enterprise AI add-on but is drowning in account admin. The assistant needs to do four concrete things:

1. **Summarize an account** on demand: pull every note, email, and deal-stage change for a given contact or company, and produce a short brief a rep can read in under thirty seconds before a call.
2. **Draft a follow-up email** grounded in that account's actual history, not a generic template, referencing the last real interaction by name.
3. **Suggest a next action** per account (call, email, wait, escalate to a manager) based on how long it's been since the last touch and where the deal sits in the pipeline.
4. **Never send anything itself.** Every draft goes into a review queue; a human clicks send. This isn't a hedge, it's the actual requirement, because a wrong or tone-deaf email sent to a real prospect is a worse outcome than a slow rep.

Definition of done: given a real (or realistic sandbox) HubSpot account with at least a dozen contacts and some deal history, you can run the assistant against the whole pipeline and get back a ranked list of accounts needing attention, each with a summary, a suggested action, and a drafted email sitting in a queue, none of it sent automatically.

## Stack

**HubSpot over Salesforce for the reference implementation.** Both expose a real, documented REST API for contacts, companies, deals, and engagement history, so the architecture below works against either. I'm building against HubSpot specifically because its free-tier developer account is genuinely usable for building and testing this without a paid CRM seat, where Salesforce's developer sandbox process is heavier to set up for a first pass. If your actual client runs Salesforce, the fetch layer is the only piece that changes; everything downstream of "I have this account's structured history" is identical, and I'll flag the one place the swap happens.

**Python plus the `hubspot-api-client` package** (HubSpot's own official Python SDK) for the CRM connection, rather than hand-rolling raw HTTP calls against the REST API. The official client handles auth token refresh and pagination for you, and it's the one HubSpot itself documents and maintains, which matters more here than it would for a throwaway script, since a CRM integration is exactly the kind of thing that breaks quietly if you're maintaining your own HTTP layer against an API that changes.

**A private app access token, not OAuth,** for this build. HubSpot supports both; OAuth is the right call for a product you're distributing to other people's HubSpot accounts, but for one team's own internal tool, a private app token scoped to exactly the object types you need (contacts, companies, deals, engagements) is simpler to set up and just as secure, since it never leaves your own infrastructure.

## Architecture

```
HubSpot API  -->  fetch_account_data()  -->  account bundle (contact + deals + engagement history)
                                                    |
                                                    v
                                          summarize_account() [LLM]
                                                    |
                                    ---------------------------------
                                    |                               |
                                    v                                v
                        suggest_next_action() [LLM]        draft_followup_email() [LLM]
                                    |                               |
                                    ---------------------------------
                                                    |
                                                    v
                                          review_queue.json (human reviews, sends manually)
```

Every account gets fetched once, bundled into a single structured object, and every downstream LLM call reads from that same bundle rather than re-querying HubSpot per question. That matters for cost and consistency: three separate calls disagreeing about what the account history actually says is worse than one shared source of truth all three draw from.

## Stage 1: pull one account's real history

```
Persona: You are a Python developer building a CRM integration tool.

Context: I'm building crm_assistant.py, using the hubspot-api-client
package against a HubSpot private app token (stored in a HUBSPOT_TOKEN
environment variable, never hardcoded). The first piece is a single
function that, given a contact ID, returns everything relevant about
that account: the contact's own properties, their associated company,
every associated deal and its stage, and their engagement timeline
(emails, calls, notes) in chronological order.

Instruction: Write a fetch_account_bundle(contact_id) function that returns
one structured dict with keys: contact, company, deals, engagements
(sorted oldest to newest). Use the hubspot-api-client's associations
API to find related company and deal records rather than assuming IDs.

Format: One file, crm_assistant.py, plus a requirements.txt pinning
hubspot-api-client.
```

Run this against one real contact in your HubSpot sandbox first. Print the raw bundle and actually read it before you let a model anywhere near it. If a required field is missing or the engagement list is empty for a contact you know has history, that's a fetch bug, not something to paper over with a vaguer prompt later.

## Stage 2: summarize the account

```
Persona: You are a sales operations analyst who reads account
histories for a living and writes a summary a busy rep can scan in
under thirty seconds.

Context: Here is one account bundle from crm_assistant.py: [paste a
real bundle's JSON]. This rep has never looked at this account today
and needs to know what's actually going on before their next call.

Instruction: Summarize this account in four parts: who the contact is and
what company they're with, the current deal stage and its dollar
value, the single most recent meaningful interaction (not "an email
was sent," but what it was actually about), and how many days it's
been since that interaction.

Format: Four short lines, no preamble, suitable for reading on a
phone screen between meetings.
```

Wire this into a `summarize_account(bundle)` function that sends this prompt with the real bundle substituted in. Test it against three different accounts with genuinely different histories, a cold lead with one form fill, a warm deal with several calls logged, a stalled deal that's gone quiet, and confirm the four-part summary actually differs meaningfully across all three rather than reading like a template with names swapped in.

## Stage 3: suggest the next action

```
Persona: You are an experienced sales manager deciding, account by
account, what a rep should actually do next.

Context: Here is the account summary from Stage 2, plus the deal's
current stage and the exact number of days since the last touch.

Instruction: Recommend exactly one next action from this fixed set: "Call
now" (deal is warm and going quiet), "Send follow-up email" (recent
enough that a call would feel pushy), "Wait" (too soon since the last
touch to justify another one), or "Escalate to manager" (deal value
exceeds [threshold] and has gone more than 14 days without contact).
State the specific reason in one sentence, referencing the actual
numbers, not a vague sense of urgency.

Format: {"action": "...", "reason": "..."} as JSON, so it's easy to
sort a whole account list by urgency later.
```

The fixed action set matters here, don't let the model invent a fifth option on its own; a rep triaging fifty accounts needs a small, consistent vocabulary, not fifty slightly different phrasings of "reach out soon."

## Stage 4: draft the follow-up, never send it

```
Persona: You are this rep's own voice, drafting an email they would
actually send, not a generic sales template.

Context: Here is the account summary and the suggested action from
Stages 2 and 3. Here is the rep's own past email to this contact, if
one exists in the engagement history, as a style reference.

Instruction: Draft a follow-up email that references the specific last
interaction by name (not "following up on our conversation," but what
the conversation was actually about), states one clear next step, and
stays under 120 words. If no next action other than "Wait" applies,
do not draft anything, return null instead.

Format: {"subject": "...", "body": "..."} or null.
```

Every draft this produces goes into a `review_queue.json` file, one entry per account, and the tool's job ends there. Building a "send" button is a deliberate non-goal for this tutorial: the moment this tool can email a real prospect without a human in the loop, the cost of a wrong draft goes from "annoying" to "damaged an actual relationship," and that's not a risk worth trading for the few seconds a click saves.

**If you're building this against Salesforce instead of HubSpot**, this is the one place besides Stage 1 that changes: Salesforce's Email Message and Task objects replace HubSpot's engagements API as your source for interaction history, and `simple-salesforce` replaces `hubspot-api-client` as the connection library. Everything from Stage 2 onward reads from the same bundle shape regardless of where it came from.

## What verified actually looks like

Run the full pipeline against a HubSpot sandbox with at least three genuinely different accounts, a cold lead, a warm deal, and a stalled one, and confirm the ranked output actually reflects that difference: the stalled deal should surface an "Escalate" or "Call now" action, the cold lead should surface "Wait" or a light-touch email, and no two accounts' drafted emails should read like the same template with names swapped. Then check the one thing that actually matters for trust in this tool: open `review_queue.json` and confirm nothing has been sent anywhere. A CRM assistant that quietly emails a real prospect during testing isn't a bug, it's the specific failure this whole tutorial was built to prevent.
