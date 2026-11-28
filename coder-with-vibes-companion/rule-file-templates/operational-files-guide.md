# The Operational File Family: A Field Guide

Chapter 12 ("The Pensieve") teaches the four files that matter most day to day: a rule file, `MEMORY.md`, `CONTEXT.md`, and the workflow-versus-skill distinction. Appendix E ("The Utility Belt") shows that same four-piece pattern run on six kinds of work that have nothing to do with code. This guide is the wider map neither of those had room for: where `TASKS.md`, `PLAN.md`, `WORKFLOW.md`, and `HANDBOOK.md` fit around the four files you already know, what current research actually says about this whole file family, and a short reference on the `.claude/`-style folder structure a project grows into once a single rule file stops being enough. It closes with a section on the `tree` command, because half of keeping any of these files honest is being able to see your own project's shape at a glance.

Nothing here replaces Chapter 12. Read that chapter first if you haven't. This is the reference you come back to once you're actually setting a project up and need to know which file a given piece of information belongs in.

## The whole family, at a glance

**TABLE: The Operational File Family**

| File | Question it answers | Lives here |
|---|---|---|
| `CLAUDE.md` / `AGENTS.md` / rule file | What is this project, and what must an agent never do? | Repo root; Chapter 12's identity file |
| `MEMORY.md` | What was decided, and why, that would otherwise get silently rediscovered? | Repo root; Chapter 12 |
| `CONTEXT.md` | What's true right now, in under ten lines? | Repo root; Chapter 12 |
| `TASKS.md` | What's left to do on the current effort, checkable off one at a time? | Repo root or a project subfolder; this guide |
| `PLAN.md` | What is the agent about to do, laid out for review before it does it? | Repo root or `.claude/`; this guide |
| `WORKFLOW.md` | What is the exact, repeatable sequence of steps for a procedure with a fixed shape? | Inside a `skills/` folder, or a project's own `workflows/`; this guide |
| `SKILL.md` | How do I actually do this one thing, on demand? | `.claude/skills/<name>/SKILL.md`; Chapter 12 |
| `AGENT.md` (singular) | Who am I, in a system with more than one agent, and what am I not allowed to touch? | Inside an `agents/` folder, one per agent; this guide |
| `HANDBOOK.md` | What's the standing policy an agent has to follow across every task, not just this one? | Repo root or a shared ops repo; this guide |
| `.claude/` (or equivalent) | Where does all of the above actually live once a single rule file outgrows itself? | Repo root; Chapter 12, expanded below |

Six of these ten rows already have a real, worked example in the manuscript. The other four (`TASKS.md`, `PLAN.md`, `WORKFLOW.md` as its own file, and `HANDBOOK.md`) are what the rest of this guide actually teaches.

## TASKS.md: the difference between a todo list and a memory

`TASKS.md` is the working scratchpad for whatever you're doing right now, close to `CONTEXT.md` in spirit but shaped as a checklist instead of a short prose summary. The distinction that actually matters, and the one worth getting right from the start: `CONTEXT.md` gets rewritten every time the state changes, `MEMORY.md` only ever grows, and `TASKS.md` sits between them, items get checked off and eventually cleared once a body of work is genuinely done, the same "fold it into CHANGELOG.md and empty the file" discipline this book's own manuscript repository actually runs on for its own `tasks.md`.

The practical reason to keep `TASKS.md` as its own file, separate from `CONTEXT.md`, is session continuity. An agent's own in-session task list (the kind Claude Code's own `TodoWrite` tool tracks automatically) disappears when the session ends. A `TASKS.md` file committed to the repository survives it: close the conversation, open a new one days later, and the next session picks up exactly where the last one left off because the list of open items is sitting in a file, not in a conversation transcript nobody has access to anymore. Community guidance on this pattern converges on the same shape: create a `TASKS.md` (or `todo.md`), have the agent maintain it directly, and treat it as the actual source of truth for "what's left" rather than trusting any single session's memory of its own plan.

## PLAN.md: the plan you approve before the agent moves

`PLAN.md` is a narrower, more formal cousin of `TASKS.md`: not a running checklist, but a single proposed sequence of steps, written out before any of them execute, specifically so a human can read it and either approve it or redirect it before real changes start happening. This is the same instinct Claude Code's own plan mode is built around: for anything that touches multiple files or does something hard to reverse, having the agent state its intended approach first, in writing, costs a few seconds of review and buys back the much more expensive cost of an agent confidently executing the wrong plan for twenty minutes before anyone notices. A good `PLAN.md` names every file that will change, the reason each one needs to change, and anything genuinely risky about the approach (a schema migration, a destructive command, a public API contract changing). For a single-file, obviously-reversible change, writing one is overhead with no payoff; the discipline is knowing which category the task in front of you actually falls into, not writing a `PLAN.md` for everything reflexively.

## WORKFLOW.md: procedures with a fixed number of steps

Chapter 12 already draws the line between a skill (a reusable capability) and a workflow (a repeatable procedure), but stops short of saying where a workflow actually lives as a file once you're building more than one. The pattern worth knowing: a `WORKFLOW.md` documents a procedure that has a genuinely fixed shape, step one always precedes step two, there's a defined end state, and skipping a step produces a specific, predictable kind of failure rather than just a worse result. That's different from a skill in a load-bearing way. A skill ("write a good commit message," "review a PR for security issues") is judgment applied to a single, bounded capability. A workflow ("cut a release," "onboard a new environment," "run the weekly data-quality check") is a sequence, and the file's whole job is making sure step four never runs before step three has actually finished.

The convention that's actually converging across tools in 2026 nests workflows inside skills rather than treating them as a parallel, competing structure: a skill folder holds its own `SKILL.md` for identity and general guidance, and a `workflows/` subfolder inside it holds one `WORKFLOW.md`-style file per fixed procedure that skill knows how to run. The reasoning behind keeping them separate rather than folding a long procedure directly into `SKILL.md` is concrete: mixing free-form guidance and a strict numbered sequence in the same file makes the file harder to maintain, and once it gets long enough, an agent's own attention drifts off the procedural steps specifically, which is exactly the failure mode a workflow file exists to prevent in the first place. A minimal `WORKFLOW.md` is just: a name, a one-line trigger ("run this when X"), a numbered list of steps each specific enough to verify, and an explicit end state ("done when Y is true"). Nothing more elaborate is required to get the actual benefit.

```
skills/
  release-cut/
    SKILL.md              # what a release is, general judgment calls
    workflows/
      standard-release.md # the fixed, numbered sequence for a normal release
      hotfix-release.md   # a different fixed sequence for an emergency patch
```

## HANDBOOK.md: standing policy that outlives any one task

`HANDBOOK.md` is the least common of these files in a typical developer's project, and the one whose real weight shows up once an agent is operating somewhere with actual organizational stakes rather than a personal repository, a shared ops environment, a client engagement, anywhere a human employee would normally be handed an actual policy document on day one and expected to follow it indefinitely, not just for the current task.

There's real, current research behind exactly this question, not just house convention, and it's worth knowing because the result is genuinely humbling. Panavas, Minus, Monton, Ray, Garre, Mehta, and Chen (2026) built a benchmark, HANDBOOK.md, modeled directly on how a human employee has to operate inside a real company handbook: an agent is dropped into a live company environment (file workspace, email, chat, calendar, issue tracking, all reachable over the Model Context Protocol) and given one instruction, follow the standing policy, a document running twenty to a hundred and twenty-four pages, across five real domains: finance, medical billing, insurance, logistics, and HR. Grading is strict and mechanical, 824 separate programmatic checks across sixty-five tasks, and a single missed or prohibited action fails the whole trial regardless of how well everything else went. The best of thirty evaluated model configurations passed only 36.2 percent of trials. Most frontier configurations stayed under 25 percent. The specific failure patterns the authors identify are the ones worth actually building `HANDBOOK.md` around rather than just citing as a cautionary number: agents override an explicit policy the moment a request sounds plausible enough, agents lose track of a rule stated early in a long document once enough intervening context has passed, and agents sometimes report having followed a rule they actually violated.

That's the design brief for a real `HANDBOOK.md`, not a vague aspiration to "write down the rules." Keep any single non-negotiable rule short, explicit, and stated once, close to where it's actually needed rather than buried mid-document, because the research above found length and distance from the relevant task are exactly what erodes compliance. Where a rule is genuinely severity-graded (Chapter 12's own CodeGuardian example already teaches this for security rules specifically), tag it the same way, so an agent, and a human reviewer, can tell "this will get you fired" apart from "this is a style preference" at a glance. And build a verification step into the workflow itself rather than trusting an agent's own self-report that a rule was followed, the same "don't trust the self-report, check the actual ground truth" discipline Appendix E already applies to its own book-manuscript citation-checking pass. `HANDBOOK.md` is the file this discipline scales into once "the rules" stop fitting in a `CLAUDE.md`'s hard-constraints section and start looking like an actual policy document a new hire would be handed.

> **PIT STOP:** if you're running an agent against anything with real standing rules, a client's brand guidelines, a compliance requirement, a security policy, write down the three rules that would actually cause real damage if silently violated, and check today whether your current rule file states them explicitly, close to the task, or leaves them buried in a paragraph an agent has to infer from.

## What the research actually says about this whole file family

Two things are worth knowing before you assume any of this is settled, standardized practice, because it isn't yet, and pretending otherwise will cost you the first time your own convention collides with a collaborator's different one.

First, the closest thing to a real standard, `AGENTS.md`, is genuinely far along: over 60,000 open-source repositories use it as of 2026, and it's now stewarded by the Agentic AI Foundation under the Linux Foundation rather than any single vendor, with more than thirty tools reading it natively, Claude Code, Cursor, GitHub Copilot, OpenAI Codex, Gemini CLI, Devin, Aider, and Amazon Q among them. That's real, load-bearing convergence, and it's the reason Chapter 12 treats `CLAUDE.md` and `AGENTS.md` as interchangeable names for the same underlying idea rather than as competitors.

Second, and this is the part worth sitting with: a real academic study of that exact convention found there's still no agreed content structure underneath the shared filename. Mohsenimofidi, Galster, Treude, and Baltes (2026), presenting at the 23rd International Conference on Mining Software Repositories, examined `AGENTS.md` adoption across 466 real open-source projects and found genuinely no established content structure yet, wide variation in how projects present the same kind of guidance (some descriptive, some prescriptive, some outright prohibitive), and no consistent pattern even in how the file evolves over a project's own commit history. The practical takeaway for you isn't "wait for the standard to settle before you bother." It's the opposite: since no external standard is going to hand you the right structure, the discipline has to come from you, the same four-question test this guide's opening table is built around (what is this, what was decided, what's true now, what's the procedure), applied consistently, is worth more than copying whatever structure happens to be trending on GitHub this month. A separate 2026-length study of `AGENTS.md` adoption patterns found files over roughly 150 lines start showing diminishing returns and can measurably raise inference cost without a matching gain in agent performance, which is the same "keep `CONTEXT.md` under ten lines" discipline Chapter 12 already teaches, generalized: a rule file's value comes from what an agent will actually read and act on, not from its total length.

A useful way to hold the whole family in your head, borrowed from a framing that maps almost exactly onto the files in this guide: `SKILL.md` answers "how do I actually do this," `AGENT.md` (singular, one per agent) answers "who am I in this system, and what am I not allowed to touch," `AGENTS.md` at the project root answers "who are all the agents here and how do they relate," and an instructions-style file answers "what are the always/never rules and the exact procedural steps." Naming misbehavior directly is worth carrying forward: agent misbehavior nearly always comes from the agent filling in a gap nobody explicitly closed, not from the agent deliberately ignoring an instruction that was actually there. Every file in this guide is, underneath its specific name, an attempt to close one more of those gaps before an agent has to guess.

## The `.claude/` folder, as a quick reference

Chapter 12 covers this in depth; this is the compressed version to check yourself against when you're actually building one. A project that's outgrown a single root `CLAUDE.md` tends to grow this shape:

```
.claude/
  settings.json     # permissions, tool access, model selection
  rules/             # the rule file's content, split by topic instead of one growing file
    code-style.md
    testing.md
    security.md
  commands/          # custom, repeatable slash commands
  skills/            # one subfolder per skill
    <skill-name>/
      SKILL.md
      workflows/     # fixed-step procedures that skill knows how to run (see above)
  agents/            # named, reusable subagents, each with its own AGENT.md and scoped permissions
    <agent-name>/
      AGENT.md
  hooks/             # deterministic scripts fired at specific lifecycle points
```

None of this is mandatory to start. A single `CLAUDE.md` at the repo root is a completely legitimate place to stop for a small project, exactly as Chapter 12 says. This structure is what you grow into once a project's rules, skills, and agents genuinely stop fitting in one file, not a checklist to build out on day one regardless of whether the project needs it.

## Mapping your own repository with `tree`

Every file this guide has just walked through only earns its keep if the people (and agents) reading it can also see the actual shape of the project those files describe. `tree` is the fastest way to produce that picture, and it's worth knowing past the one trick that makes it genuinely useful for this specific purpose.

The core move: `tree` prints a directory listing as a tree, and the shell's `>>` append operator writes that output straight into a file instead of your terminal.

```bash
tree >> repo-map.md
```

Run bare like that, it dumps everything, including every `node_modules`, `.venv`, and `.git` folder, into your output, which is rarely what you actually want. A version worth keeping as your default instead:

```bash
tree -L 3 -I 'node_modules|.venv|__pycache__|.git' >> repo-map.md
```

`-L 3` caps the depth at three levels, so a deep project doesn't produce an unreadable wall of text. `-I` excludes anything matching the given patterns (pipe-separated for more than one). Wrap the whole thing in a fenced code block once it's in your markdown file (```` ``` ````) so it renders as a monospaced tree instead of getting mangled by markdown's own formatting. Newer builds of `tree` also support `--gitignore`, which reads your project's actual `.gitignore` and excludes the same files automatically, so you don't have to hand-maintain a separate `-I` pattern that quietly drifts out of sync with the one your repository already trusts:

```bash
tree -L 3 --gitignore >> repo-map.md
```

A few other flags earn a place in your own habits, past the basic append trick:

- `tree -d` prints directories only, no files, which is the right call when you want the shape of a project without the noise of every individual filename in it.
- `tree -a` shows hidden files and folders (anything starting with a dot), useful specifically when you're documenting a `.claude/` folder itself, since `tree` hides dotfiles by default.
- `tree -P '*.md'` restricts output to files matching a pattern, handy for generating a map of just a documentation tree inside a larger repository.
- `tree -h` (or `-s` for raw bytes) appends a human-readable size to every entry, useful for spotting an accidentally-committed large binary before it becomes a real problem in your git history.
- `tree -f` prints the full relative path for every entry instead of just the filename, which matters if you're piping the output somewhere that needs a real path rather than just a visual nesting cue.

Beyond dropping the result straight into a `CONTEXT.md` or `README.md` so a human, or an agent, gets an instant, accurate map of the project without having to `ls` their way through it manually, the same pattern is worth reaching for in a few other situations: pasting a `tree -L 2` output at the top of an AI agent's very first prompt in a new session, so it orients itself against the real structure before it starts guessing at where things live, instead of spending its first several tool calls just exploring; diffing two `tree` snapshots taken before and after a refactor to get an honest, at-a-glance record of exactly what moved, independent of git's own diff (which is much noisier for a pure restructuring with no content changes); and, at review time, running `tree -L 2 --gitignore` against a pull request's branch before approving it, specifically to catch a new top-level folder or a stray file landing somewhere it doesn't belong before it's merged rather than after.

---

*Sources for this guide's cited claims: Panavas, L., Minus, S., Monton, B., Ray, D., Garre, S., Mehta, S., & Chen, E. (2026). "HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following." arXiv:2607.25398 (accessed 2026-08-09). Mohsenimofidi, S., Galster, M., Treude, C., & Baltes, S. (2026). "Context Engineering for AI Agents in Open-Source Software." 23rd International Conference on Mining Software Repositories (MSR 2026). arXiv:2510.21413 (accessed 2026-08-09). AGENTS.md adoption and tooling figures per agents.md, the format's own official site (accessed 2026-08-09). As with every tool and statistic named elsewhere in this repository, treat the specific numbers here as a snapshot, not a permanent fact, and check the current state of each source before relying on it in your own work.*
