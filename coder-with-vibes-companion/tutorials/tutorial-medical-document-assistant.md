# Tutorial: Build a Medical Document Assistant

A friend who runs a small physical therapy practice once showed me her actual workflow for writing referral letters: read the intake notes, read the visit notes, read them again because she'd already forgotten what was in the first page, then type a summary from memory while hoping she hadn't missed a medication change. That's not a technology problem you solve by typing faster. It's an extraction-and-traceability problem, and it's a good one to build because the stakes are high enough that you can't get away with the sloppy version, which forces you to build the disciplined version from the start.

## Requirements

The realistic client here is a small clinic, a solo practitioner, or a medical scribe service, someone who spends real hours a week turning unstructured clinical notes into structured summaries and referral letters. The tool needs to:

- Ingest a clinical note, typed or scanned, and extract chief complaint, diagnoses mentioned, medications and dosages, allergies, and follow-up actions, into a fixed structured schema.
- Attach the exact source sentence to every extracted field, so a clinician can verify each one in seconds instead of re-reading the whole note.
- Refuse to fill in a field it can't support from the actual text, an empty field the clinician fills in by hand beats a confidently invented one.
- Generate a referral-letter draft from the structured extraction, not from the raw note directly, so the letter only ever contains what's already been verified.
- Keep a running audit log, one row per document processed, what was extracted and when, so a clinic can show its work if it's ever asked to.

## Stack

An LLM with structured output (Claude's tool-use/JSON schema mode or OpenAI's function calling) does the extraction, constrained to a `pydantic` schema so the output is a typed object, not a hopeful block of prose you have to parse yourself. For scanned notes, `pytesseract` (a Python wrapper around the open-source Tesseract OCR engine) turns the image into text before it ever reaches the model.

The real decision worth explaining is why this tutorial uses a general-purpose LLM with a strict schema instead of a dedicated clinical NLP library like scispaCy, which exists specifically for this kind of medical entity recognition and is trained on biomedical text. scispaCy is the right call once you're processing thousands of notes a day and need consistent, fast, offline extraction of standard entity types. For a small practice's actual volume, a handful to a few dozen notes a day, the LLM approach wins on flexibility: it handles a referral letter, a nurse's shorthand, and a specialist's dictation with the same pipeline, where a fixed NLP model would need retraining or a different pipeline for each. The tradeoff you're accepting is real, though: an LLM can still miss or misread something a trained clinical model wouldn't, which is exactly why the source-citation requirement above isn't optional.

## Architecture

A note comes in as text or an image. If it's an image, it goes through OCR first. The resulting text goes through one structured-extraction pass, schema-constrained, that returns the fields above plus a source quote for each. A local check then verifies every non-empty field actually has a matching quote before anything is trusted. Only after that check passes does a second pass turn the structured extraction into a referral-letter draft. Every step writes one line to the audit log: what document, what was extracted, when.

## Stage 1: define the schema and pull structured fields from one note

```
Persona: You are a Python developer building a clinical note extraction
tool for a small physical therapy practice.

Context: I'm building assistant.py. The first piece is a pydantic
schema for a single clinical note extraction: chief_complaint (str),
diagnoses (list of str), medications (list of objects with name and
dosage), allergies (list of str), follow_up_actions (list of str), and
a source_quotes dict mapping each populated field name to the exact
sentence from the note that supports it. Any field with no supporting
text in the note should be left empty, never guessed.

Instruction: Write the pydantic schema, and an extract_note(note_text) function
that calls the LLM with structured output constrained to this schema
and returns the parsed object.

Format: One file, assistant.py, plus requirements.txt.
```

Run it against a real (or realistically messy, de-identified) sample note first. Read the output against the source text yourself, field by field, before trusting the pipeline with a second note.

## Stage 2: verify every field against its own cited quote

```
Persona: You are a Python developer adding a verification step before
any extracted field is trusted.

Context: extract_note returns a structured object with a source_quotes
dict. I need a separate check that confirms, for every non-empty field,
its cited quote actually appears in the original note text (a
substring check is fine to start).

Instruction: Write a verify_extraction(note_text, extraction) function that
returns a list of any field whose citation doesn't actually appear in
the source text, and raises a clear warning rather than silently
passing bad output through.

Format: Extend assistant.py. Any field that fails verification gets
cleared and flagged in the output rather than kept.
```

## Stage 3: OCR for scanned notes

```
Persona: You are a Python developer adding OCR support to an existing
extraction tool.

Context: assistant.py currently accepts note text directly. I need it
to also accept a scanned note as an image file.

Instruction: Write an ocr_note(image_path) function using pytesseract that
returns the raw extracted text, and wire it into the CLI so an image
path routes through OCR before hitting extract_note.

Format: Extend assistant.py with a --image flag as an alternative to
--text.
```

## Stage 4: generate the referral letter from the verified extraction, not the raw note

```
Persona: You are a Python developer building the final output stage of
a clinical documentation tool.

Context: assistant.py can now produce a verified, structured
extraction from a note. I want a referral letter drafted from that
structured object only, never from the raw note text directly, so the
letter can never contain anything that wasn't already verified.

Instruction: Write a draft_referral_letter(extraction) function that produces
a plain-language referral letter using only the structured fields, and
an audit log entry (timestamp, source file, fields extracted) appended
to audit_log.csv on every run.

Format: Extend assistant.py. The letter output clearly states which
fields, if any, were left blank because the source note didn't support
them.
```

## Before this touches a real patient record

This is a drafting aid for a licensed clinician to review and sign off on, not a diagnostic tool, and it doesn't make the record-keeping and privacy obligations that apply to real patient data (HIPAA in the US, and whatever the equivalent is in your own jurisdiction) go away just because a script is doing the typing. Treat this exactly the way Appendix E treats its own legal-drafting example: worth a real compliance and clinical review before it touches anything that matters, and I'm telling you that directly rather than letting a fresh example borrow credibility it hasn't earned yet.

## What verified actually looks like

Run it against three things: a clean, realistic sample note (every extracted field should have a real, checkable citation), a note missing several expected fields on purpose (those fields should come back empty and flagged, not guessed), and a scanned image of a note (OCR text should route through the same verification as typed text, not skip it). A tool that only works on clean typed input isn't ready for a real intake folder.
