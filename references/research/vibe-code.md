Several folks reached out to me with questions about how I built ChapterPal without writing a single line of code. To avoid answering everyone separately, here's my work routine. I hope you find it helpful.

First of all, why no coding at all? My project's tech stack is Supabase/Postgres/TypeScript for the backend and React/TypeScript/Cloudflare for the frontend.

I'm good with Python and MySQL, so I have zero knowledge of my tech stack. Learning the entire stack to then be able to code/debug something by hand would take too much time. And honestly, I'm too old to be excited about learning React/TypeScript. Especially React.

Now my routine is as follows.

My first choice of model is always Gemini. It used to be 2.5 Pro, now it's 3 Pro.

I have a script that I run to compile all code and SQL files into one flat text file, where each file is separated from others with its path.

When I have a bug or a feature request, I run this script, get the full codebase as one text file, and paste it into Gemini in the AI Studio (free to use and limitless). I ask Gemini to look at the code and provide a fix/solution/feature.

Then I test it, and if it works as expected and I don't see any weird code changes (like it removed/rewritten some code without a clear purpose), I integrate the code and move on.

If it doesn't work, I don't torture Gemini. It's pointless and a waste of time to try to reason with it. I tell it that the fix didn't work, call it "clueless" (so that it starts doubting its "analysis") and then I ask it to print the paths to all code/SQL files that might be relevant to the issue. I also ask it to print all paths that depend on those paths.

Then I run the script that only takes the content of these paths, concatenates them into one flat text file, and I send this file to Claude. I tell Claude that it's not the entire codebase and that if, to be sure what the issue is, it needs to see more files, it must print the name(s) of the code file(s) it needs to see.

I don't print anything by hand, except when I give input-current_output-expected_output examples. I have shortcuts for all kinds of prompts.

In the (very!) rare situations where Claude cannot solve the issue, I ask Gemini to fully remove the buggy feature. In a new session, I ask Gemini to produce this feature from scratch. Gemini is very good for getting new features and poor for debugging.

That's it.

https://www.linkedin.com/posts/andriyburkov_several-folks-reached-out-to-me-with-questions-activity-7397295161673773056-f8Go?utm_source=share&utm_medium=member_desktop&rcm=ACoAABk-z-YBODc7jBOhv67jVZ-xfOHad47eEj4

---

I understand why wouldn't you use something like Claude Code, Gemini CLI or Cursor, because I too do not. But listing down the entire codebase in large codebase causes context rotting. Surely Gemini has 1 million context window, but you have to consider the attention budget. The more tokens you consume, lesser the efficiency of the Gemini's output.

I would suggest few changes to the process. 

Maintain three files:
(1) CONTEXT.md:  List Ultimate Goal, Current Focus, and To-Do List.
(2) INDEX.md: List File Paths + 1-line description of what each file does.
(3) vibe.sh: Create the script with two modes: (a) init - prints context + index (b) read <files>: Prints context + content of the specific files

Steps:
(1) Run ./vibe.sh init. Copy output to LLM.
(2) LLM reads the Map and tells you which files it needs (e.g., "Run ./vibe.sh read main.go").
(3) Run the command the LLM gave you. Copy output to LLM.
(4) LLM generates code AND updated text for CONTEXT.md (progress) or INDEX.md (new files).
(5) You paste the code into files and update your markdown notes.


---

There isn't a single industry standard like PEP 8 for Python. However, over the past two years, a de facto standard has emerged among companies building production AI systems (OpenAI, Anthropic, Microsoft, GitHub, Cursor, Windsurf, etc.). The common themes are: structured prompts, XML/Markdown delimiters, explicit instructions, examples, and reusable templates.

Here's what you'll typically find in production.

---

# 1. Role

Tell the model what it is.

```text
You are a senior Python engineer.

You write production-ready code.

You always explain tradeoffs.
```

Avoid vague roles like:

> You are an expert.

Specific is better.

---

# 2. Objective

State the task clearly.

```text
Your task is to refactor the supplied code into
clean, testable Python.
```

---

# 3. Context

Provide everything needed.

```text
Project:

FastAPI backend

Python 3.13

SQLAlchemy

Pydantic v2

pytest

The project follows Clean Architecture.
```

Without context, the model guesses.

---

# 4. Rules / Constraints

This is probably the most important section.

Example:

```text
Rules

• Do not rename public methods.

• Do not add dependencies.

• Preserve API compatibility.

• Return only Python code.

• Do not explain your reasoning.

• Use type hints.

• Follow PEP8.
```

Large prompts often contain dozens of rules.

---

# 5. Input

Separate input from instructions.

Example

```text
## Input

<code>

...

</code>
```

or

````markdown
```python
...
```
````

---

# 6. Output Format

Never assume.

Specify exactly.

Example

```text
Return JSON

{
  "summary":"",
  "changes":[],
  "warnings":[]
}
```

or

```text
Return

1. Explanation

2. Code

3. Tests
```

---

# 7. Examples (Few-shot)

Production systems frequently include examples.

Example

```
Input

calculate tax

Output

def calculate_tax():
```

Few-shot prompting remains one of the most reliable ways to improve consistency.

---

# 8. Delimiters

Separate sections clearly.

Common choices:

```
###
```

```
---
```

```
<document>

</document>
```

````
```python
````

XML has become especially popular because it is easy for models to parse.

Example

```xml
<system>

Rules...

</system>

<user>

Question...

</user>
```

Anthropic in particular encourages XML-style structure in its prompt engineering guidance.

---

# 9. Step-by-Step Instructions

Rather than:

```
Review this code.
```

Use:

```
1. Find bugs.

2. Identify security issues.

3. Improve readability.

4. Optimize performance.

5. Produce corrected code.
```

Sequential instructions generally produce more consistent results.

---

# 10. Evaluation Criteria

Tell the model how success will be judged.

```
The solution should

- compile

- pass tests

- minimize complexity

- remain backwards compatible
```

---

# Production Prompt Template

```text
# Role

You are a senior backend engineer.

# Objective

Review the supplied code.

# Context

Python 3.13
FastAPI
SQLAlchemy

# Constraints

- Preserve public API
- No new dependencies
- Keep comments
- Follow PEP8

# Input

<code>

...

</code>

# Output

1. Summary

2. Problems

3. Improved code
```

---

# For Coding Agents (Cursor, Claude Code, Codex)

Modern coding agents often use a richer structure.

```text
Role

Goal

Repository context

Architecture

Coding standards

Constraints

Available tools

Success criteria

Task

Expected output
```

This helps the model work within an existing codebase and avoid breaking conventions.

---

# Advanced Patterns

## Decision Tree

```
If tests fail:

repair them

Otherwise:

optimize performance

Otherwise:

stop
```

---

## Self-Verification

```
After generating the solution,
verify that it compiles.

If not,
fix the errors.
```

---

## Structured Thinking

```
First analyze.

Then plan.

Then implement.

Finally verify.
```

Many teams now omit explicit "think step by step" instructions because newer reasoning models perform internal reasoning automatically. They instead ask for intermediate artifacts like a plan or checklist when those are useful.

---

## Retrieval Placeholder

```
<context>

Retrieved documents

</context>

Question:

...
```

The model can distinguish retrieved knowledge from user instructions.

---

# Common Sections in Enterprise Prompts

| Section             | Typical? |
| ------------------- | -------- |
| Role                | ✓        |
| Goal                | ✓        |
| Context             | ✓        |
| Constraints         | ✓        |
| Examples            | ✓        |
| Output format       | ✓        |
| Delimiters          | ✓        |
| Evaluation criteria | ✓        |
| Tool descriptions   | ✓        |
| Memory/context      | ✓        |
| Retrieved documents | ✓        |
| Function schemas    | ✓        |

## Recommendation for your book

For developers learning AI for coding, teach a **Prompt Specification** pattern rather than a collection of ad hoc tips. A simple, reusable template is:

1. **Role**. Who the AI should act as.
2. **Goal**. What needs to be accomplished.
3. **Context**. Project, language, framework, architecture, and relevant background.
4. **Constraints**. Rules the AI must follow.
5. **Inputs**. The code, files, or documents to work on.
6. **Expected Output**. The exact format and level of detail required.
7. **Quality Checks**. How the AI should validate its own work before responding.

This structure maps well to how production systems and AI coding assistants are designed, and readers can reuse it across chatbots, RAG systems, coding agents, and workflow automation.
