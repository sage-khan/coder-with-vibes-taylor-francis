# Appendix A: The Spellbook - Prompt Library & Rule Files

**Gist:**
- *The four prompt frameworks actually in common use, CO-STAR, CRISPE, RTF and RISEN, and an honest account of where my own CIPFE and SCRIPT sit alongside them.*
- *A practical how-to for writing your own rule file and your own skill file from scratch, not just a prompt that generates one for you.*
- *Every prompt below is written out in full, ready to adapt, organized by where it's used in the book so you can find the right one under real deadline pressure.*
- *Copy these into the companion repository's `prompt-library/` folder and adjust the bracketed specifics to your own project.*

## What actually makes a prompt good

Before the library itself, it's worth being explicit about what a genuinely well-formed prompt is built from, because most of what passes for "prompt engineering" advice online is either superstition (magic phrases that supposedly unlock better answers) or so vague it can't actually be applied ("just be clear"). The real answer is more mundane and more useful: a good prompt is built from a small, fixed set of pieces, and leaving one out is exactly where a prompt quietly goes vague.

Chapter 15 already gave you this framework under its own name, CIPFE: Context, Instruction, Persona, Format, Examples. Before going further, I want to be straight with you about where that name comes from, because a book that spends thirty-two chapters telling you to check your sources should not quietly invent a standard and present it as one. CIPFE is mine. So is SCRIPT, further down. Neither is an industry standard, and if you go looking for either one in the literature you will not find it.

What you will find, and what you should know by name, are four frameworks that genuinely are in common use, all of them saying roughly the same thing in different orders. **CO-STAR** (Context, Objective, Style, Tone, Audience, Response) came out of a Singapore GovTech prompt-engineering competition and is the most widely taught of the four, strongest on writing tasks where voice and audience actually matter. **CRISPE** (Capacity and role, Insight, Statement, Personality, Experiment) leans hardest on persona and on asking for several alternatives rather than one answer. **RTF** (Role, Task, Format) is the minimal version, three pieces, genuinely enough for most one-off questions, and the right thing to reach for when a heavier framework would just be ceremony. **RISEN** (Role, Input, Steps, Expectation, Narrowing) is the one built for multi-step work, where the sequence of steps and the explicit constraints matter more than the tone.

Read those four side by side and the overlap is obvious. Every one of them says: tell the model who to be, tell it what you actually want, give it what it needs to know, and say what shape the answer should come back in. CIPFE is my own arrangement of the same pieces, with Examples pulled to the front of my mind because it is the piece I most often catch myself skipping. Use whichever of the five you will actually remember under deadline pressure. The names are scaffolding; the pieces are the point.

**Context** is what the model needs to know about the situation before it can answer well, what system this touches, what data it sees, what already exists around it. **Persona** is the specific judgment or voice you want the model to bring, "a careful senior engineer who favors explicit error messages," not a generic assistant with no particular stance. **Instruction**, which CO-STAR calls the objective and RTF calls the task, is the actual thing you are asking for, stated precisely enough that a competent person could not reasonably misread it. **Format** is the exact shape you need back, a function, a table, a numbered list, so you are not stuck reformatting the answer by hand every time. And **Examples** are at least one concrete input and its exact expected output, written out literally, because a description of what you want is never as precise as a worked instance of it.

Not every prompt needs all five, and forcing a persona onto a one-line lookup question just adds noise. But every prompt below states the pieces that particular task actually needs, labeled plainly, so you can see which piece you'd be missing if you wrote it from scratch yourself. That's the actual, practical value of a framework like this: it's not a ritual, it's a checklist for exactly the abbreviation your prompt is currently making without either of you deciding to make it.

## When CIPFE isn't quite enough

CIPFE carries you through almost everything in this book's own prompt library, and it'll carry you through almost everything you write yourself. But there's a specific point where it starts to strain, and it's worth naming exactly when that is rather than pretending one framework covers every job. It happens once a prompt stops being a single request and starts being closer to a work order: a production system generating code that ships without a human rereading every line, or an agent that's going to touch a real repository, not answer one question in a chat window. Two things quietly go missing right when they matter most. The first is constraints. "Don't do X" tends to get folded into the instruction as an afterthought, one clause at the end of a sentence, when the honest truth is that a serious prompt often carries a dozen non-negotiables, and burying them inside the task description is exactly how one gets missed. The second is verification. CIPFE tells the model what to produce. It never tells the model to check its own work before handing it back, and a model that doesn't compile its own answer, even mentally, before returning it is a model that's making you the only backstop.

So here's the version I actually reach for once a prompt has grown into that kind of work order, and I'll give it a name the same way CIPFE has one, with the same caveat: this one is mine as well, not something you will find in anyone else's course. RISEN is the closest published equivalent, and if you would rather use a name other people will recognize, use that one. Call mine **SCRIPT**, because that's genuinely the right metaphor: you're not asking a question, you're handing the model a script to perform.

**Situation** states the project and the actual goal together, the same way a script's opening scene tells you both where you are and what's at stake, not just background color. **Cast** is CIPFE's Persona under a name that makes the theater metaphor pay off, who the model is playing for this scene. **Rules** is the piece CIPFE quietly folds into Instruction and shouldn't: every non-negotiable constraint, listed on its own, separately, because a rule buried inside a paragraph of task description is a rule that's one skim away from getting missed. **Input** is the actual material the model is working on, kept visibly separate from your instructions to it, the same discipline behind never hand-pasting an entire codebase when you can tell the model what's available and let it ask for the specific files it actually needs. **Product** is Format again, renamed for the same reason Cast was, the exact deliverable you're expecting back, not a vague sense of what "done" should look like. And **Test** is the piece that's genuinely new: an explicit instruction for the model to check its own output before handing it to you, does the code actually compile, does the SQL actually reference columns that exist, does the answer actually address every constraint you listed in Rules, not just the ones that were easiest to satisfy.

A worked example makes this concrete faster than more explanation does. Say you're handing a coding agent a real bug fix inside an existing repository, not asking it to write one function in isolation. **Situation**: "This is a FastAPI billing service; a specific customer is being double-charged on retried webhook events." **Cast**: "A senior backend engineer who's paranoid about idempotency bugs specifically, because that's what this smells like." **Rules**: "Do not change the public API contract. Do not add a new dependency. Any fix must be safe to deploy without a data migration." **Input**: "Here's the webhook handler and the three files it imports from; ask me for anything else you need, don't assume the rest of the codebase." **Product**: "A diff, plus one paragraph explaining why this specific webhook event was processed twice." **Test**: "Before you answer, trace through what happens if the exact same webhook event arrives twice in under a second, and confirm your fix actually handles that case, not just the one you were told about."

None of this replaces CIPFE. It's what CIPFE turns into once skipping the constraints or skipping the self-check would actually cost you something, the same way Chapter 20's Build Order doesn't replace a quick Situation-and-Mission sketch, it's what that sketch turns into once the project is big enough that skipping a step gets expensive. Reach for CIPFE by default. Reach for SCRIPT the moment you notice you're about to hand something real to an agent and haven't written down, anywhere, what it's absolutely not allowed to do.

## Writing your own rule file

A rule file, Chapter 12's whole subject, is the single highest-leverage thing you can hand an agent, and most people writing one for the first time either write far too little (a paragraph that says "be a good engineer") or far too much (a wall of generic best practices copied from somewhere else that says nothing specific about this project). Neither works. Here's what actually goes into one that does.

Start with identity: what this project is, in two or three sentences a stranger could understand, not a mission statement. Then state your directory structure explicitly, so the agent isn't guessing where a new file belongs. Then, and this is the part people skip, write down the rules you've actually needed more than once, the mistake an agent (or a junior teammate) has actually made on this project before, stated as a concrete, checkable instruction rather than a vague value. "Never commit a secret" is a value. "Never write an API key directly into a source file; it belongs in an environment variable read at runtime" is a rule, because it's specific enough that both you and the agent can tell, afterward, whether it was followed. Every rule in a good rule file should pass that test: could you point at a line of output and say, definitively, yes or no, did this follow the rule. If you can't, the rule is too vague to actually enforce, and it needs to get more specific or get cut. Keep the file itself organized the way this book's own rule files are, voice or tone rules together, structural rules together, a list of things that are simply forbidden, on their own, near the top, where they won't get lost in the middle of something longer. And revisit it. A rule file that hasn't changed in months on an active project is a rule file nobody's actually maintaining, which means it's slowly drifting out of sync with how the project actually works.

## Writing your own skill file

A skill is a different kind of file with a different job, and confusing the two is a common mistake. Your rule file loads every single time, into every conversation, so it needs to be short enough that loading it constantly doesn't waste the model's attention on rules that don't apply to what you're doing right now. A skill file is the opposite: something an agent only reads when a specific, occasional task actually calls for it, a defined procedure for one particular job, invoked by name rather than loaded by default. Think of the difference the way you'd think about a new employee's onboarding packet versus a specific standard operating procedure they pull out only when a particular, less common task comes up. The onboarding packet is your rule file. The procedure for closing the books at quarter-end is a skill.

A good skill file names, specifically, what task it's for and when it should actually be invoked, states the exact steps in order rather than a general description of the goal, and includes the concrete output it should produce when it's done, the same way a checklist tells you not just what to do but what "done" actually looks like. Keep a skill narrowly scoped to one real, repeatable job, cataloguing a new research source, generating a specific kind of report, running a specific kind of audit, rather than one skill trying to cover several loosely related tasks at once, which is the skill-file version of the God Directory anti-pattern Chapter 11 already warned you about. If you find yourself reaching for the same skill constantly, on every single task, that's actually a sign it belongs in your rule file instead, not a skill at all.

## The Ground Rules

**Rule file starter (Ch.12).**
Persona: "You are an experienced software architect setting up a new project's ground rules."
Context: "[name, one-paragraph description, tech stack, and any hard constraints]"
Instruction: "Write a project rule file (CLAUDE.md style) for this project."
Format: "Include: project identity and purpose, directory structure following the universal pattern (src/, tests/, docs/, config/), coding conventions specific to this stack, and an explicit instruction never to commit secrets or bypass the PR review process described in [link to your GitOps policy]."

**MEMORY.md seed prompt (Ch.12).**
Context: "Read this project's git history and existing documentation."
Instruction: "Draft an initial MEMORY.md capturing the real architectural decisions you can infer, not guessed context, only what the commit messages and code actually support, each entry as a date, a decision, and the reasoning behind it."
Format: "Flag any decision where the reasoning genuinely isn't inferable from what's on disk, rather than inventing a plausible-sounding one."

**Code review prompt (Ch.9, Ch.11).**
Persona: "A careful senior engineer reviewing a colleague's pull request, not a tool confirming it compiles."
Context: "[describe the project and what this change is supposed to do]"
Instruction: "Review the following diff. Check specifically for: SOLID violations, unnecessary complexity relative to the actual requirement (flag anything that looks like a YAGNI violation), missing error handling on inputs that could realistically be malformed, and any credential, permission, or destructive action that exceeds what this specific change needs."
Format: "A numbered list, each item stating the issue, why it matters, and a specific suggested fix."
Examples: "One finished item should read like this: `3. Unbounded loop over a user-supplied list at services/import.py:41. A caller can pass 200,000 rows and hold a worker for minutes. Cap the batch size and paginate, or move this to the queue.` Issue, why it matters, specific fix, in that order, every time."

**Directory-structure audit prompt (Ch.11).**
Context: "Here is the current file tree of [project]: [paste tree]."
Instruction: "Identify any instance of the following anti-patterns: a God Directory (one folder with 20+ unrelated files), Scattered Concerns (one feature spread across unrelated directories), Deep Nesting (more than 3-4 levels), or ambiguous names (/stuff, /misc, /new_folder). For each one found, propose the specific, minimal restructuring that fixes it."
Format: "Confirm the project still has exactly one README.md at the root afterward."

**Security-hardening audit prompt (Ch.10).**
Instruction: "Audit the following code for OWASP Top 10 web vulnerabilities and OWASP Top 10 for LLM Applications risks: [paste code]."
Format: "For each finding, state the specific vulnerability class, the exact line or pattern responsible, a concrete exploit scenario (not just the vulnerability's name), and the minimal patch that closes it without changing legitimate behavior."
Rules: "Do not report a finding you can't point to a specific line for."
Examples: "A good finding reads: `HIGH: raw string interpolation into SQL at db/reports.py:88. A crafted date parameter reaches the query unescaped. Use a parameterized query.` A bad one reads: `The database code could be more secure.` Give me the first kind."

**Literature-review-style deep-read prompt (Ch.12, Appendix E).**
Instruction: "Read the following source in full, individually, rather than searching for keywords. Do not skim."
Format: "A structured summary: title and authors, one-paragraph content summary, methodology (if applicable), key findings, and a one-sentence relevance note for [your specific project or question]."
Rules: "Repeat this process for each source individually; do not synthesize across sources until every individual summary is complete."

## Talking to the Machine

**Full CIPFE prompt template (Ch.15).**
Context: "[what this code is part of, what data it touches, what system it integrates with]"
Instruction: "[the specific task, stated precisely enough that a competent junior developer couldn't reasonably misread it]"
Persona: "[the specific engineering judgment you want it to bring, e.g. 'a careful senior engineer who favors explicit error messages over silent failures']"
Format: "[exact output shape you need, e.g. 'a single complete runnable function with type hints and a docstring, no surrounding explanation']"
Examples: "[at least one concrete input and its exact expected output, written out literally]"

**Loop-engineered generate-test-fix prompt (Ch.15).**
Instruction: "Write [the function/script], then run it against the tests I've given you. If any test fails, read the actual failure output, make one targeted change in direct response to it, and rerun the full test suite again. Repeat this cycle until every test passes or you hit [N] attempts, whichever comes first."
Rules: "One change per cycle. Never edit a test to make it pass. If two cycles in a row produce the same failure, stop and say what you think is actually wrong instead of trying a third time."
Format: "After each cycle, state which test failed, what you changed, and why you believe that specific change addresses that specific failure, before moving to the next cycle."

**Chain-of-thought debugging prompt (Ch.15, Ch.23).**
Instruction: "Think through this step by step before giving your final answer."
Context: "[paste the actual trace/log/metric]"
Format: "First, list every hypothesis this evidence is consistent with. Second, for each hypothesis, state what additional evidence would confirm or rule it out. Third, only then, state your single best hypothesis and why it beats the alternatives."

**Model-selection self-check prompt (Ch.16).**
Instruction: "Before you answer, classify this task's actual difficulty: is this simple, well-defined, and repetitive, or does it require genuine multi-step reasoning or architectural judgment?"
Format: "State your classification and your reasoning in one sentence before proceeding, so the model choice behind this response is visible rather than assumed."

**Governance/permission-audit prompt (Ch.17).**
Context: "[paste config/environment files]"
Instruction: "List every credential, API key, and permission scope that an AI agent working on [project] currently has access to. For each one, state whether its actual scope matches the narrowest set of actions the agent's current tasks require, or whether it's broader than necessary."
Format: "Flag anything you'd classify as overprivileged, the way an over-scoped Railway or database token was the root cause in the Cursor/PocketOS incident."

**Property-based test generation prompt (Ch.18).**
Context: "[paste function]"
Instruction: "Write a property-based test for the following function. State the invariant that should always hold, regardless of input (not a specific example, a general property), and generate the test using [Hypothesis for Python / fast-check for JS / your framework]."
Rules: "Do not write example-based tests here, that's a separate, already-completed step."
Examples: "For a `parse_duration(str) -> int` function, a good property is: for any non-negative integer n, `parse_duration(format_duration(n)) == n`. That is a round-trip invariant, not three hand-picked inputs. Give me properties of that kind."

## Building

**Build Order kickoff prompt (Ch.20).**
Persona: "A collaborator helping me scope a new project properly before any code gets written."
Context: "[describe the problem in plain English]"
Instruction: "Help me draft a Situation and Mission statement following this shape: the problem, for whom, why now, and a concrete definition of done."
Rules: "Ask me clarifying questions before proposing anything, rather than guessing at requirements I haven't stated."

**Database decision-table prompt (Ch.20).**
Context: "[describe the actual shape, relationships, and access patterns of your data]"
Instruction: "Walk through the decision table from Chapter 20 explicitly: does this data need relational transactions, a flexible/nested schema, pure key-value speed, large-scale analytics, graph relationships as the actual product, or embedding-based similarity search?"
Format: "State your recommendation and explicitly rule out at least one alternative with a specific reason, not just 'it's less common.'"
Examples: "One row done properly: `Postgres with a JSONB column | Feed items whose shape varies by source, sitting alongside relational feeds and subscribers | Loses the cross-document joins a dedicated document store would give you.`"

**Monolith-vs-microservices decision prompt (Ch.9, Ch.20).**
Context: "[describe scale, team size, and actual scaling/deploy-cadence needs]"
Instruction: "Before proposing an architecture, tell me explicitly whether this genuinely justifies splitting into microservices (independent scaling needs, independent deploy cadence, genuinely separate teams) or whether a well-organized monolith is the correct default here."
Rules: "If you recommend microservices, name the specific justification from that list, not a general appeal to best practice."

**Debugging root-cause prompt, One Shot discipline (Ch.23).**
Context: "[paste trace/metrics]"
Instruction: "Here is a structured trace and the relevant metrics for a performance problem. Do not propose a fix yet. First, state your single best hypothesis for the root cause based only on this evidence, and what specifically in the data supports it."
Rules: "Only after I confirm or correct your hypothesis, propose the minimal fix that addresses it."

**Scaling-decision prompt (Ch.26).**
Context: "[paste profile]"
Instruction: "Based only on this evidence, is the bottleneck better addressed by vertical scaling (a bigger box) or horizontal scaling (more boxes)?"
Format: "If horizontal, identify specifically what state would need to be shared or synchronized across instances, and whether the current architecture already supports that."

## Governance and Self-Audit

**"What If" scenario-writing prompt (Ch.30).**
Instruction: "Find a real, documented AI agent incident (security breach, destructive action, governance failure) from [a specific year/timeframe], not from a folklore-adjacent single blog post."
Format: "The source with a URL, the specific facts (date, company, what happened, the consequence), and confirmation you're not conflating it with a similar-sounding but different incident."

**Anti-pattern self-audit prompt (Ch.31).**
Context: "[paste Chapter 31's symptom/root-cause/mitigation table]"
Instruction: "Audit [project] against this list of anti-patterns. For each one, mark it present, partially present, or genuinely absent, and cite the specific file or configuration that supports your judgment."
Rules: "Don't mark something absent just because you didn't check for it."
Examples: "A usable answer names the file and the line: `God Directory: src/utils/ holds 34 unrelated modules including the payment retry logic.` An unusable one says `there may be some organizational issues.`"
