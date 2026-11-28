# Tutorial: Build an AI Documentation Generator

**Goal:** a tool that reads a real codebase and produces a README, per-function docstrings, and a short architecture document that actually describes what the code does, not a generic template with the project name swapped in.

**Definition of done:** you can run it against a real, undocumented (or badly documented) project of your own, get back a README a stranger could actually use to run the project, docstrings that describe what each function does and why rather than restating its name, and an architecture document that's still accurate a week later because you re-ran the tool instead of hand-editing it into staleness.

## Requirements

The realistic client is a freelancer inheriting someone else's undocumented codebase, or a small team whose own documentation quietly stopped getting updated months ago, per this book's own running argument that untouched documentation is worse than none because it's confidently wrong. The tool needs three distinct outputs, not one blob of text: a README (what this is, how to run it), inline docstrings (what each function does, its parameters, what it returns), and a short architecture note (how the pieces actually connect). And it needs to be re-runnable, cheaply, so documentation can actually track a changing codebase instead of being a one-time artifact that starts drifting the day after it's generated.

## Stack

Python, the Anthropic API, and Python's own `ast` module for the docstring pass specifically, walking the actual syntax tree to find functions and classes rather than regex-matching `def` lines, which breaks the moment someone writes a one-liner lambda or a decorated function in an unusual way. I considered Sphinx with `autodoc` for the docstring layer, and the honest distinction is that Sphinx renders documentation that already exists, it doesn't write it; this tool's job is upstream of that, generating the docstrings and README content Sphinx (or any other renderer) would then format. If your project already has good docstrings and just needs them rendered into a browsable site, you want Sphinx, not this. If your project has thin or missing docstrings, you want this first.

## Architecture

Three independent passes over the same codebase, each producing a different artifact, deliberately not one giant prompt trying to do all three at once. `scan_codebase` walks the project directory and, using `ast`, extracts every function and class signature along with its existing docstring (if any) and the actual code body. `generate_docstrings` sends each undocumented or thinly-documented function to the model individually, with enough surrounding context to describe it accurately, and returns the same file with real docstrings inserted. `generate_readme` and `generate_architecture_doc` each take a higher-level summary of the whole project, not every line of every file, and produce their respective documents. Keeping these three passes separate means you can re-run just the docstring pass after a code change without regenerating a README that hasn't actually changed.

## Stage 1: find every function that actually needs a docstring

```
Persona: You are a Python developer building a static-analysis tool.

Context: I'm building docgen.py. Before generating anything, it needs
to walk a Python project's source files and find every function and
class, along with whether it already has a docstring and, if so, what
that docstring currently says.

Instruction: Write a scan_codebase function using Python's ast module that
walks all .py files under a given directory, and for each function and
class definition, records its name, its parameters (for functions),
its existing docstring if present, and the actual source code of its
body.

Format: One file, docgen.py, plus requirements.txt. Wire it to a CLI
flag, --path, defaulting to the current directory.
```

Run this against a real project first and print the results. Confirm it's actually finding nested functions and methods inside classes, not just top-level definitions, before building anything on top of it.

## Stage 2: generate real docstrings, not restated function names

```
Persona: A senior engineer writing documentation for a colleague's
code, someone who explains why a function exists and what a caller
needs to know, not someone restating the function's name in sentence
form.

Context: docgen.py can now find every function in a project along with
its body and any existing docstring. Here is that code: [paste it]. I
want to generate a real docstring for anything missing one or whose
existing docstring is thin (under one sentence, or just repeating the
function name).

Rules: Never restate the function name as the docstring ("gets the
user" for a function called get_user" is not acceptable). Describe
parameters and return values accurately based on the actual code, not
assumed conventions. If a function's actual behavior doesn't match
what its name implies, note that explicitly rather than describing the
name's implied behavior.

Product: A generate_docstrings function that returns updated source
for each file, with real docstrings inserted in place, formatted for
whichever docstring style the rest of the file already uses (or
Google-style if the file has no existing convention to match).
```

Read a sample of the generated docstrings against the actual code yourself. The specific failure to watch for is a docstring that sounds plausible but describes what the function's name suggests it does rather than what it actually does, the same "sounds right, isn't verified" problem this book flags everywhere else.

## Stage 3: the README and the architecture note

```
Persona: A technical writer producing onboarding documentation for a
project a stranger needs to run today.

Context: Here's a high-level summary of the project structure and what
each major module does (not every line of code, the docstring-level
summary from Stage 2): [paste summary].

Instruction: Generate two separate documents. A README covering what this
project is, how to install and run it, and its actual entry points. An
architecture document describing how the major pieces connect, in
prose, not just a restated file tree.

Product: Two markdown files, README.md and ARCHITECTURE.md. The README
must include a real, copy-pasteable install and run command, not a
placeholder. The architecture document must name the actual data flow
between components, not just list them.
```

## What verified actually looks like

Hand the generated README to someone who has genuinely never seen the project and watch them try to run it using only what's written, if they get stuck on a step the README assumed was obvious, that's a real gap, not a nitpick. Spot-check five generated docstrings against their actual function bodies for accuracy. And re-run the whole tool after making one real code change, confirming the docstring for the changed function actually updates rather than staying stale, which is the entire point of building this instead of writing documentation by hand once and letting it rot.
