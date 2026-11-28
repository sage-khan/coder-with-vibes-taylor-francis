# Tutorial: Build an LLM Evaluation Framework

I've watched a team ship a prompt change that felt like an obvious improvement in the three examples someone tried by hand, then quietly regress on a case nobody thought to check. That's the actual failure this tutorial fixes: without a real evaluation harness, "does this prompt change make things better" is a question answered by vibes, and vibes don't scale past the handful of examples one person remembers to try. An evaluation framework turns that question into something you can actually run, the same discipline Chapter 18 already taught you for testing ordinary code, aimed at the part of your system that doesn't have a compiler to catch it when it's wrong.

## Requirements

The realistic client is a team running two or three LLM-backed features in production (a classifier, a summarizer, an extraction pipeline) who currently "test" prompt changes by eyeballing a few outputs before shipping. They need:

- A golden dataset per feature: real or realistic input examples, each with an expected output or a rubric describing what a correct answer looks like, checked into version control.
- A runner that executes the current prompt (or a candidate replacement) against every example in the golden set and scores each result.
- Two scoring modes, because they cover different failure classes: exact or structural match for anything with a genuinely correct answer (does the extracted JSON have the right fields, does the classifier pick the right label), and LLM-as-judge scoring for anything that's inherently a matter of quality (is this summary actually faithful to the source, not just superficially plausible).
- A pass/fail regression gate: running the eval against a candidate prompt reports exactly which previously-passing examples now fail, not just an aggregate score that could hide a real regression inside a rounding error.
- Results that are diffable and reviewable, so a prompt change's eval results become part of the same pull request review process as a code change.

## Stack

Two honest options exist here, and which one you pick depends on how domain-specific your scoring needs actually are. Promptfoo and DeepEval are both real, actively maintained open-source evaluation frameworks that already implement the runner, the scoring modes, and CI integration; for a team whose evaluation needs are fairly standard (semantic similarity, exact match, a handful of built-in LLM-judge metrics), adopting one of these outright is the right call, the same "don't build what you can adopt" judgment Appendix E argues for elsewhere in this book.

Build your own thin harness instead when the actual scoring logic is domain-specific enough that a generic framework's built-in metrics don't capture it, a legal-document extractor where "correct" depends on clause-level nuance a generic judge prompt won't know to check, for instance. This tutorial builds the custom version, specifically so you understand what a framework like Promptfoo or DeepEval is actually doing underneath, and can tell, honestly, whether adopting one instead would genuinely fit your case. Python, a `golden/` directory of YAML test cases, and whichever LLM API you're already using for the judge calls, nothing exotic.

## Architecture

Three pieces: a `golden/<feature>.yaml` file per feature, each entry an `input`, an `expected` (exact value or a rubric string), and a `mode` (`exact`, `structural`, or `judge`); a runner script that loads a golden file, executes the target prompt against every `input`, and scores each result according to its `mode`; and a results reporter that prints a pass/fail table and, critically, a diff against the last recorded run so a new failure is visible as a new failure, not buried in an aggregate percentage.

## The build

```
Persona: You are a Python engineer building an internal eval tool, not a
general-purpose framework.

Context: I'm building an LLM evaluation harness. Golden test cases live
in golden/<feature>.yaml, each entry shaped like: {input: str,
expected: str, mode: "exact" | "structural" | "judge"}.

Instruction: Write a loader that reads a golden YAML file into a list of
typed test-case objects, and a scorer function per mode: exact does a
normalized string comparison, structural parses both expected and
actual as JSON and diffs keys/values, judge sends a rubric prompt to
an LLM asking it to score 1-5 with a one-sentence justification.

Format: eval_harness.py with the three scorer functions and the
loader, plus a requirements.txt.
```

```
Persona: You are the same engineer, now building the runner.

Context: Here is eval_harness.py from the previous stage: [paste it].
I need to run a given prompt template against every test case in a
golden file.

Instruction: Write a run_eval(golden_path, prompt_fn) function that loads the
golden file, calls prompt_fn(test_case.input) for every case, scores
each result with the matching scorer, and returns a list of
per-case results (input, expected, actual, passed, score).

Format: Extend eval_harness.py with this function and a CLI entry
point: python eval_harness.py golden/classifier.yaml --prompt-version
current.
```

```
Persona: You are adding the regression-detection piece, the actual
point of this tool.

Context: run_eval already produces a list of per-case results. I need
to compare two runs, a baseline and a candidate, and surface exactly
what changed.

Instruction: Write a compare_runs(baseline_results, candidate_results)
function that returns three lists: newly_failing (passed in baseline,
failed in candidate), newly_passing, and unchanged_failures. Print
newly_failing prominently, since that's the case that should block a
merge.

Format: Extend eval_harness.py. Exit code 1 if newly_failing is
non-empty, so this can gate a CI pipeline the same way a failing unit
test does.
```

## What verified actually looks like

Run the harness once against your current production prompt and save the results as your baseline. Deliberately introduce a regression, reword the prompt in a way you know breaks one specific golden case, and confirm the harness's `newly_failing` list names that exact case, not just a lower aggregate score. Then fix the regression and confirm the case moves back to `unchanged` (passing in both runs). If a real regression can slip through without showing up in `newly_failing`, the harness isn't actually gating anything, it's decoration.
