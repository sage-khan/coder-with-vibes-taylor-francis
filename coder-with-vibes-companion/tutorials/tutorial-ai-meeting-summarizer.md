# Tutorial: Build an AI Meeting Summarizer

**Goal:** a tool that takes a raw meeting transcript and produces four genuinely distinct outputs, a summary, a list of decisions actually made, a list of tasks actually assigned, and a follow-up email ready to send, rather than one undifferentiated wall of text calling itself "notes."

**Definition of done:** you can run it against a real, messy meeting transcript (people talking over each other, tangents, a decision that gets revisited twice before it sticks) and get back a decision list that only includes things the group actually agreed on, a task list where every task names an owner, and a follow-up email a real person could send without editing it first.

## Requirements

The realistic client is anyone who leaves a meeting with a vague sense that "we decided something" and a to-do list that exists only in someone's head, the exact failure this book's own case studies elsewhere warn about when nothing gets written down. The tool needs to tell the difference between a decision (the group actually committed to something) and a suggestion that got raised and dropped, since conflating the two is worse than useless, it's actively misleading. Every task in the output needs an owner; a task with no name attached is a task nobody's actually accountable for. And the follow-up email needs to read like something a person wrote, not a bulleted dump of the other three outputs glued together.

## Stack

Python, the Anthropic API, and Pydantic for defining the four output shapes as real, validated types rather than hoping the model's JSON happens to parse. I looked at asking for everything in one unstructured prompt and decided against it: a summary, a decision list, a task list, and an email are four different jobs with four different failure modes (a decision list that includes a maybe, a task with no owner, a summary that's too long to actually get read), and Pydantic's structured-output support means a task without an owner field fails validation immediately instead of silently shipping. For turning actual audio into a transcript in the first place, OpenAI's Whisper (open-weight, runs locally) is worth knowing about as the natural upstream step, but it's out of scope here; this tool starts from text.

## Architecture

One function, `extract_meeting_data`, does the real work: it sends the full transcript to the model once, with a single structured-output schema covering all four fields, rather than four separate calls. This isn't just an efficiency choice, it's a correctness one: a decision and the task it spawned are related, and asking the model to see the whole transcript once while producing all four related outputs together keeps that relationship visible, instead of four independent calls that might disagree with each other about what actually happened in the meeting. `format_email` then takes the structured decisions and tasks and writes them into readable prose, a genuinely separate step from extraction, so the extraction logic stays testable independent of how the email happens to read.

## Stage 1: define what you're actually asking for

```
Persona: You are a Python developer defining structured output types
for an LLM application.

Context: I'm building meetingsum.py. Before generating anything, I
want the four output types defined precisely as Pydantic models, so
the model's response gets validated, not just hoped to be well-formed.

Instruction: Define four Pydantic models: Summary (a string, capped at
roughly 150 words), Decision (a string statement of what was decided,
plus the specific part of the transcript it's grounded in), Task (a
description, an owner name, and an optional due date if one was
actually stated), and a MeetingOutput model combining a summary, a
list of Decisions, a list of Tasks, and nothing else at this stage.

Format: One file, meetingsum.py, plus requirements.txt.
```

## Stage 2: extract, with the decision/suggestion distinction enforced

```
Persona: A careful meeting facilitator who takes notes for a living,
someone who never confuses "someone floated an idea" with "the group
decided," and never invents a task owner who wasn't actually named.

Context: meetingsum.py has the four output types defined. Here is that
code: [paste it]. I have a full meeting transcript to process:
[paste transcript].

Rules: Only include something in Decisions if the transcript shows the
group actually converging on it, not a single person's suggestion that
went unaddressed. Every Task must have an owner explicitly named in
the transcript, never infer or guess who's responsible; if a task was
raised with no clear owner, note that separately rather than assigning
it to whoever seems most likely. The summary must stay under the
150-word cap even for a long, meandering transcript.

Instruction: Write an extract_meeting_data function that sends the transcript
to the model with this rule set and returns a validated MeetingOutput
instance.

Test: After generating, check that every Decision text and every Task
description can actually be traced back to something said in the
transcript, not a plausible-sounding restatement of what a productive
meeting would probably have covered.
```

Run this against a real transcript, ideally one with at least one idea that got raised and then dropped, and confirm that dropped idea does not show up in Decisions. That's the single most important thing to verify before trusting this tool with anything real.

## Stage 3: the follow-up email, written like a person wrote it

```
Persona: Someone who just ran a meeting and is now writing the
follow-up email themselves, in their own voice, not summarizing a
report back at the recipients who were already in the room.

Context: meetingsum.py now extracts a validated summary, decision
list, and task list. Here is that code: [paste it].

Instruction: Write a format_email function that takes a MeetingOutput and
produces a follow-up email: a brief opening line, the decisions stated
plainly, the tasks listed with owner and due date if one exists, and a
closing line. This should read like prose a person wrote, not four
bulleted sections glued together with no transitions.

Format: Extend meetingsum.py end to end: transcript in, structured
extraction, a printed summary/decisions/tasks breakdown, and the
formatted email as the final output.
```

## What verified actually looks like

Run it against three transcripts: a short, clean one (should produce a tight summary and an accurate task list), a long, meandering one with at least one idea raised and abandoned (should exclude that idea from Decisions, and should still hold the summary under its word cap), and one where a task gets discussed but no owner is ever actually named (should flag the ownership gap rather than guessing). A meeting summarizer that quietly invents an owner for an orphaned task is worse than one that honestly flags "nobody claimed this."
