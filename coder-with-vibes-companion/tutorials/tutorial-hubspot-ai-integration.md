# Tutorial: Build a HubSpot AI Integration

The same question as the Salesforce tutorial in this same directory, what's the real status of this account, shows up just as often on HubSpot, usually at a smaller company without a dedicated sales-ops team to build internal tools. This version adds one more genuinely useful piece: a draft outreach email personalized from what the CRM actually knows about the contact, not a generic template with a first name dropped in.

## Requirements

The realistic client is a small marketing or sales team on HubSpot, not an enterprise Salesforce-scale org. Concrete capabilities:

- Answer a plain-English status question about a contact or deal with real figures from HubSpot, not an approximation.
- Draft a personalized outreach email for a specific contact, using their real CRM properties and recent engagement history (email opens, form submissions, page views if tracked), saved as a draft, never auto-sent.
- Produce a weekly pipeline digest: deals by stage, anything stalled past a defined number of days.

Done means: a rep asks about a real contact and gets figures matching the HubSpot record itself, and a drafted outreach email that actually references something real about that specific contact rather than reading like it could've been sent to anyone.

## Stack

**The HubSpot API (v3), authenticated with a private app access token.** HubSpot's own current guidance treats private apps, built on top of OAuth, as the modern path for a single-account integration, where the older API-key ("hapikey") method is the legacy one HubSpot's newer documentation has moved away from. For a tool built for one company's own HubSpot account, a private app with narrowly scoped permissions (`crm.objects.contacts.read`, `crm.objects.deals.read`, no send-email scope at all) is the right, simple choice, the same reasoning as the Shopify and WooCommerce tutorials' custom-app tokens, without the overhead of a public OAuth app meant for distribution across many accounts.

**HubSpot's CRM Search API for direct lookups, not a vector index**, the third tutorial in this directory to make that same call, for the same underlying reason as Jira and Salesforce: contacts and deals are structured records with real properties, and a filtered search request beats semantic search on both accuracy and cost.

## Architecture

Two direct-lookup functions handle the core status questions: one searches contacts by name or email and returns their real properties plus recent engagement events, the other searches deals by name or associated contact and returns stage and value. The outreach-draft generator is the one piece that composes multiple data points, a contact's actual properties (company, role, recent activity) plus their engagement timeline, into a genuinely personalized draft, saved locally, never touching HubSpot's own email-send API at all so there's no path to an accidental real send. The pipeline digest runs on a schedule against a fixed CRM Search query, not freehand translation, since it's a recurring, well-defined report.

## Stage 1: private app and a first real lookup

```
Persona: You are a Python developer building a HubSpot integration.

Context: I've created a private app in HubSpot with
crm.objects.contacts.read and crm.objects.deals.read scopes, and
generated an access token. Deliberately no email-send scope at all.

Instruction: Write a smoke-test script that calls the CRM Search API
(POST /crm/v3/objects/contacts/search) for the 10 most recently
modified contacts and prints their name and email.

Format: main.py, requirements.txt, a .env.example (never the token
itself).
```

## Stage 2: contact and deal status lookup

```
Persona: You are a Python developer building direct CRM lookups.

Context: Basic API access works. Here's that code: [paste it]. I need
to look up a specific contact by name or email, and a specific deal by
name or associated contact, with real current property values.

Instruction: Write get_contact(query) and get_deal(query) functions using the
CRM Search API, and get_engagement(contact_id) that pulls recent
engagement events (emails, form submissions, page views) via the
engagements API. Wire all three into a single ask() function routing
a plain-English question to the right lookup.

Format: Extend the project with crm.py and assistant.py, plus a CLI
loop.
```

## Stage 3: the personalized outreach draft

```
Persona: You are a Python developer building a genuinely personalized
draft generator, using the SCRIPT framework from Appendix A because
this output is meant to represent a real person's outreach.

Situation: I have a contact's real properties and engagement history.
I want to draft an outreach email that actually references something
specific and true about this contact, not a generic template.

Cast: An experienced sales rep who writes short, specific, honest
outreach, not a marketing-copy generator padding a template with a
first name.

Rules: Every specific claim in the draft (a page they visited, a form
they filled out, their actual company or role) must trace back to a
real property or engagement event pulled in this session, nothing
invented. Never call any HubSpot send-email endpoint. Keep it under
150 words.

Input: The contact's CRM properties and their engagement timeline from
Stage 2.

Product: A draft email, subject and body, saved to a local file, never
transmitted anywhere by this tool.

Test: Before returning, confirm every specific claim in the draft
actually matches a real value from the input data, not a plausible-
sounding guess.
```

## Stage 4: the pipeline digest

```
Persona: You are a Python developer building a scheduled report.

Context: I need a weekly digest of open deals grouped by stage, and
deals with no stage change in more than a defined number of days.

Instruction: Write a pipeline_digest() function using a fixed CRM Search
query against deals, grouped and filtered as above, formatted into a
short, readable summary.

Format: Extend the project with a scheduled report.py, output to
wherever the team actually reads a weekly digest.
```

## What verified actually looks like

Look up a real contact and confirm every returned property matches the actual HubSpot record. Generate an outreach draft for a contact you know well and confirm every specific claim in it is actually true, not a plausible invention, this is the single most important check in this whole tutorial, since a wrong personal detail in outreach is worse than no personalization at all. Run the pipeline digest against a pipeline with a known stalled deal and confirm it's flagged. Confirm, in HubSpot's private app settings, that no send-email scope was ever granted, so the "never sent automatically" rule is enforced at the credential level, not just in the prompt.
