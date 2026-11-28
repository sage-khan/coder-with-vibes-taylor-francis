# Tutorial: Build an Insurance Claims Processor

Every independent insurance agent I've ever talked to has the same complaint: the actual coverage decision usually takes ten minutes, and the paperwork around it takes three days. A claim shows up as a stack of scanned forms, photos, a police report maybe, an old policy PDF, and somebody has to manually cross-reference all of it against the policy's own terms before anyone can even start deciding whether it's covered. That cross-referencing step, not the judgment call at the end, is exactly the kind of tedious, error-prone, well-defined work a structured pipeline handles better than a tired person on their fourth claim of the day.

## Requirements

The realistic client is a small independent insurance agency or a solo adjuster handling personal-lines claims (auto, home, renters), someone who needs the paperwork organized and cross-referenced before they make the actual coverage call, not a tool that makes that call for them. The tool needs to:

- Ingest a claim packet: the policy document, the claim form, and any supporting evidence (photos, receipts, a police or incident report), and extract the relevant fields from each.
- Cross-reference the claimed loss against the policy's actual coverage limits and exclusions, citing the specific policy clause for every match or mismatch.
- Flag missing required documentation (a claim over a certain amount with no supporting receipt, an auto claim with no police report where one is required) before the packet moves forward.
- Never approve or deny a claim. It produces a structured cross-reference an adjuster reviews and decides on.
- Keep an audit trail, one row per claim, what was checked and when, so the agency can show its work.

## Stack

Python, an LLM with structured output for extracting policy terms and claim details into a `pydantic` schema, and `pytesseract` for any scanned or photographed document, the same OCR approach as the medical-document tutorial and for the same reason: claims paperwork is frequently a phone photo of a paper form, not a clean digital original.

The real decision worth explaining is how the cross-reference step actually works, because "check the claim against the policy" sounds simple and isn't. It's tempting to just paste both documents into one prompt and ask "is this covered." Don't. That collapses two genuinely different questions, what does the policy actually say, and does the claim actually match it, into one ungrounded judgment call, which is exactly how a plausible-sounding but wrong answer gets treated as a real one. Instead, extract the policy's coverage limits and exclusions into their own structured object first, extract the claim's facts into a separate structured object, and only then run an explicit comparison between the two, each match or mismatch citing back to the specific clause and the specific claim fact it's based on. That extra step is the whole difference between a tool that reasons and a tool that guesses fluently.

## Architecture

Two independent extraction passes run first: `extract_policy` turns the policy PDF into a structured object of coverage types, limits, and exclusions with source citations. `extract_claim` turns the claim form and supporting documents into a structured object of what's being claimed, with the same citation discipline. A separate `cross_reference` function takes both structured objects, never the raw text, and produces a list of matches and mismatches, each one pointing at a specific policy clause and a specific claim fact. A `check_completeness` function flags missing required documentation based on the claim type and amount. Every run appends one row to an audit log.

## Stage 1: extract structured coverage terms from the policy

```
Persona: You are a Python developer building an insurance
claims-processing tool.

Context: I'm building processor.py. The first piece is extracting a
policy PDF into a structured object: coverage_types (list of objects
with type, limit, and deductible), exclusions (list of objects with
description and source_quote), and policy_number, insured_name.

Instruction: Write a pydantic schema and an extract_policy(pdf_path) function
using structured-output LLM extraction, with pytesseract as a fallback
for scanned policy pages. Every exclusion needs a source_quote from the
actual policy text.

Format: One file, processor.py, plus requirements.txt.
```

## Stage 2: extract structured claim facts

```
Persona: You are a Python developer adding claim extraction to an
existing policy-extraction tool.

Context: processor.py can extract structured policy data. I need a
parallel extract_claim function: claim_type, amount_claimed,
incident_date, incident_description, and a list of supporting_documents
actually present in the packet (each with type and a source reference).

Instruction: Write the schema and extract_claim(claim_packet_paths) function,
handling both text and scanned/photographed documents via pytesseract.

Format: Extend processor.py.
```

## Stage 3: cross-reference claim against policy, citing both sides

```
Persona: You are a Python developer building the actual
coverage-cross-reference logic.

Context: processor.py can extract structured policy and claim data
separately. I need a cross_reference(policy, claim) function that
compares them explicitly: for the claim's coverage type, does a
matching coverage_type exist in the policy, is the claimed amount
within the limit, and does any exclusion's source_quote apply to this
specific claim's incident_description. Each output item states the
claim fact, the specific policy clause it's checked against, and a
match/mismatch/needs-review verdict.

Instruction: Write cross_reference. It must never output "covered" or "denied"
directly, only the structured comparison, so the actual coverage
decision stays with the adjuster.

Format: Extend processor.py. Print the cross-reference as a table:
claim fact, policy clause, verdict.
```

## Stage 4: flag missing documentation before the packet moves forward

```
Persona: You are a Python developer adding a completeness check.

Context: processor.py can extract and cross-reference claim data. I
need a check_completeness(claim) function using a small, explicit rule
table (e.g., claims over a threshold amount require a receipt or
estimate, auto claims require a police report if the amount exceeds a
threshold), and it should flag exactly which required document is
missing, not just say "incomplete."

Instruction: Write check_completeness and wire it to run before
cross_reference, appending one line to audit_log.csv per claim
processed (claim number, timestamp, documents checked, flags raised).

Format: Extend processor.py.
```

## Before this touches a real payout decision

This tool organizes and cross-references. It does not decide coverage, and I want that boundary to be structural, not just a disclaimer nobody reads, which is why Stage 3 is written to never emit an approve/deny verdict at all. Treat the actual coverage call the way Appendix E and the earlier tutorials in this directory treat their own regulated-domain examples: a licensed adjuster's judgment, informed by a faster, more complete paper trail, not replaced by one.

## What verified actually looks like

Run it against three things: a straightforward claim clearly within policy limits (cross-reference should show clean matches with correct clause citations), a claim you've deliberately built to hit a real exclusion (confirm it's flagged with the actual exclusion text cited, not a vague "may not be covered"), and an incomplete packet missing a required document for its claim type (confirm check_completeness catches it before cross-reference even runs). A processor that can be fooled by a missing receipt into treating a packet as complete isn't ready for a real claims queue.
