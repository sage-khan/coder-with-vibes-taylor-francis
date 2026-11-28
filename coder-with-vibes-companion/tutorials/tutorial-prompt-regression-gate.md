# Tutorial: Build a Prompt Regression Gate

Once you've got prompts stored as files instead of buried in application code, an honest question shows up fast: how do you actually stop a "small wording fix" from quietly breaking the one edge case that made the original prompt work in the first place? This is a narrower, sharper version of prompt versioning than storage and rollback: not "can I get back to the old version," which the prompt management platform tutorial in this same directory already covers, but "can I stop the bad version from ever merging." That's a pre-merge CI check, not a runtime service, and it's worth building as its own distinct thing rather than folding it into the platform, the same way a linter is a separate tool from your deploy pipeline even though both touch the same code.

## Requirements

The realistic client already has prompts checked into git as plain text or YAML files, one file per prompt, and wants the same protection a failing unit test gives ordinary code: a pull request that changes a prompt should not be mergeable if it regresses against the examples that prompt is known to need to handle correctly. Concretely:

- Every prompt file has a matching golden test file sitting next to it (reusing this directory's LLM Evaluation Framework tutorial's format, don't reinvent that piece).
- A CI step runs on every pull request that touches a prompt file, evaluates the new version of the prompt against its golden set, and fails the build if any previously-passing case now fails.
- The check compares against the prompt's own history, specifically the version on the target branch, not an arbitrary fixed baseline that goes stale.
- A human reviewer can see the actual diff, old prompt text next to new prompt text next to which golden cases changed status, directly in the PR, not buried in a CI log nobody reads.

## Stack

This deliberately reuses, rather than rebuilds, the evaluation harness from the LLM Evaluation Framework tutorial. The new part here is entirely about *when* the eval runs and *what blocks a merge*, which is a CI/git problem, not an evaluation problem. GitHub Actions for the CI step (matching this book's own CI material in Chapter 24), and a small script that resolves "the prompt file as it exists on the target branch" via `git show origin/main:path/to/prompt.yaml`, so the comparison baseline is always the actual current production version, not a snapshot someone forgot to update.

## Architecture

A GitHub Actions workflow triggers on any pull request touching `prompts/**`. For each changed prompt file, it checks out both the PR branch's version and the target branch's version, runs both through the eval harness against the same golden file, and calls the harness's own `compare_runs` function from the LLM Evaluation Framework tutorial. If `newly_failing` is non-empty for any changed prompt, the workflow fails and posts the specific failing cases as a PR comment.

## The build

```
Persona: You are a DevOps-leaning engineer wiring an existing eval tool
into CI.

Context: eval_harness.py (from the LLM Evaluation Framework tutorial)
already exposes run_eval(golden_path, prompt_fn) and
compare_runs(baseline, candidate). Prompts live in prompts/*.yaml, each
with a matching golden/*.yaml file of the same name.

Instruction: Write a script, check_prompt_regressions.py, that takes a list of
changed prompt file paths, for each one loads both the current-branch
and target-branch version of the file, runs both through run_eval
against the matching golden file, and calls compare_runs.

Format: check_prompt_regressions.py, printing a clear pass/fail summary
per prompt file and exiting 1 if any file has newly_failing cases.
```

```
Persona: You are the same engineer, now writing the GitHub Actions
workflow.

Context: check_prompt_regressions.py exists and takes a list of changed
file paths as arguments.

Instruction: Write a GitHub Actions workflow that triggers on pull_request,
detects which files under prompts/ changed in this PR (using git diff
against the PR's base), and runs check_prompt_regressions.py against
that list. Fail the workflow if the script exits non-zero.

Format: .github/workflows/prompt-regression-gate.yml.
```

```
Persona: You are adding the reviewer-facing part, since a failing CI
check with no context doesn't actually help a reviewer.

Context: The workflow from the previous stage runs and can fail, but
currently only prints to the CI log.

Instruction: Extend check_prompt_regressions.py to write its summary (which
prompt, which cases newly failed, the old and new prompt text) to a
markdown file, and extend the workflow to post that file as a PR
comment using the GitHub CLI or API, updating the same comment on
subsequent pushes rather than adding a new one each time.

Format: Updated check_prompt_regressions.py and workflow file.
```

## What verified actually looks like

Open a real PR that changes a prompt file in a way you know breaks one golden case. Confirm the workflow fails, and confirm the PR comment names the specific case that regressed, not just "eval failed." Then fix the prompt and push again, and confirm the same PR comment updates in place, showing the check now passing, rather than leaving a stale failing comment next to a new passing one. If a reviewer has to go dig through CI logs to find out what actually broke, this hasn't saved anyone the manual review it's supposed to replace.
