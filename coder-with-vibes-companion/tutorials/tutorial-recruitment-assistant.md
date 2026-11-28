# Tutorial: Build a Recruitment Assistant

A recruiter I know at a small agency once told me she spends more time scheduling interviews than actually evaluating candidates, three-way email threads trying to find a slot that works for a hiring manager, a candidate, and a panel of two other interviewers, repeated for every single role she's filling. The evaluation work is the job. The scheduling logistics are friction wearing a job title, and it's exactly the kind of coordination problem worth handing to a tool with real calendar access instead of a human doing email tag.

## Requirements

The realistic client is a small recruiting agency or an internal talent-acquisition team at a small company, someone managing multiple open roles at once who needs help with the coordination and first-pass screening around hiring, not the hiring decision itself. The tool needs to:

- Take a resume and a job description and produce a structured match summary: which required qualifications are met, which are missing, and a plain-language note on genuine strengths or gaps, never a numeric "score" presented as an objective ranking.
- Never reject or auto-advance a candidate. It surfaces a structured comparison; a human decides who moves forward.
- Coordinate interview scheduling across multiple people's stated availability, proposing real overlapping slots.
- Draft, but never send unreviewed, candidate communications (a rejection, an interview invite) for a human to approve before it goes out.
- Flag anything in a resume or job description that reads as a proxy for a protected characteristic (age-coded language like "recent graduate," gendered pronouns in a JD), so a human catches a bias risk before it becomes a pattern.

## Stack

Python, an LLM with structured output for the resume/JD matching (a `pydantic` schema, not a raw numeric score, deliberately), and a simple constraint-satisfaction pass for scheduling, not an LLM guessing at a shared time slot. Scheduling is genuinely a search problem, find the intersection of several people's available time ranges, and a plain Python function that intersects time windows is faster, cheaper, and more reliably correct than asking a model to reason about calendar math in natural language. Use the LLM for the parts that actually need judgment, matching qualifications, drafting communications, flagging biased language, and plain code for the parts that don't.

The real decision worth explaining is why the match summary is explicitly not a numeric score. A "78% match" reads as objective and precise in a way that invites a hiring manager to stop reading past the number, and it quietly launders a genuinely subjective judgment (how much does this particular gap actually matter for this particular role) into something that looks measured. A structured list of specific met and unmet qualifications, each traceable to actual resume text, keeps the judgment where it belongs, with the human reading it.

## Architecture

Two independent structured extractions run first: the job description gets parsed into required qualifications, preferred qualifications, and any flagged language. Each resume gets parsed into a candidate profile with the same qualification categories. A `match_candidate` function compares the two structured objects (never raw text) and produces the qualification-by-qualification comparison. A separate `find_overlap` function does plain interval-intersection math across a list of people's stated availability windows. A `draft_communication` function generates candidate messages that get written to a review queue, never sent directly.

## Stage 1: extract structured requirements from a job description

```
Persona: You are a Python developer building a recruiting-assistant
tool.

Context: I'm building assistant.py. The first piece is parsing a job
description into required_qualifications (list of str), preferred_
qualifications (list of str), and flagged_language (list of objects
with the phrase and why it's flagged, e.g. age-coded or gendered
language).

Instruction: Write a pydantic schema and a parse_job_description(jd_text)
function using structured-output LLM extraction.

Format: One file, assistant.py, plus requirements.txt.
```

## Stage 2: extract a structured candidate profile and compare

```
Persona: You are a Python developer adding resume parsing and
comparison to an existing job-description parser.

Context: assistant.py can parse a JD into structured requirements. I
need a parallel parse_resume(resume_text) function producing a
candidate profile (qualifications, years_experience, notable_gaps as
inferred from the resume, each with a source_quote), and a
match_candidate(jd, resume) function comparing the two structured
objects into a qualification-by-qualification met/unmet/unclear list,
never a single numeric score.

Instruction: Write both functions.

Format: Extend assistant.py. Print the comparison as a table:
qualification, status, supporting quote from the resume.
```

## Stage 3: build interval-based interview scheduling

```
Persona: You are a Python developer adding interview scheduling to a
recruiting tool, using plain interval math, not an LLM, for the
actual calendar logic.

Context: I have a list of participants, each with a list of available
time windows (start, end). I need to find real overlapping slots of at
least a given duration across all participants.

Instruction: Write a find_overlap(participants, min_duration_minutes) function
using standard interval-intersection logic, returning actual proposed
slots, or an explicit "no overlap found in the given windows" rather
than inventing a plausible-sounding time.

Format: Extend assistant.py. This function should have no LLM call in
it at all, pure deterministic logic, since calendar math doesn't
benefit from a language model's uncertainty.
```

## Stage 4: draft communications into a review queue, never auto-send

```
Persona: You are a Python developer adding a candidate-communication
draft stage, with a hard human-review gate before anything sends.

Context: assistant.py can match candidates and schedule interviews. I
want a draft_communication(candidate, comm_type, context) function
(comm_type being interview_invite or rejection) that writes a draft
message to a review_queue table, with status "pending_review," and
never calls any actual email-sending API directly.

Instruction: Write draft_communication and a separate, explicitly named
send_approved_message function that only sends a message whose status
has been manually flipped to "approved" by a human, logged with who
approved it and when.

Format: Extend assistant.py with a --review flag that lists everything
pending in the queue.
```

## Before this touches a real hiring decision

Match summaries, scheduling, and drafts are all support work; the actual advance-or-pass decision, and anything communicated to a real candidate, stays with a human every time, structurally, not just as a stated policy. Treat the flagged-language check the same way: a prompt to look closer, not a verdict, and revisit the flag list periodically against real, current guidance on hiring bias rather than a fixed list that quietly goes stale.

## What verified actually looks like

Run it against three things: a resume that's a strong match (the comparison should show specific met qualifications with real quotes, not a vague "good fit"), a resume missing a clearly required qualification (confirm it's flagged as unmet, not silently omitted), and a scheduling request with three participants whose windows only partially overlap (confirm find_overlap returns the actual intersection, not a slot that works for only two of the three). A scheduler that proposes a time one participant can't actually make isn't coordination, it's a fourth email in the thread.
