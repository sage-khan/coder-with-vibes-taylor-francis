# Coder with Vibes, Not a Vibe Coder: Companion Repository

The companion repository for *Coder with Vibes, Not a Vibe Coder: How to Do Your Work Using AI Without Outsourcing Your Mind and Soul* (Taylor & Francis), by Dan "Sage" Khan, Rahim Ali, and Syeda Ayesha Zeeshan; Rahim Ali in memoriam.

Read this file first, because the shape of this repository is itself an example of the discipline the book spends thirty-two chapters arguing for. Nothing in here is a token code-samples afterthought. It's meant to be cloned, read, and actually worked through alongside the manuscript, the same way the book keeps insisting that a rule file, a memory, and a repeatable procedure beat a folder of scattered notes.

If you've never set up Python, a virtual environment, or Jupyter, start with `getting-started-guide.md`. Chapter 2 teaches the Linux filesystem, permissions, package managers, and boot process in real depth and deliberately stops short of Python tooling; that guide is the gap-filler, including how to get a Linux environment at all if you don't have one yet.

## Layout

```
getting-started-guide.md   # Linux, Python, venv/conda, and Jupyter setup
notebooks/                 # six companion Jupyter notebooks (Ch. 3, 9, 13, 16, 20, 30)
prompt-library/            # every prompt from Appendix A, ready to copy, grouped by part
checklists/                # every checklist from Appendix B, plus worked before/after examples
rule-file-templates/       # generic CLAUDE.md / .cursorrules / AGENTS.md starters, plus
                           #   operational-files-guide.md: TASKS.md, PLAN.md, WORKFLOW.md,
                           #   HANDBOOK.md, the .claude/ folder shape, and the tree command
scenarios/                 # multi-stage practice engagements
                           #   project-bank.md: 65 freelance-scale AI project ideas, plus a
                           #   separate 12-item general-engineering practice bank for Ch. 32
                           #   inherited-codebase-engagement.md: a multi-stage scenario
                           #   appendix-e-template-repos/: a copyable starter repo for each of
                           #   Appendix E's six non-code scenarios (decks, blogging, a long
                           #   manuscript, literature review, content ops, legal/document work)
tutorials/                 # a full start-to-finish build for all 65 AI project-bank ideas
part-01-the-forge/         # drills for Ch. 1-7
part-02-the-oath/          # drills for Ch. 8-12, plus drills/the-art-of-the-readme-guide.md
part-03-the-oracle/        # drills for Ch. 13-18
part-04-to-arms/           # drills for Ch. 19-26, plus the two walkthrough apps
                           #   react-flask-starter/, react-flask-solution/: Ch. 21's app
                           #   django-starter/, django-solution/: Ch. 22's Django/Celery/HTMX app
part-05-who-watches-the-watchmen/  # drills for Ch. 27-32, including Ch. 32's networking,
                           #   branding, and Kanban/Scrum toolkit
.github/workflows/         # CI: lint and test on PR, build and tag on merge, one per app
```

## What's actually in here

`notebooks/` holds working code you can run rather than read about secondhand, one notebook each for the chapters where a measured result beats a description: the data-cleaning pass from Chapter 3, real timing comparisons across complexity classes for Chapter 9, a from-scratch attention calculation for Chapter 13, token-cost arithmetic for Chapter 16, the database decision table worked as code for Chapter 20, and a walk through real recorded AI incidents for Chapter 30. All six run standalone on a bare Python install, with inline comments explaining the *why* rather than just the *what*.

`prompt-library/` mirrors Appendix A directly, every prompt from that appendix ready to copy and organized by where in the book it gets used. `checklists/` does the same for Appendix B, with worked before-and-after examples showing what each checklist item actually catches, grounded in OWASP ASVS and the Top 10, specific CWE numbers, NIST references, and real tool names rather than generic advice. `rule-file-templates/` gives you starting points for a `CLAUDE.md`, a `.cursorrules`, or an `AGENTS.md`, the identity file every chapter from Chapter 12 onward assumes you already have, plus `operational-files-guide.md`, the wider map of the whole file family Chapter 12 didn't have room for: `TASKS.md`, `PLAN.md`, `WORKFLOW.md`, `HANDBOOK.md`, the fuller `.claude/` folder shape, and a real reference on using the `tree` command to map a project's own structure.

`tutorials/` is the largest single commitment in this repository: a full, staged, start-to-finish build for every one of the sixty-five project ideas in `scenarios/project-bank.md`. Not an idea and a "done means" checkbox, but requirements, a stack choice with a real justification for why it beat a real alternative, an actual architecture, the staged build itself, and a verification section describing concrete evidence the thing works.

The five `part-0X-*/` folders hold drills matched to that part's chapters: runnable scripts and Dockerfiles where a chapter's DRILL is locally testable (Chapters 2, 4, 6, 7), a step-by-step runbook where it genuinely needs cloud infrastructure this repository has no business provisioning for you (Chapter 5), fillable audit worksheets for Chapters 29 and 31, and pointers to the prompt library, checklists, or walkthrough apps where a part's drills already live elsewhere in here rather than being duplicated. Each part has its own `drills/part-0X-drills-guide.md`.

Part IV carries the two full walkthrough applications: Chapter 21's React and Flask client tracker and Chapter 22's Django, Celery, and HTMX research-digest tool, each shipped as a starter and a solution, with its own Dockerfile, a `docker-compose.yml` that stands up the real infrastructure the chapter specifies, and a working CI pipeline under `.github/workflows/`. All four have passing test suites and a scoped `ruff` config; see each app's `pyproject.toml`. The starter apps ship with deliberately skipped tests, and those are the ones you're meant to make pass.

`scenarios/appendix-e-template-repos/` is the piece tied most directly to Appendix E, which argues that the same four-piece harness the rest of the book builds for software, a rule file, a memory, a record of current state, and a repeatable procedure, works just as well on knowledge work that has nothing to do with code. Each of the six folders is a minimal, copyable starting point for exactly one of those scenarios, stripped down to the reusable pattern rather than any one project's private implementation, so you can fork the one matching your own problem instead of starting from a blank page.

## A word on drift

Specific tool names, prices, and framework versions referenced anywhere in this repository, around model selection and IDE choice especially, will go stale. That's expected, not a defect. The book itself teaches evaluating a new entrant on its own merits rather than memorizing a fixed leaderboard, and this repository asks the same discipline of its own maintenance. Treat every named tool in here as a working example of a category rather than a permanent recommendation, and treat every checklist as a baseline to keep current against your own stack and threat model.

If you're not sure where to start, take whichever chapter you just finished, find its matching folder, and actually do the drill instead of reading about it. That's the entire point of building this repository in the first place.
