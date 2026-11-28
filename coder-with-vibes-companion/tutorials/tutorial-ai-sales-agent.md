# Tutorial: Build an AI Sales Agent

**Goal:** a pipeline that takes a new CRM lead, researches one genuine, verifiable fact about them, drafts a personalized first-touch email around that fact, holds it for human approval, and only after approval sends it and logs the touch back to the CRM, with a follow-up sequence that pauses itself the moment the lead actually replies.

**Definition of done:** running the pipeline against three real (or realistic test) leads produces three drafts, each one referencing a specific fact you can independently verify is true and actually about that lead, none of them sent without your explicit approval, and a reply logged against one lead correctly cancels its pending follow-up.

## Requirements

The realistic client is a small sales team's SDR (sales development rep) function, drowning in the tedium of personalizing outbound email at any real volume, where the honest failure mode of doing this with AI carelessly is a flood of emails that are personalized in name only, "Hi {{first_name}}, I saw you work at {{company}}," which reads as more insulting than a generic template would have, because it performs personalization it didn't actually do. The tool needs to produce email that references something real and specific, needs a human in the loop before anything sends (deliverability, consent, and a company's actual reputation are all real stakes here, not just code-quality ones), and needs to actually track replies so a lead who already responded doesn't keep getting mechanically nudged by a sequence that doesn't know they replied.

## Stack

Python, the Anthropic API for research-synthesis and drafting, the HubSpot API for CRM (its free-tier developer API is genuinely usable for a tutorial without a paid seat, unlike Salesforce, which requires a paid developer org to get real API access), and a real email-sending API (SendGrid or Postmark, either is fine, Postmark specifically markets itself on strong deliverability practices worth knowing about if this goes to production) rather than SMTP by hand, since a provider's dedicated sending infrastructure matters enormously for whether your email lands in an inbox or a spam folder at any real volume.

For the "research" stage specifically, resist the temptation to let the model freely browse and summarize whatever it finds. Feed it a small number of specific, fetched sources (the company's own about page, a specific recent press mention if one exists) and instruct it to draw only from what's actually in front of it. An email that confidently references a fact the model quietly invented is a worse outcome than a generic one, because it actively damages trust the moment the recipient notices, and recipients notice.

## Architecture

A CRM webhook (or, for this tutorial, a polling loop against HubSpot's API) fires when a lead enters a specific pipeline stage. An enrichment step fetches a small, specific set of real sources about the lead's company. The drafting step gets those sources plus the lead's CRM fields and produces one email, which lands in a local review queue, a simple JSON file or a small SQLite table is enough, never sent automatically. A human reviews and approves (or edits) each draft. On approval, the send step fires via the email API and logs the activity back to the CRM. A separate follow-up scheduler checks, some fixed number of days later, whether the lead has replied (via the CRM's own reply-tracking, if your email API supports thread-tracking, or a simple "has this contact's CRM record been updated since we sent" check) and only queues a follow-up draft, itself subject to the same approval gate, if there's genuinely been no reply.

## Stage 1: pull a lead and extract what you actually have

```
Cast: A Python developer building the first stage of a sales-outreach
pipeline, focused on getting real lead data out of the CRM reliably.

Instruction: Write get_new_leads() using the HubSpot API, returning leads
currently in a specific pipeline stage (read the stage ID from an
environment variable), with company name, contact name, role, and any
existing notes.

Format: One file, sales_agent.py, plus requirements.txt.
```

Run this against a real (sandbox is fine) HubSpot account with at least one test lead in the target stage. Confirm you're getting real, complete field data, not partial records.

## Stage 2: enrichment, with an explicit anti-invention rule

```
Situation: sales_agent.py can pull a lead's CRM fields. Before
drafting anything, I need to gather a small number of real, specific
facts about the lead's company, not a generic summary.

Cast: A careful research assistant who only reports what a source
actually says, never what's plausible for a company like this one.

Rules: Fetch and read only the specific sources provided, the
company's About page and, if available, one recent press mention.
Never state a fact you can't attribute to one of these specific
sources. If nothing specific and genuinely usable was found, say so
explicitly rather than returning a generic industry observation
dressed up as a specific fact.

Input: [the company's About page URL, fetched content]

Product: JSON: {"usable_fact": str or null, "source": "about_page"
or "press", "quote": the exact source text this is based on}.

Test: Before returning your answer, confirm the quote field is an
actual substring of the input content, not a paraphrase.
```

Run this against two or three real companies and manually verify the returned fact and quote actually match the source. This check matters more here than almost anywhere else in this tutorial.

## Stage 3: draft the email, and stop, don't send

```
Situation: I have a lead's CRM fields and one verified, specific fact
about their company. I need a short, genuinely personalized first-touch
email, not a template with fields swapped in.

Cast: An SDR who's done actual homework on this specific prospect and
writes the way a person who did that homework would, not a marketing
copywriter.

Rules: The email must reference the usable_fact specifically, not
generically. Maximum 120 words. No more than one call to action. Do
not use the words "synergy," "circle back," or "touch base." Do not
claim any prior interaction that didn't happen.

Input: [lead fields from Stage 1, usable_fact and quote from Stage 2]

Product: JSON: {"subject": str, "body": str}.

Test: Before returning, confirm the body actually references the
usable_fact specifically enough that a reader would believe you
looked at their company, not so vaguely it could apply to any
company in the same industry.
```

Save every draft to the review queue, a simple `queue.append({...}, status="pending")`. Nothing calls the send API from this stage. That's deliberate, and the next stage is the only place sending is allowed to happen.

## Stage 4: the approval gate and the actual send

```
Instruction: Write review_queue.py, a small CLI that lists pending drafts,
lets you approve, edit, or reject each one, and, only on approval,
calls send_email() via [your email API] and logs a "sales_email_sent"
activity back to the lead's HubSpot record.

Rules: send_email must never be called from anywhere except this
explicit approval path. No draft transitions from pending to sent
without a human calling approve() on it specifically.

Format: A simple terminal loop, one draft at a time, y/n/edit.
```

## Stage 5: the follow-up scheduler that actually checks for replies first

```
Instruction: Write check_followups() that finds leads sent an email more
than 4 business days ago with no logged reply activity on their
HubSpot record since the send, and generates a follow-up draft (using
the Stage 3 prompt pattern, referencing the original email rather
than starting cold) into the same review queue. If a reply activity
exists, skip that lead entirely and log why.

Format: Run this as a scheduled job (cron, per Chapter 4), reporting
how many follow-ups were queued and how many were skipped due to an
existing reply.
```

## What verified actually looks like

Run the full pipeline against three real or realistic test leads. For each: confirm the drafted email's specific claim is genuinely traceable to Stage 2's source quote, confirm nothing sent without your explicit approval in Stage 4, and confirm the CRM shows a logged send activity afterward. Then simulate a reply on one lead (manually add a reply-shaped activity to its CRM record) and run Stage 5, confirming that lead is correctly skipped with a stated reason while the other two, un-replied leads correctly get a follow-up draft queued. A sales agent that keeps following up with someone who already responded isn't automating sales, it's automating an annoyance.
