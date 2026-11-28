# Tutorial: Build a Legal Document Reviewer

A small business owner I know once signed a vendor contract without reading past page two, because the whole thing ran twenty-two pages of dense clauses and she had a business to run. The clause that actually mattered, an auto-renewal with a ninety-day cancellation window, was on page nineteen. That's not a story about carelessness. It's a story about a document format that actively resists being read under real time pressure, and it's exactly the kind of problem worth building a tool for, precisely because the stakes of getting it wrong are high enough that you can't ship the sloppy version.

## Requirements

The realistic client is a small business owner, a freelancer signing client contracts, or a solo practitioner at a small firm doing a first pass on routine agreements, someone who needs a fast, honest read on a contract before either signing it or sending it to an actual lawyer for the clauses that matter. The tool needs to:

- Ingest a contract (PDF or plain text) and extract every clause that falls into a fixed set of risk categories: termination and renewal terms, liability and indemnification, payment terms and penalties, confidentiality scope, and dispute-resolution/governing-law clauses.
- Attach the exact source text to every extracted clause, so nothing is a paraphrase the reader has to trust blind.
- Flag anything unusual relative to standard practice for that clause type, an indemnification clause with no cap, a renewal window shorter than thirty days, in plain language a non-lawyer can act on.
- Refuse to render a legal opinion. It flags what's there and what looks unusual. It never says "this is enforceable" or "you should sign this."
- Produce a one-page summary a non-lawyer can actually read in two minutes, not a restatement of the whole document.

## Stack

Python and an LLM with structured output (a `pydantic` schema, the same discipline as the medical-document tutorial above), for the same reason: a typed, schema-constrained extraction is checkable, and a wall of prose isn't. For PDF text extraction, `pdfplumber` over `PyPDF2`, specifically because contracts are often laid out in multi-column or table-heavy formats that `PyPDF2` mangles into unreadable text order, while `pdfplumber` exposes actual layout coordinates you can use to reconstruct reading order correctly.

The real decision worth explaining is why this doesn't use a dedicated legal-NLP model (something like a fine-tuned contract-clause classifier). Purpose-built legal NLP models exist and outperform a general LLM at scale, hundreds of contracts a day, consistent categories, no drift. For the realistic client here, a handful of contracts a month across genuinely varied formats and industries, a general LLM with a strict schema and a source-citation requirement wins on flexibility without the cost and maintenance burden of fine-tuning a specialized model you'd rarely fully utilize.

## Architecture

A contract comes in as PDF or text. If PDF, `pdfplumber` extracts text preserving reading order. The text goes through one structured-extraction pass that pulls clauses into the five risk categories above, each with a source quote. A local check verifies every quote actually appears in the source text, the identical verification step from the medical-document tutorial, because an extraction tool that can't prove its own citations is not a tool you can trust with something somebody's about to sign. Only after verification does a second pass generate the one-page plain-language summary, explicitly labeled as informational, not legal advice.

## Stage 1: extract text from a real contract PDF

```
Persona: You are a Python developer building a contract-review tool.

Context: I'm building reviewer.py. The first piece is reliable text
extraction from a contract PDF that preserves reading order, including
contracts with multi-column layouts or embedded tables.

Instruction: Write an extract_text(pdf_path) function using pdfplumber that
returns the full contract text with reading order preserved. Test it
against a real, multi-page contract PDF and confirm the extracted
text reads in the same order a human would read the page.

Format: One file, reviewer.py, plus requirements.txt.
```

## Stage 2: define the clause schema and extract with citations

```
Persona: You are a Python developer building the extraction core of a
contract-review tool.

Context: reviewer.py can extract raw contract text. I need a pydantic
schema for the five risk categories: termination_and_renewal,
liability_and_indemnification, payment_terms, confidentiality_scope,
dispute_resolution, each as a list of objects with a summary field and
a source_quote field. Any category with nothing found should be an
empty list, never a guessed clause.

Instruction: Write the schema and an extract_clauses(contract_text) function
using structured-output LLM extraction constrained to this schema.

Format: Extend reviewer.py.
```

## Stage 3: verify every citation, then flag what's unusual

```
Persona: You are a Python developer adding a verification and
risk-flagging pass.

Context: extract_clauses returns structured clauses with source
quotes. I need two things: a verify_clauses function confirming every
source_quote actually appears in the contract text (clearing and
flagging any that don't), and a flag_unusual function that compares
each extracted clause against a short, explicit list of common-practice
baselines (e.g., indemnification without a liability cap, renewal
notice windows under 30 days, unilateral termination rights for only
one party) and flags deviations in plain language.

Instruction: Write both functions. flag_unusual should never claim a clause
is unenforceable or advise for/against signing, only describe what
makes it unusual relative to the stated baseline.

Format: Extend reviewer.py. Print flagged clauses under their own
heading, separate from the full extraction.
```

## Stage 4: generate the one-page summary

```
Persona: You are a Python developer building the final output stage.

Context: reviewer.py now produces a verified, flagged extraction. I
want a one-page plain-language summary a non-lawyer can read in two
minutes: what this contract is, the five categories with a one-line
takeaway each, and the flagged items highlighted at the top.

Instruction: Write a generate_summary(extraction, flags) function producing
this summary as Markdown, with a fixed disclaimer line at the very top
and bottom: "This is an informational summary, not legal advice.
Consult a licensed attorney before signing."

Format: Extend reviewer.py with a --summary flag that prints just this
output.
```

## Before this touches a real signature

This is a first-pass reading aid, not a substitute for a lawyer, and I want to be direct about that rather than let the tool's own competence imply otherwise. Treat it exactly the way Appendix E treats its own legal-drafting example and the way the medical-document tutorial treats a clinical record: worth a real attorney's review before anyone relies on it for a contract that actually matters, and the tool's entire job is making sure that attorney's time gets spent on the clauses that are genuinely unusual, not on reading twenty-two pages cold.

## What verified actually looks like

Run it against three things: a standard, low-risk vendor agreement (most flags should come back clean), a contract with a genuinely unusual clause you've planted on purpose (an uncapped indemnification, a two-week auto-renewal window, and confirm it gets flagged by name), and a real multi-column contract PDF (confirm the extracted text is actually in reading order, not scrambled). A tool that silently reorders a contract's own clauses isn't ready to summarize one.
