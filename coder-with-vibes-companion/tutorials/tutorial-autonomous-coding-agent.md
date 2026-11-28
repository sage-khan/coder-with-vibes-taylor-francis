# Tutorial: Build an Autonomous Coding Agent

This is the tutorial that most directly builds the kind of tool this entire book has been teaching you to use responsibly, so it's worth being honest up front about what you're actually building: a scoped-down, understandable version of the coding agents Chapter 6 and Chapter 17 spend real time on, not a toy. The point of building your own, even a small one, is that you can't actually internalize why permission scoping and human checkpoints matter until you've felt the moment your own agent is one `rm -rf` away from something you'd regret. Build this one carefully, and build it in a sandbox, not against a repository you care about.

## Requirements

The realistic brief: a small dev team wants an agent that can take a well-scoped GitHub issue ("add input validation to the signup endpoint," not "improve the codebase"), work in an isolated environment, and open a pull request with a working, tested fix, with a human reviewing before anything merges. Concretely:

- Given a task description and a target repository, the agent produces a plan before touching any code.
- It edits files, runs the project's actual test suite, and iterates if tests fail, up to a bounded number of attempts.
- It never runs outside an isolated environment; it cannot touch the host machine's filesystem, credentials, or network beyond what the task explicitly needs.
- Every destructive or externally-visible action (a git push, a force operation, installing a new dependency) requires an explicit allow-list check, not the agent's own judgment in the moment.
- It commits its own work with a clear message and opens a PR rather than pushing directly to a protected branch; a human is always the one who merges.

## Stack

Python, an LLM with tool-calling, `git`, and Docker for isolation. The stack decision that actually matters here isn't the LLM, it's where the agent's shell commands run. The easy path is giving the agent direct `subprocess` access on your own machine. Don't. Chapter 17 walks through exactly what goes wrong when an agent has standing access wider than the current task needs, and an agent with real shell access on your host machine has exactly that problem by construction: one confidently-wrong `rm` or a dependency install that pulls something malicious has nothing between it and your actual files. A Docker container built specifically for this agent, with the target repository mounted as the only writable path, gives you a real, enforced boundary instead of a policy you're hoping the agent respects. It costs you one extra layer of setup. It's worth it, and it's the same containers-for-isolation argument Chapter 6 already made, just with the stakes now genuinely real instead of hypothetical.

## Architecture

```
task description --> [Planner] --> ordered plan (files to touch, approach)
plan --> [Editor] --(inside Docker sandbox, repo mounted)--> file edits
file edits --> [Test runner] --(inside same sandbox)--> pass/fail
   fail --> [Editor] again, with the failure output as new context, capped at N attempts
   pass --> [Committer] --> commit + push to a feature branch --> PR opened
```

Every step after the plan runs inside the same sandboxed container; nothing here ever executes on your host directly.

## Stage 1: the sandbox

```
Persona: You are a DevOps-minded Python developer setting up an
isolated execution environment before any agent logic exists.

Context: I'm building an autonomous coding agent that must never
execute commands directly on the host machine. I want a Docker-based
sandbox: a container with the target repository mounted read-write at
a fixed path, network access limited to what's needed to run the
project's own test suite (or fully disabled if the project's tests
don't need network), and no credentials baked into the image.

Instruction: Write a Dockerfile for the sandbox (base it on the target
project's actual language/runtime, e.g. python:3.12-slim for a Python
project) and a run_in_sandbox(command: str) Python function that
executes a shell command inside a running container via the Docker SDK
(pip install docker) and returns stdout, stderr, and exit code.

Format: Two files, Dockerfile and coding_agent.py, plus
requirements.txt.
```

Test this stage alone before any agent logic touches it: run a harmless command like `ls` through `run_in_sandbox` and confirm it's actually operating inside the container, not your host shell.

## Stage 2: the planner

```
Persona: You are a senior engineer scoping a task before writing any
code, the same discipline Chapter 20's Build Order asks a human to
apply.

Context: coding_agent.py can run commands inside a sandbox. Here is
that code: [paste it]. I need a planning step that takes a task
description and produces a concrete plan before any file gets touched.

Instruction: Write a plan_task(task_description: str, repo_structure: str)
function. Have it first run `find . -type f -name "*.py"` (or the
relevant extension) inside the sandbox to get repo_structure, then
prompt the LLM to produce a plan: which specific files need changes,
what the change in each one actually is, and which existing tests (if
any) should already cover the change.

Format: Extend coding_agent.py. Return the plan as structured JSON:
a list of {file, change_description}.
```

## Stage 3: the editor and the test loop

```
Persona: You are building the part of the agent that actually writes
code, inside the sandbox only, with a hard limit on how many times it
gets to retry.

Context: plan_task() produces a list of {file, change_description}.
Here is coding_agent.py so far: [paste it]. The project's test command
is [e.g. "pytest"], run inside the sandbox.

Instruction: Write apply_plan(plan: list) that, for each item, reads the
current file content from the sandbox, prompts the LLM to produce the
full updated file content given the change description, and writes it
back inside the sandbox. Then write a run_and_fix(plan, max_attempts=3)
loop: apply the plan, run the test command via run_in_sandbox, and if
tests fail, feed the failure output back to the LLM as new context and
retry, stopping after max_attempts with a clear "could not converge"
result rather than looping silently forever.

Format: Extend coding_agent.py. Log every attempt's test output to a
local file so a failed run is diagnosable after the fact, not just a
final pass/fail.
```

## Stage 4: the destructive-action allow-list and the human checkpoint

```
Persona: You are adding the safety layer Chapter 17 argues is
non-negotiable, not an optional nicety.

Context: run_and_fix() can edit files and run tests inside the
sandbox. Here is coding_agent.py: [paste it]. I need an explicit gate
before anything leaves the sandbox: committing, pushing, or opening a
PR must each be checked against an allow-list, and none of them should
happen automatically just because tests passed.

Instruction: Write a request_checkpoint(action: str, details: str) function
that prints the proposed action and details, and requires an explicit
"yes" typed by a human before proceeding, for exactly three actions:
git commit, git push, and PR creation. Then write finalize(plan,
task_description) that, only after tests pass, calls
request_checkpoint for each of these in order, using the GitHub CLI
(gh pr create) for the PR step, and aborts cleanly if the human says no
at any point.

Format: Extend coding_agent.py with the full pipeline:
python coding_agent.py "task description here" --repo /path/to/repo.
```

## What verified actually looks like

Give it a real, small, well-scoped issue on a throwaway repository, something like "add a docstring to this function" first, to confirm the whole loop works end to end without touching anything you care about. Then try a task you expect it to fail at cleanly, an ambiguous or contradictory instruction, and confirm it hits the max-attempts limit and reports failure honestly rather than committing something broken to make the loop stop. Finally, confirm the checkpoint actually blocks: say no at the push step and verify nothing left the sandbox. An autonomous coding agent that can't be stopped mid-action isn't autonomous, it's unsupervised, and those are not the same thing.
