# Tutorial: Build an AI Invoice Processor

Every small business I've talked to about their books has the same story: invoices arrive by email, as photos, as PDFs from six different vendors in six different formats, and someone spends a chunk of every week manually typing the same fields, vendor, amount, due date, into whatever accounting software they use. It's exactly the kind of tedious, high-volume, low-judgment work that's worth automating, and exactly the kind of work where a silent extraction error costs real money, so this tutorial treats validation as seriously as extraction.

**Definition of done:** you can point the tool at a folder of real invoice PDFs and photos, and it extracts vendor, invoice number, date, line items, and total for each one, flags anything that doesn't validate (a total that doesn't match the sum of line items, a due date in the past, a vendor it's never seen before), and only pushes the ones that pass validation toward the accounting system, with everything else queued for a human to look at. You've tested it against one deliberately malformed invoice (a total that's wrong) and confirmed it gets flagged, not silently posted.

## Requirements

- Ingests both native PDF invoices and photographed or scanned ones.
- Extracts vendor name, invoice number, invoice date, due date, line items (description, quantity, unit price), and total, as structured data, not a text blob.
- Validates every extraction: the line items must sum to the stated total (within a small rounding tolerance), the invoice number must not already exist in the system (no accidental double-payment), and the due date must be a real, plausible date.
- Never auto-posts a payment or a bill without a human confirming it, only ever prepares a validated, ready-to-approve record.
- Produces an audit trail: what was extracted, what validation ran, who approved it, and when.

The realistic client is a small business owner or bookkeeper handling twenty to a hundred invoices a month, currently doing this by hand, who cannot afford (and doesn't need) an enterprise-scale document-processing contract.

## Stack

For OCR and structured extraction, the honest choice depends on scale, and it's worth stating the tradeoff plainly rather than picking one and pretending it's the only option. `pytesseract` (open-source Tesseract OCR) plus an LLM call to structure the raw text is free, flexible, and good enough for the volume this tool targets. AWS Textract's `AnalyzeExpense` API is a purpose-built, paid alternative trained specifically on invoices and receipts, meaningfully more accurate on messy scans and unusual layouts at real volume, and worth switching to once you're processing more than a few hundred invoices a month and the per-page cost is smaller than the time an extraction error costs you. This tutorial builds the `pytesseract`-plus-LLM version, because it's the one a reader can run entirely for free while learning the pattern; the swap to Textract later is a change to one module, not a redesign.

For the accounting-system side, QuickBooks Online's REST API is the realistic target, since it's the accounting software an actual small-business client is most likely already using, and it has a genuine sandbox environment for testing without touching real financial data.

## Architecture

Three stages, and the boundary between the second and third is the one that matters most: extraction and validation happen automatically, but nothing crosses into the accounting system without a human-approved step in between. `extract.py` turns a raw file into a structured, unvalidated record. `validate.py` runs the specific checks above and produces a pass/fail plus a list of specific reasons for any failure. Only records that pass validation, and that a human has explicitly approved, get written by `post.py` to QuickBooks, and every write is logged with who approved it.

## Stage 1: extract structured data from a raw invoice

```
Persona: You are a Python developer building a document-extraction
pipeline.

Context: I'm building an invoice processor. The first step takes a
single invoice file (PDF or image) and produces raw text, using OCR
for anything that isn't already text.

Instruction: Write an extract.py that: (1) if the file is a PDF, checks
whether it has an extractable text layer (PyMuPDF can tell you this)
and uses it directly if so, (2) otherwise (a scanned PDF or an image
file), runs pytesseract OCR on it, (3) sends the resulting text to the
LLM with a fixed prompt asking for vendor, invoice_number,
invoice_date, due_date, line_items (each with description, quantity,
unit_price), and total, as JSON, (4) validates the response against a
pydantic Invoice model.

Format: One file, extract.py, one models.py with the pydantic schema,
and a requirements.txt (note that pytesseract needs the Tesseract
binary installed separately from the pip package).
```

Run it against at least one genuinely messy scanned invoice, not just a clean native PDF, before moving on. If the OCR output is garbled, fix that before you build anything on top of it, since every later stage inherits this step's mistakes.

## Stage 2: validate before anything touches real money

```
Persona: A skeptical accounts-payable clerk, not a rubber stamp.

Context: extract.py produces a structured Invoice record. Here is the
schema: [paste models.py]. I need this validated before it's ever
treated as ready to pay.

Instruction: Write a validate.py with a function that checks: (1) the sum of
line_items' (quantity × unit_price) matches the stated total within
one cent, (2) invoice_date and due_date both parse as real, plausible
dates and due_date is not more than one year in the future, (3) the
invoice_number does not already exist in a provided list of
previously-processed invoice numbers (prevent double-payment). Return
a ValidationResult with a pass/fail boolean and a list of specific
failure reasons, never just "invalid."

Format: One file, validate.py, plus at least three test cases: one
clean invoice that passes, one with a total that doesn't match its
line items, one with a duplicate invoice number.
```

Deliberately break an invoice yourself, change one line item's price so the total no longer matches, and confirm validate.py catches it with a specific, correct reason, not a generic failure.

## Stage 3: prepare the QuickBooks record, human approval required

```
Persona: You are a Python developer wiring a real accounting-system
write, with the explicit constraint that nothing writes without a
human in the loop.

Situation: validated invoices need to become QuickBooks Online Bill
records, but a validated extraction is not the same as an approved
payment, and this step must never blur that line.

Cast: A careful integration engineer who treats every write to a
real financial system as something a human specifically signed off
on, not something the pipeline decided on its own.

Rules: Never call the QuickBooks create-Bill endpoint automatically.
Only ever write a record after a human has explicitly confirmed it
by ID. Log every actual write with who approved it, and when. Use
the QuickBooks sandbox company for all testing, never a real
company file.

Input: A validated Invoice record that has passed validate.py, plus
a human-provided approval confirmation (an explicit function call or
CLI flag, not an assumption).

Product: A prepare_bill.py that builds the QuickBooks Bill payload
from a validated Invoice record, and a separate post_approved_bill.py
that only runs given both the payload and an explicit approval,
writes it via the QuickBooks API, and appends a line to an audit log
(invoice number, amount, approved by, timestamp).

Test: Before returning, confirm the payload's total matches the
validated Invoice's total exactly, and refuse to build a payload for
any Invoice record that doesn't carry a passing ValidationResult.
```

Test this stage entirely against the QuickBooks sandbox environment. Confirm a bill you approve actually appears correctly in the sandbox company, and confirm, explicitly, that running `prepare_bill.py` alone, without the separate approval step, does not write anything.

## What verified actually looks like

Run the full pipeline against a folder with at least ten real or realistic invoices, including one native PDF, one scanned image, and one you've deliberately broken (mismatched total). Confirm the clean ones extract correctly, validate, and are ready for approval; confirm the broken one is flagged with the specific, correct reason; and confirm nothing reaches the QuickBooks sandbox without you explicitly approving it by invoice number. Check the audit log after a test run and confirm every write is traceable to a specific approval. An invoice processor that can't show you who approved a payment and when isn't ready for anyone's real books.
