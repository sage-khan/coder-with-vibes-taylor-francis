# Tutorial: Build an AI Contract Analyzer

A vendor contract, a lease, a services agreement, most of them are twenty pages of mostly-boilerplate with three or four clauses that actually matter buried somewhere in the middle: when it auto-renews, what happens if either side wants out early, who's actually on the hook if something goes wrong. Reading every contract that closely, every time, is exactly the kind of work a small business or a solo consultant doesn't have the hours for, and exactly the kind of work where "I skimmed it" is how someone ends up locked into a two-year auto-renewal they meant to cancel.

**Definition of done:** you can point the tool at a contract PDF and get back a structured summary, key dates (start, end, renewal deadline), the obligations each party actually has, and a flagged list of the clause types this tool is specifically built to catch, unlimited liability, automatic renewal, unilateral termination rights, each one quoted directly from the contract text, not paraphrased into something that might not match. You've tested it against a contract you've written yourself with a deliberately buried auto-renewal clause and confirmed it gets caught.

## Requirements

- Extracts key dates: effective date, term length, renewal terms, and any notice period required to cancel.
- Extracts each party's actual obligations, stated plainly, not just a list of clause headings.
- Flags a specific, named set of high-risk clause types: automatic renewal, unlimited or uncapped liability, unilateral termination in one party's favor only, exclusivity requirements, and any indemnification clause, quoting the exact contract language for each flag, not a summary of it.
- Never states a legal conclusion ("this clause is unenforceable," "you should sign this"). It surfaces what the contract actually says and flags what's worth a closer look, and stops there.

This last point is the one to hold firm on. This tool is a first read, not a lawyer, the identical discipline Appendix E applies to its own legal-review example: worth a real attorney's review before anyone relies on it for a contract that actually matters, and this tutorial is telling you that as directly as it can rather than letting the tool's confident-sounding output imply otherwise.

## Stack

Text extraction with `pdfplumber` for native PDFs and `python-docx` for `.docx` contracts, the same pairing as the resume screener earlier in this directory, since it handles the mixed-layout, sometimes-scanned reality of how contracts actually arrive. For the actual analysis, an LLM call against a fixed extraction schema (`pydantic`) rather than a dedicated commercial contract-lifecycle-management tool like Ironclad or Kira. The honest tradeoff: enterprise CLM platforms are trained and tuned on huge proprietary contract corpora with maintained clause libraries, and they'll outperform a general-purpose LLM prompt on edge cases and jurisdiction-specific nuance. They also cost real money and are built for a legal team processing hundreds of contracts, not a freelancer or small business reviewing a handful a month. An LLM-based tool built to this tutorial's standard, quote the actual clause rather than paraphrase it, flag rather than conclude, gets a solo user most of the practical value at a cost of an API call instead of a SaaS contract, provided the human reading the output still treats it as a first pass.

## Architecture

A single extraction pass produces the structured summary and the flagged-clause list together, since both need the same underlying read of the contract text and there's no benefit to separating them the way the resume screener separates extraction from ranking. What matters architecturally is the output contract: every flagged clause carries the literal quoted text and (where the source format supports it) a page reference, so a human can jump straight to the source rather than trusting the tool's characterization of it.

## Stage 1: extract structured contract data

```
Persona: You are a Python developer building a contract-analysis tool.

Context: I'm building a contract analyzer. Given the raw text of a
contract (already extracted from PDF or DOCX), I need it broken down
into effective date, term length, renewal terms (including any notice
period required to avoid auto-renewal), and a plain-language list of
each named party's actual obligations.

Instruction: Write an analyze_dates.py with a function that sends the
contract text to the LLM with a prompt asking specifically for these
fields as JSON, and validates the response against a pydantic
ContractSummary model. If a field genuinely isn't present in the
contract (no explicit renewal clause, for instance), the field should
be null, not guessed at.

Format: One file, analyze_dates.py, one models.py with the pydantic
schema, and a requirements.txt.
```

Run this against a real contract and check the extracted dates and obligations against the actual document yourself before trusting the next stage.

## Stage 2: flag the specific high-risk clauses

```
Persona: A careful contract reviewer whose entire job in this step is
finding specific risk patterns, not summarizing the whole document.

Context: Here is the raw contract text: [paste it]. I need it checked
specifically for five clause types: automatic renewal, unlimited or
uncapped liability, unilateral termination rights favoring only one
party, exclusivity requirements, and indemnification clauses.

Instruction: For each of the five clause types, search the contract text
specifically for it. If found, quote the exact relevant text verbatim
(do not paraphrase or summarize the quote itself) and state in one
sentence why this specific clause type is worth a closer look. If a
clause type genuinely isn't present, say so explicitly rather than
omitting it silently, so the reader knows it was checked for and not
just missed.

Instruction: Do not state whether any clause is enforceable, fair, or
advisable. Quote and flag only.

Format: A JSON list, one entry per clause type, each with: clause_type,
found (boolean), quoted_text (or null), and a one-sentence reason it's
flagged.
```

Check every quoted_text field against the actual contract, character by character if you're being properly paranoid the first few times you run this. A quote that's been silently altered, even slightly, defeats the entire point of quoting instead of summarizing.

## Stage 3: test the failure mode on purpose

Write a short contract yourself with a deliberately buried auto-renewal clause, a sentence like "this agreement renews automatically for successive one-year terms unless written notice is provided at least ninety days prior to the then-current term's expiration," dropped into paragraph twelve of an otherwise unremarkable document. Run it through Stage 2.

If the tool misses it, that's the exact failure this whole project exists to prevent, worth diagnosing before you trust the tool on a contract that matters. Check first whether the clause language is genuinely ambiguous (a poorly-worded renewal clause is a real thing that happens) before assuming the prompt needs rewriting.

## What verified actually looks like

Run the full pipeline against three contracts: a straightforward one with no auto-renewal or unusual liability terms (should come back with an accurate summary and all five clause-type checks correctly returning "not found"), your own deliberately buried-clause test contract from Stage 3 (should catch it, quoted correctly), and one real contract you already know the terms of from having read it yourself (compare the tool's extracted dates and obligations against what you already know, field by field). A tool that only catches an obvious, front-and-center auto-renewal clause isn't doing the job; the entire value proposition is catching the one buried in paragraph twelve.
