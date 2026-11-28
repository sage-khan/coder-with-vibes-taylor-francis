# Tutorial: Build a Language Learning Coach

Every language app I've actually stuck with long enough to notice a pattern shares one trait: it corrects you without making you feel stupid for the mistake, and it remembers what you got wrong last week instead of drilling you on things you've already mastered. Every one I abandoned did the opposite, either so gentle it never actually told me what was wrong, or so repetitive it drilled vocabulary I'd known for a month. That's a spaced-repetition and feedback-calibration problem before it's anything else, and it's worth building precisely because getting the calibration wrong is why most people quit.

## Requirements

The realistic client is an independent language tutor supplementing real conversation practice with structured between-session drilling, or a small language school wanting a practice companion for students. The tool needs to:

- Generate a short conversational exercise in the target language at a student's current level, not a fixed level for everyone.
- Evaluate a student's written or transcribed response, correcting genuine errors (grammar, word choice) while explicitly leaving alone anything that's merely a stylistic variation, not an error.
- Track which specific vocabulary and grammar points a student has struggled with, and weight future exercises toward those, using real spaced-repetition scheduling, not just "ask about it again randomly."
- Never claim fluency-level certification. This is a practice tool; it reports progress, it doesn't issue a credential.
- Adapt exercise difficulty based on a rolling accuracy rate, not a fixed curriculum pace.

## Stack

Python, an LLM for generating exercises and evaluating open-ended responses (a genuinely hard task for a rules-based grammar checker to do well across arbitrary sentences, which is exactly where an LLM earns its place over a simpler tool), and a real spaced-repetition algorithm, specifically SM-2 (the algorithm behind Anki and SuperMemo), implemented directly in plain Python, not simulated by asking the model to "remember to ask about this again later." Spaced repetition is a solved, well-studied scheduling problem with a known correct algorithm; reimplementing that logic as an LLM instruction instead of deterministic code is exactly the kind of unnecessary AI-for-everything choice this book argues against elsewhere. Use the model for language understanding and generation, use real code for scheduling.

## Architecture

A student's vocabulary and grammar points live in a spaced-repetition table (`item`, `ease_factor`, `interval`, `next_review_date`), scored via SM-2 after every evaluated response. `generate_exercise(student_level, due_items)` pulls items actually due for review from that table and builds an exercise around them, not a random topic. `evaluate_response(exercise, student_response)` runs the LLM correction pass, distinguishing real errors from acceptable stylistic variation, and its output feeds directly back into the SM-2 update for whichever items were tested.

## Stage 1: implement SM-2 spaced repetition as plain, deterministic code

```
Persona: You are a Python developer building a language-learning
coach, starting with the scheduling algorithm, not the AI parts.

Context: I'm building coach.py. I need a correct implementation of the
SM-2 spaced-repetition algorithm: given an item's current ease_factor,
interval, and a quality score (0-5) from the latest review, compute
the next interval and next_review_date.

Instruction: Write an sm2_update(ease_factor, interval, repetitions, quality)
function implementing the standard SM-2 formula exactly, with no LLM
call in it at all, this is deterministic scheduling math.

Format: One file, coach.py, plus requirements.txt. Include a short
inline test showing the interval growing correctly across several
consecutive good-quality reviews.
```

## Stage 2: generate a level-appropriate exercise from due items

```
Persona: You are a Python developer adding exercise generation to a
language-learning tool.

Context: coach.py has SM-2 scheduling. I need a get_due_items(student_
id) function pulling vocabulary/grammar items whose next_review_date
has passed, and a generate_exercise(student_level, due_items) function
building a short conversational exercise in the target language that
naturally incorporates those specific due items.

Instruction: Write both functions using structured-output LLM generation, with
the exercise text plus an explicit list of which due items it's
actually testing (so the later scoring step knows what to update).

Format: Extend coach.py.
```

## Stage 3: evaluate a response, separating real errors from style

```
Persona: You are a Python developer building the evaluation core, the
part that decides what actually counts as a mistake.

Context: coach.py can generate exercises. I need an evaluate_response
(exercise, student_response) function that identifies genuine errors
(grammar, incorrect word choice, wrong verb conjugation) separately
from acceptable stylistic variation (a valid alternate phrasing that
isn't what a textbook would print but isn't wrong), and produces a
per-tested-item quality score (0-5, the SM-2 input) based on how well
the student handled each specific due item in their response.

Instruction: Write evaluate_response. It must explicitly justify each flagged
error with the specific rule violated, and must not flag a stylistic
variation as an error just because it differs from one canonical
phrasing.

Format: Extend coach.py. Output: corrected text, list of genuine errors
with explanations, and per-item quality scores.
```

## Stage 4: wire scoring back into the schedule and track progress

```
Persona: You are a Python developer closing the loop between
evaluation and spaced-repetition scheduling.

Context: coach.py can generate exercises and evaluate responses with
per-item quality scores. I need those scores to actually update each
item's SM-2 schedule, and a progress_report(student_id) function
showing accuracy trends by topic over time.

Instruction: Write update_schedule(student_id, item_scores) calling sm2_update
for each tested item, and progress_report generating a simple accuracy-
over-time summary per topic.

Format: Extend coach.py with a --progress <student_id> flag.
```

## What verified actually looks like

Run it against three things: a response with a genuine grammar error (confirm it's flagged with the specific rule, and the item's SM-2 interval shrinks rather than grows), a response that's grammatically correct but phrased unusually (confirm it's not flagged as an error), and the same item reviewed correctly five times in a row (confirm the interval actually grows according to SM-2's formula, not just "sometime later"). A coach that flags valid alternate phrasing as wrong will teach a student to distrust its corrections within a week.
