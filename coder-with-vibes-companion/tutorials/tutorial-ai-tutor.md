# Tutorial: Build an AI Tutor

The best tutor I ever had in college never just gave me the answer. He'd ask what I'd already tried, point at the specific line where my reasoning went sideways, and make me fix it myself. The worst tutoring experience is the opposite: a wall of text that solves the problem for you, which feels helpful in the moment and teaches you nothing you can reproduce on the exam. That distinction, help that builds a skill versus help that just produces a finished answer, is the entire design problem this tutorial is actually about.

## Requirements

The realistic client is an independent tutor, a small tutoring business, or an educator who wants a between-sessions practice tool for students, not a homework-answering machine. The tool needs to:

- Take a subject and a topic, and generate a practice problem at a stated difficulty level, not pulled from a fixed question bank but generated fresh so it can't just be memorized.
- When a student answers, never simply say right or wrong. It walks through the student's actual reasoning, identifies specifically where it diverges from a correct approach, and asks a guiding question rather than stating the fix outright, at least on the first attempt.
- Track a student's performance over time by topic, so weak areas are visible instead of anecdotal.
- Escalate to "just show me the answer" only after a student has genuinely attempted a guided approach at least twice, and even then, show the worked solution with the reasoning explicit, not just the final number.
- Never grade a real, graded assignment. This is a practice tool, explicitly separated from anything that counts toward a real score.

## Stack

Python, an LLM for problem generation and Socratic-style guided feedback, and SQLite for tracking per-student, per-topic performance over time, no need for anything heavier at this scale. The one genuinely important design decision here isn't a library choice, it's a prompting decision: the feedback function is explicitly instructed to withhold the direct answer on a first wrong attempt and ask a guiding question instead, which only works because it's enforced as an actual rule in the prompt's constraints, not left to the model's own judgment about how helpful to be. Left unconstrained, a capable model tends toward being maximally helpful in the moment, which for a tutor means just solving it, exactly the failure mode this tool exists to avoid.

## Architecture

`generate_problem(subject, topic, difficulty)` produces a fresh practice problem with an internally tracked correct-reasoning path (not shown to the student). `evaluate_attempt(problem, student_answer, attempt_number)` compares the student's reasoning against that path and returns either a guiding question (attempts 1 and 2) or the full worked solution (attempt 3 or a student's explicit request). `record_performance` logs every attempt, correct or not, by topic, to SQLite, feeding a `weak_areas` query the tutor or student can pull up later.

## Stage 1: generate a fresh practice problem with a hidden reasoning path

```
Persona: You are a Python developer building an AI tutoring tool.

Context: I'm building tutor.py. The first piece is problem generation:
given a subject, topic, and difficulty (easy, medium, hard), generate
a fresh practice problem, plus an internal, structured correct-
reasoning path (the steps a correct solution actually takes), not
shown to the student, used later to evaluate their attempt.

Instruction: Write a pydantic schema for a Problem (question_text, subject,
topic, difficulty, correct_reasoning_steps as a list, final_answer),
and a generate_problem(subject, topic, difficulty) function.

Format: One file, tutor.py, plus requirements.txt.
```

## Stage 2: evaluate a student's attempt without just handing over the answer

```
Persona: You are a Python developer building the core teaching logic
of a tutoring tool, deliberately constrained to not just solve
problems for students.

Context: tutor.py can generate a Problem with hidden correct_reasoning_
steps. When a student submits an answer, I need to compare their
stated reasoning (not just their final number) against the correct
steps, identify the first point of divergence, and respond with a
guiding question pointing at that specific step, not the fix itself,
on attempt_number 1 or 2.

Instruction: Write an evaluate_attempt(problem, student_reasoning,
attempt_number) function. On attempts 1-2, the response must be a
question, never a statement of the correct step. Only on attempt_number
3 or higher should it return the full worked solution with reasoning
shown explicitly.

Format: Extend tutor.py. Enforce the "no direct answer before attempt
3" rule as an explicit constraint in the prompt, not left to the
model's discretion.
```

## Stage 3: track performance by topic over time

```
Persona: You are a Python developer adding performance tracking to a
tutoring tool.

Context: tutor.py can generate problems and evaluate attempts. I need
every attempt (correct or not, topic, difficulty, attempt_number
before getting it right) logged to SQLite per student, and a
weak_areas(student_id) query that surfaces topics with a low
first-attempt success rate.

Instruction: Write record_performance and weak_areas(student_id, min_attempts)
functions, the latter only surfacing a topic once there's enough data
(a minimum attempt count) to say something meaningful, rather than
flagging a topic off one unlucky question.

Format: Extend tutor.py with a --report <student_id> flag.
```

## Stage 4: the explicit "just show me" escape hatch

```
Persona: You are a Python developer adding an explicit
give-up-and-show-the-answer path, used deliberately rather than by
accident.

Context: tutor.py withholds direct answers for the first two attempts.
Students should be able to explicitly ask to see the full solution at
any point, but it should be a deliberate request, not the tool's
default behavior the moment a student seems frustrated.

Instruction: Write a request_solution(problem) function callable at any time,
returning the full worked solution with every reasoning step shown
explicitly, and log that this problem was resolved via direct request
rather than the guided path, so weak_areas can distinguish topics a
student actually worked through from ones they skipped.

Format: Extend tutor.py.
```

## What verified actually looks like

Run it against three things: a student attempt with a clear reasoning error (confirm the first response is a guiding question pointing at the actual divergence point, not the answer), the same problem attempted a third time still wrong (confirm the full worked solution appears now, with reasoning shown), and ten problems across two topics with a deliberately weak performance in one (confirm weak_areas actually surfaces the weak topic, not both evenly). A tutor that hands over the answer on attempt one isn't tutoring, it's a slower homework-answering service.
