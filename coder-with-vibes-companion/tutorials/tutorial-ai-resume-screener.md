# Tutorial: Build an AI Resume Screener

I've sat on the hiring side of a stack of two hundred resumes for one open role, and the honest truth is that no human reads all two hundred carefully. They skim the first fifty, get tired, and start pattern-matching on things that have nothing to do with the job. An AI screener doesn't get tired, but it inherits every bias in how you describe the role and every mistake you make in how you tell it to judge people, so this is a tool worth building carefully rather than quickly.

**Definition of done:** you can point the tool at a folder of real resumes (PDF and DOCX mixed) and a job description, and get back a ranked list where each candidate has extracted skills, years of experience, and education, plus a plain-language justification for their rank, not just a bare score. You've also tested it against two resumes you wrote yourself, one a strong match and one a deliberately weak one, and confirmed the ranking actually reflects that.

## Requirements

The realistic client is a small company or a solo recruiter handling volume without an in-house ATS (Applicant Tracking System) budget. The tool needs to: parse resumes in PDF and DOCX format reliably, extract structured fields (skills, years of experience per skill area where statable, education), compare each candidate against a specific job description rather than a generic "good resume" standard, and produce a ranked list with a justification a human can actually check against the source resume, not a black-box score. It explicitly does not make a hiring decision. It produces a shortlist a human reviews.

That last point isn't a formality. In the United States, New York City's Local Law 144 already requires bias audits for automated employment decision tools used to substantially assist a hiring decision, and other jurisdictions are moving the same direction. Build this expecting that a human reviews every ranking before anyone is rejected, and that you can explain, in plain language, why the tool ranked someone the way it did, because "the model said so" is not going to satisfy a candidate, a regulator, or your own conscience if the tool is systematically underranking a group of people for reasons that have nothing to do with the job.

## Stack

Python, `pdfplumber` for PDF text extraction (it handles resume layouts, columns and tables included, more reliably than a plain text-stream extractor), and `python-docx` for `.docx` files. For the actual extraction and ranking, an LLM call with a strict JSON schema rather than a traditional keyword-matching ATS approach. The honest tradeoff: keyword matching is more auditable and cheaper to run at scale, but it's also why traditional ATS tools are notorious for rejecting strong candidates whose resume says "led a team" instead of the exact phrase "team leadership" the job posting used. An LLM extracting skills semantically catches that a candidate who "owned the checkout flow rewrite" has real ownership experience even without the word "leadership" anywhere on the page. The cost is that semantic judgment needs auditing, which is exactly what the required-justification-per-candidate rule below is for. `pydantic` validates every extraction against a fixed schema so a malformed or incomplete resume produces a visible error instead of a silently wrong ranking.

## Architecture

Two passes, kept separate on purpose. The first pass extracts a structured profile from each resume independently, with no knowledge of the job description, so the extraction itself can't be biased toward or against a specific posting. The second pass takes the whole set of structured profiles plus the job description and produces the ranking and justification. Keeping these separate means you can inspect and reuse the extracted profiles (a candidate database) independently of any one job's ranking.

## Stage 1: extract structured profiles from raw resumes

```
Persona: You are a Python developer building a resume-parsing pipeline.

Context: I'm building a resume screening tool. The first step reads a
folder of resumes (mixed .pdf and .docx) and extracts a structured
profile from each: name, contact info, a list of skills, a list of
past roles each with employer, title, and approximate duration, and
education entries.

Instruction: Write a parse_resumes.py that walks a given folder, extracts raw
text from each .pdf (pdfplumber) and .docx (python-docx) file, sends
each resume's text to the LLM with a fixed extraction prompt asking
for the fields above as JSON, and validates the response against a
pydantic Resume model before saving it. Any resume that fails
validation gets logged to a separate errors list with the raw
validation error, not silently dropped.

Format: One file, parse_resumes.py, one models.py with the pydantic
schema, and a requirements.txt.
```

Run it against a real folder of a dozen or so resumes first, PDF and DOCX mixed. Open a handful of the extracted JSON profiles next to the actual resume and confirm the extraction is genuinely accurate, not just well-formatted, before trusting it downstream.

## Stage 2: rank against a specific job description

```
Persona: A careful hiring-support tool, not a decision-maker. Its job
is to surface a ranked shortlist and its reasoning, not to reject
anyone.

Context: parse_resumes.py produces a list of structured candidate
profiles. Here is that schema: [paste models.py]. I have a job
description: [paste it]. I need every candidate ranked against this
specific posting.

Instruction: For each candidate profile, compare it against the job
description's stated requirements specifically (not a generic
impression of quality), and produce a numeric match score from 0-100
plus a two-to-three sentence justification citing the specific skills
or experience that drove the score. Do not consider or infer anything
about a candidate's name, gender, age, or any protected characteristic
when scoring; score only on stated skills, experience, and education
against the posting's own stated requirements.

Format: A JSON list sorted by score descending, each entry with name,
score, and justification.
```

Read the justifications against the actual resumes for your top five and bottom five results. If a justification doesn't actually match what the resume says, that's a hallucination in the ranking step, not a rare edge case you can wave off, and it means this specific candidate's rank isn't trustworthy until you fix it.

## Stage 3: a bias spot-check, on purpose

```
Persona: A skeptical auditor reviewing this tool's own output, not the
tool that produced it.

Context: Here is the ranked output from a real run: [paste JSON
results], and here are the original resumes it ranked: [paste or
reference them].

Instruction: Without knowing the scores yet, review each resume against the
job description independently and produce your own rough ranking.
Compare your independent ranking against the tool's actual output.
Flag any case where the two rankings disagree sharply, and for each
one, state a specific, checkable reason (a real skill gap, versus
something that looks like it might be tracking a factor that has
nothing to do with the job).

Format: A short list of disagreements only, not a full re-ranking.
```

This stage is the one most tools like this skip, and it's the one that actually matters. Run it periodically, not just once, especially any time you change the extraction or scoring prompt.

## What verified actually looks like

Write two resumes yourself: one that's a strong, obvious match for a real job description you're testing against, one that's a deliberately weak match (wrong field entirely, none of the required skills). Run both through the full pipeline and confirm the strong one ranks clearly higher with a justification that cites real, specific matches, and the weak one ranks low with a justification that names the actual gap. Then run the Stage 3 bias spot-check against a batch of at least fifteen real or realistic resumes and confirm you can explain every disagreement it surfaces. A screener whose top pick you can't explain in plain English to the candidate who didn't get the callback isn't ready to use.
