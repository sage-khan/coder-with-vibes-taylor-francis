# Tutorial: Build an AI Code Reviewer

**Goal:** a script that takes a git diff and reviews it the way a careful senior engineer would, not a linter confirming the syntax is valid, using the exact code review prompt from Appendix A as its core.

**Definition of done:** you can run `python reviewer.py --diff HEAD~1` against a real commit in a real repository and get back a numbered list of findings, each one naming the issue, why it matters, and a concrete fix. You've also fed it a deliberately broken diff, one with an obvious SQL injection or a swallowed exception, and confirmed it actually catches it instead of rubber-stamping the change.

This is the most production-shaped of the tutorials in this directory, and it has a real failure mode worth testing for on purpose: an AI reviewer that quietly approves something it shouldn't is worse than no reviewer at all, because it creates false confidence. It maps onto the code-review discipline from Chapter 9 and Chapter 11, and the OWASP-grounded security audit prompt from Chapter 10.

## Requirements

The realistic client is a small team, or a solo freelancer working alone, without the budget for a dedicated code-review SaaS product, who still wants a pre-merge sanity pass on every pull request before a human's limited review time gets spent on it. The tool needs to catch two genuinely different categories of problem, ordinary code-quality issues (SOLID violations, missing error handling, unnecessary complexity) and security-specific ones (injection points, credential exposure, excessive permissions), and it needs to say so specifically enough that a developer can act on the finding without having to go dig for the actual line themselves.

## Stack

Python, the Anthropic API, and the `git` CLI invoked through `subprocess`, nothing more. No `GitPython` wrapper library, deliberately: this tool only ever needs `git diff` output as text, and reaching for a full Git-object-model library to get a string most developers can produce themselves with one command line is exactly the kind of unnecessary dependency Chapter 2's YAGNI discussion warns against. No web framework either, since this runs as a local CLI step, most naturally wired into a pre-push hook or a CI job rather than served over HTTP.

## Architecture

A single script with two independent review passes sharing one diff. `get_diff` produces the raw text once; `code_review` and `security_review` each build their own fixed prompt around that same text and call the API separately, printed under their own headings, so a change with no security surface at all doesn't get noise from a security prompt straining to find something to say. Nothing here holds state between runs. Every invocation is a fresh read of the current diff, which is exactly what makes it safe to wire into CI without worrying about stale results.

## Stage 1: get a diff into the script

Before any review logic exists, the script needs to reliably pull a diff, either from a local git repository or a plain text file, and hand it to the model as a single clean block of text.

```
Persona: You are a Python developer building a command-line tool that
wraps git operations.

Context: I'm building reviewer.py, a CLI tool that reviews a git diff
using an LLM. The first piece is just getting the diff text: given a
git ref (like HEAD~1) or a path to a .diff file, produce the raw diff
as a string.

Instruction: Write a get_diff function that accepts either a git ref (run git
diff against it in the current repository) or a file path (read the
file directly), and returns the diff as plain text. Wire it to a CLI
flag, --diff, that accepts either form.

Format: One file, reviewer.py, plus a requirements.txt.
```

Run it against a real commit in a real repository first. Confirm you're looking at an actual, correctly-formatted diff before a single token of it goes near a model.

## Stage 2: wire in the actual review prompt

This is the one stage in these three tutorials that isn't a stage you design from scratch. Appendix A already has the code review prompt, Persona, Context, Task, and Format, built and tested across Chapter 9 and Chapter 11's own worked examples. Use it verbatim rather than reinventing it.

```
Persona: You are a Python developer wiring a pre-written prompt
template into a CLI tool, not designing a new prompt.

Context: reviewer.py can already pull a diff as plain text. Here is
that code: [paste it]. I have a fixed prompt template to use for the
actual review, reproduced below exactly as written. Do not modify its
wording.

Persona (to embed in the template): "A careful senior engineer
reviewing a colleague's pull request, not a tool confirming it
compiles."
Context (to embed, with a blank for the diff): "[describe the project
and what this change is supposed to do]"
Task (to embed): "Review the following diff. Check specifically for:
SOLID violations, unnecessary complexity relative to the actual
requirement (flag anything that looks like a YAGNI violation), missing
error handling on inputs that could realistically be malformed, and
any credential, permission, or destructive action that exceeds what
this specific change needs."
Format (to embed): "A numbered list, each item stating the issue, why
it matters, and a specific suggested fix."

Instruction: Build a review function that assembles this exact template with
the actual diff text substituted in, sends it to the API, and prints
the response.

Format: Extend reviewer.py. Accept an optional --context flag so the
user can supply the "what this change is supposed to do" line instead
of leaving it blank.
```

Run a real review. Read the output like you'd read a colleague's comments, not like you're checking a box. If it's vague ("consider improving error handling") instead of specific ("line 42, the file read has no try/except and will crash on a missing file"), that's a sign the diff or the context wasn't specific enough going in, the same garbage-in problem Chapter 15 covers for prompting generally.

## Stage 3: add the security pass

A SOLID-and-error-handling review is not a security review. Appendix A's security-hardening audit prompt from Chapter 10 covers different ground, OWASP Top 10 web vulnerabilities specifically, and it's worth running as a distinct pass rather than folding it into the same prompt and hoping the model covers both equally well.

```
Persona: You are a Python developer adding a second, distinct review
pass to an existing tool.

Context: reviewer.py runs one review pass using the Ch.9/Ch.11 code
review template. Here is that code: [paste it]. I want to add a
second, separate pass specifically for security, using a different
prompt: "Audit the following code for OWASP Top 10 web vulnerabilities
and OWASP Top 10 for LLM Applications risks." For each finding it
should state the specific vulnerability class, the exact line or
pattern responsible, a concrete exploit scenario, and the minimal
patch that closes it, and it should not report anything it can't point
to a specific line for.

Instruction: Add a second function, security_review, using this second
prompt, and run both passes by default when reviewer.py is invoked,
printed under two clearly separate headings.

Format: Extend reviewer.py with the new function and a --security-only
or --no-security flag for running just one pass when that's all you
need.
```

## Stage 4: test the failure mode on purpose

Write a small, deliberately broken diff yourself, something with an obvious problem: string-concatenated SQL, a bare `except: pass` swallowing every error, an API key hardcoded into the change. Run it through both passes.

If the tool misses it, that's not a minor gap, that's the specific failure this whole tool exists to prevent, and it's worth diagnosing before you trust this against a real pull request. Check first whether the diff itself is too small or too context-free for the model to recognize the pattern (the instruction to not report a finding it can't point to a specific line for can make it conservative on thin diffs), and adjust the `--context` line before assuming the prompt itself needs rewriting.

## What verified actually looks like

Run it against three things: a real, clean commit from an existing project (should come back with genuine but not manufactured findings), your own deliberately broken diff from Stage 4 (should catch the planted issue by name), and one large diff with several unrelated changes bundled together (should still produce specific, line-referenced findings rather than vague generalities once the diff gets bigger). A reviewer that only works on small, clean input isn't a reviewer, it's a demo.
