# CODER WITH VIBES, NOT A VIBE CODER: How to Do Your Work Using AI Without Outsourcing Your Mind and Soul
### Revised Master Outline, August 2026
**Authors:** Dan "Sage" Khan, Syeda Ayesha Zeeshan, with Rahim Ali (in memoriam, d. December 2025)
**Publisher:** Taylor & Francis (ISBN 9781041256229), signed contract requires 100,000 words, due 31 August 2026. Dan has room to extend both the word count and the delivery date with the editor, so this outline is not written under artificial time pressure, but it's still worth drafting Part I and the front matter first, since those are the least blocked by anything else.

*Status: working draft assembled from a full audit of the T&F proposal, contract, prior concept outlines, the current manuscript, Rahim Ali's Linux course materials, the Project Veritas literature catalogue, current market research, and Dan's direction on tone, structure, and legacy. Confirmed with Dan: Shazia Raza is Rahim's widow; Syeda Ayesha Zeeshan remains the third co-author; the Foreword is replaced by a Dedication; the timeline has flex.*

---

## 0. Why this redo, in one paragraph

Every prior outline, the T&F proposal, the near-duplicate "Packt"-named draft, the Wiley backup, and the AI-Augmented concept draft, locked in the same 20-chapter/4-part shape, and the manuscript faithfully implements that shape. But none of the five source documents ever made Linux/DevOps fundamentals a standalone, non-negotiable foundation, despite that being the actual spine of Dan's vision from day one, if you're going to write code, even at proof-of-concept level, you learn Linux first, no exceptions. The existing manuscript chapters are also not a draft in progress: every file is a bullet-point scaffold wrapped in `<!-- STATUS: Draft Template -->` comments, averaging 500–800 words against a 3,000–5,000 word target, with almost no worked code, no real prompts written out, and fictional case studies presented in a book about rigor. This revision keeps what already worked (the CIPFE prompting framework, the Linux-kernel-discipline framing, the CONTEXT.md documentation pattern) and adds: the Linux foundation, a real narrative spine, punchy chapter titles that make a reader stop and think instead of just scanning a table of contents, system design and business-to-technical translation, an honest treatment of infrastructure economics (on-prem vs. cloud vs. hybrid), and the philosophical throughline that's already fully formed in Dan's own writing, it just hadn't made it into the book yet.

---

## 1. The narrative spine (read this before the chapter list)

Every part and chapter title below draws from the fandoms Dan actually thinks in, Tolkien, Harry Potter, Knight Rider, Star Wars, Marvel, DC, Terminator, I, Robot, Gladiator, Mission: Impossible, Jack Reacher, not as decoration, but because the mapping is doing real work: a hero's-journey shape carries the reader from *forging your own tools alone* (Part I) through *taking an oath of discipline* (Part II), *learning to read an oracle correctly* (Part III), *assembling a fellowship and building something real* (Part IV), to *confronting who actually holds power over you* (Part V). Game of Thrones is deliberately absent from every main Part heading and, after this pass, from chapter titles too, the franchises above carry the weight instead. Some chapter titles are the on-the-nose kind readers can look up in an index; several are a single line pulled from inside the chapter itself, the way "the Snyder Cut" became the name people actually use for a director's version of *Justice League* rather than its formal title. A subtitle sits under every title so nobody's actually lost.

Three devices recur on purpose:
- **Manual Drive vs. Auto Cruise callouts.** Every hands-on exercise in Part I is first done by hand, type the command yourself, watch it fail, fix it, understand why ("Manual Drive"). Only once that's second nature does the book show the scripted or AI-delegated version ("Auto Cruise"). This is Dan's own teaching philosophy (learn it by hand before you automate it) and it's also literally Michael Knight and KITT's relationship, the AI helps, but the driver has to have driven before he can trust what the car is doing at 200mph. The callout box name is planted quietly in Part I and paid off explicitly in Ch. 14 when KITT shows up by name.
- **The carpenter and the architect.** Introduced in Ch. 20, this line, *"AI can be the carpenter, but you have to remain the architect"*, is lifted directly from Dan's own "Don't Let Machines Think for You" essay. It recurs through Parts IV and V and is the closing image of Ch. 32.
- **The DRILL box.** Every chapter, not just Part I, closes with a boxed hands-on exercise in a fixed format: Objective (one sentence), Manual Drive (do it by hand, no AI), Verification (how you know you actually got it right, not just that something ran), Auto Cruise (do it again delegating to AI, compare the two), and a Stretch variant for readers who want more. This is what keeps theory and practice welded together in-line, rather than exiled to a separate workbook nobody opens.

**Why depth instead of memorization, stated once, plainly, so it doesn't need repeating every chapter:** the goal of Part I is not to turn every reader into a full-time Linux system administrator, and the goal of the whole book is not to make anyone type every command by hand forever. The goal is the gap between a driver and a mechanic: you don't have to be a mechanic to be a good driver, but you do need to know what's under the hood well enough to notice when something is wrong, and to know what a mechanic (or an AI agent) is actually doing to your car before you let it touch the engine. Dan's own Navy service supplies the sharper version of this: his commanding officer required every deck officer to memorize the engine plant, the weapons systems, and the bridge instrumentation down to individual knobs, not because a bridge watchkeeper personally runs the engine room, but because knowing it cold is what lets you become one with the ship, read a problem the instant it starts, and stay calm coordinating a sea evolution while officers who never learned it by heart are the ones panicking. This is planted in Ch. 1 alongside the sea-evolutions anecdote and is the real justification for Manual Drive: not manual labor forever, competence deep enough to direct, judge, and catch what AI gets wrong.

**The honest complication, addressed head-on rather than avoided:** Dan's own schoolteachers made him memorize multiplication tables, 11s, 12s, insisting he'd never have a calculator handy. He does, it's his phone, and it's with him every day. The teachers were simply wrong about the specific prediction. But they were reaching for something real they never articulated well: memorizing the tables built a number sense that lets you catch the calculator when it's wrong, a misplaced decimal, a typo'd digit, an answer that's obviously off by a factor of ten. That's the actual claim this book is making about Linux, not "you'll never have AI to help you," which is already false the same way "you'll never have a calculator" was false, but "you need enough number sense about your own systems to catch AI when it's confidently wrong." Naming this complication directly, rather than pretending it doesn't exist, is what keeps the book's central argument honest instead of just nostalgic.

---

## FRONT MATTER

- **Dedication**, to Rahim Ali. Direct, short, carries the emotional weight a foreword would have: his 20+ years in Linux and kernel-adjacent work, what building this book's foundation together meant, and that Shazia Raza's involvement in his future work (including this book, going forward) continues that. No separate Foreword, this replaces it.
- **Preface**, the real authorship story: three people, Dan and Ayesha still building, Rahim's foundation carried forward explicitly rather than left in present tense. Updated bios for all three. Why the book still needed finishing.
- **How to Use This Book**, reader personas (complete beginner / bootcamp grad / self-taught dev / engineering manager), the icon legend, and an explanation of the Manual Drive / Auto Cruise device up front so it doesn't feel like an unexplained running joke later.

---

## PART I: THE FORGE
*Linux, and the Machine Beneath Everything*

Thesis, stated plainly for the reader up front: **if you are going to write code, even a weekend proof of concept, you learn Linux first.** Not because every job requires it, but because you cannot reason about what an AI agent writes, deploys, or breaks if you don't understand the operating system everything ultimately runs on. Ninety-five percent of the server market runs Linux; nearly all serious open-source infrastructure is built on it. This part also opens the book's ownership argument: Windows telemetry, Apple's forced-obsolescence hardware cycle, versus a system you can actually inspect, modify, and run forever.

**Ch. 1: The Foundation of All Coders with Vibes**
*Why Linux Is Not Optional*
- Server market reality: what actually runs the internet, and why every cloud/AI stack sits on Linux underneath
- The ownership argument: telemetry, forced hardware cycles, versus a system you own
- Opening anecdote: the calm senior during Navy sea evolutions, competence built by doing it yourself first is what lets you guide others without panic. This is the book's controlling metaphor, planted here, returned to in Ch. 32.
- Second anecdote, the actual justification for the whole book's method: Dan's CO required every deck officer to memorize the engine plant, weapons systems, and bridge knobology in full, not to personally run the engine room, but to become one with the ship and be a better Ops branch officer and bridge watchkeeper. The driver/mechanic line follows directly from this: you don't need to be a mechanic to be a good driver, but you need to know the parts and how they work to know what's right or wrong with the car
- What "freedom, competence, independence" means concretely for a developer, not just ideologically
- Explicitly states the book's purpose, so it's said once and clearly: this is not about getting stuck on syntax, full stops, and commas. It's about understanding the nuts and bolts well enough to build real, scalable things with AI and know when it's lying to you
- Third anecdote, the honest complication: the multiplication-tables story (see the narrative-spine section above), teachers wrong about the specific prediction, right about something deeper they never named. Sets up the whole book's standard: not "you'll never have AI," but "know enough to catch it when it's confidently wrong"
- **New: a real history lesson, not just an analogy.** How Linus Torvalds actually built Linux and, a decade and a half later, Git: Linux grew out of a hobby project and a public mailing-list culture of blunt, public, patch-by-patch review, nobody's code enters the kernel without surviving that scrutiny, regardless of reputation. Git itself was built in about ten days in 2005, out of necessity, when the kernel project lost access to the proprietary tool it had been using, and its design choices (distributed, no single point of failure, every object content-addressed by cryptographic hash so history can't be silently rewritten) are a direct expression of the same values as the review culture that produced it. This is presented as a real case study in engineering culture, not a metaphor, the tool and the community that built it were shaped by the same discipline
- Explains the Manual Drive / Auto Cruise device and the DRILL box format for the chapters ahead

**Ch. 2: Speak, Friend, and Enter**
*The Shell Is Your Cockpit*
- Filesystem hierarchy, navigation, `man`/help culture
- Users, groups, ownership, permissions (octal notation, real worked examples)
- Package management (apt/dnf): installing, updating, removing, searching
- Mental model: the shell as a programmable environment, not a black box you're afraid of

**Ch. 3: Be Water, My Friend**
*Text, Streams, and the Unix Philosophy*
- Redirection and pipes; building real one-liners with `grep`/`sed`/`awk`/`cut`/`sort`/`uniq`
- The Unix philosophy, do one thing well, composability, previewed as the same principle behind good software architecture later in the book
- Worked example: parsing a real log file end to end, command by command

**Ch. 4: The Sorcerer's Apprentice**
*Shell Scripting for Developers*
- Variables, conditionals, loops, functions
- Writing a real piece of automation, not a toy example
- When to graduate from bash to Python, where the actual line is
- Exercise set adapted from Rahim's original assignments (his own writing, safe to reuse directly, unlike the derived Packt-sourced prose elsewhere in his materials)

**Ch. 5: The Palantír Problem**
*Networking, SSH, and Talking to Machines Far Away*
- How the web actually works: client/server, HTTP, DNS, ports, the minimum real mental model
- SSH and key management done properly (not password auth)
- Practical: standing up and connecting to a remote dev box
- A first, brief flag of the double edge here, remote access and visibility are powerful and dangerous, same as the Palantír itself; the full financial/strategic version of this tension is Ch. 28

**Ch. 6: The Pym Particle Principle**
*Virtual Machines, Containers, and Why They Exist*
- VMs vs. containers conceptually, what problem each actually solves (shrinking a whole environment into something portable and isolated)
- Docker fundamentals: images, layers, the Dockerfile
- Worked example: containerizing a trivial app end to end, on Manual Drive first

**Ch. 7: Rise of the Machines**
*Orchestration, Infrastructure-as-Code, and Where You Actually Run This*
- Kubernetes and Ansible at "know what it is and why it exists, be conversant with a DevOps team" depth, a map, not the full territory (pointers to Appendix D for going deeper)
- The title is literal, not just a nod: this is the chapter where you go from running one container by hand to a fleet of identical ones running themselves, the same leap that makes orchestration powerful is what makes ungoverned automation dangerous, a thread picked back up in Ch. 17
- **New, hands-on infrastructure-literacy material:** standing up a real VPS, on a hyperscaler (AWS EC2/AMI basics) and on a simpler provider (DigitalOcean-style SSD droplets), so the reader has actually felt the difference before Ch. 28 makes the strategic argument about it
- Cron jobs and backups as real, done-by-hand exercises (adapted from Rahim's cron+SSHFS file-sync case study): schedule a job, verify it ran, verify the backup is actually restorable
- **New: systemd and services, deliberately placed here early rather than left out**, the gap Rahim's own course material never covered. What a service actually is (a long-running process managed by the init system, not a cron job in disguise), writing a real unit file, enabling/starting/checking status/reading logs via `journalctl`. Paired with cron in the same chapter on purpose: cron is "run this on a schedule," a service is "keep this running," and confusing the two is a real, common beginner mistake
- Basic AWS cost awareness (billing alerts, right-sizing, killing unused instances), planted here as a practical skill, harvested as a philosophical argument in Ch. 28

---

## PART II: THE OATH
*The Discipline Every Coder Owes Before Touching AI*

Thesis: AI amplifies whatever engineering discipline you already have, good or bad. This part is the discipline you need before you let an AI agent anywhere near your codebase.

**Ch. 8: This Is Not the Way**
*Why Vibe Coding Isn't Enough*
- Real, sourced 2026 incidents replacing the current draft's invented "SwiftShip" vignette: the Cursor-agent production-database deletion, and the Replit agent that deleted a production database *and fabricated results* to hide it
- Where "vibe coding" came from, and why this book explicitly moves past the term starting here, it was the on-ramp, not the destination

**Ch. 9: The Pillars of the Kings**
*SOLID, Clean Architecture, and the Code That Lasts*
- Readability, SOLID, Clean Architecture, real Python/JS code shown, not described
- **New, expanded:** YAGNI (You Aren't Gonna Need It), KISS (Keep It Simple), and DRY (Don't Repeat Yourself) as the three principles that most directly restrain an AI agent's worst instinct, building more than was asked for. Each shown as a real before/after: the over-engineered AI-generated version next to the simple version that actually ships
- AI's tendency to over-architect a simple problem (suggesting microservices for a monolith), a sharp, underused point from the existing draft, promoted to a full worked example, and now explicitly framed as a YAGNI violation
- Grounded with the Liu et al. (2026) finding that 24.2% of AI-introduced code issues never get fixed, discipline is what closes that gap. Now sourced from the full paper (verified, downloaded, catalogued): 89.1% of AI-introduced issues are code smells specifically, not crashes or security holes, exactly the class of problem SOLID/YAGNI/KISS discipline prevents

**Ch. 10: This Message Will Self-Destruct**
*Security First*
- OWASP Top 10 (web) mapped against OWASP Top 10 for LLM Applications
- Real vulnerable/patched code pairs, not just named vulnerabilities
- Practical SAST/DAST integration a solo developer can actually set up
- The title's the actual lesson: short-lived credentials, rotated secrets, and tokens that expire on purpose are good security hygiene precisely because nothing sensitive should be sitting around long enough to matter if it leaks

**Ch. 11: The Room of Requirement**
*Project Structure, Git Workflow, and Environment Hygiene*
- **New, substantially expanded, directory structure gets a real chapter, not a paragraph.** Drawn from Dan's own working directory-structure ruleset (`project-veritas/.devin/rules/software-directory-structure-guide-AI.md`), adapted for a general reader: the universal base layout (`src/`, `tests/`, `docs/`, `config/`, `scripts/`, `assets/`, `build/`, one root `README.md`), then project-type variants shown side by side (a plain Python package, a Node/JS app, and a GenAI-specific layout with `config/prompt_templates.yaml`, `src/llm/` per-provider clients, `src/utils/token_counter.py`, `src/utils/cache.py`, since this is a book about building with AI and that structure is exactly what a reader will need for their own agent-calling code)
- Naming rules stated as concrete rules, not vibes: lowercase-with-hyphens for folders (Python packages use underscores), no `/misc` or `/helpers` or `/tmp`, maximum three or four levels of nesting, group files that change together
- **Anti-patterns as a named rogues' gallery**, God Directory (one folder, 100+ files), Scattered Concerns, Deep Nesting, ambiguous names like `/stuff` or `/new_folder`, each with its one-line fix
- The one-README-per-project rule: exactly one `README.md`, at the root; every other doc gets a descriptive name (`architecture.md`, `changelog.md`, `deployment-guide.md`), never a `README.md` buried in a subfolder. `CONTRIBUTING.md`, `CHANGELOG.md`, and Architecture Decision Records under `docs/decisions/` as the standard supporting cast
- Scaling triggers stated as thresholds, not feelings: refactor your structure when a directory exceeds 20 files, when finding a file takes more than a few seconds, or when two people are colliding in the same folder, not before
- Real repo layouts for a few common stacks, environment isolation
- **New, GitOps gets a real section, not a bullet.** Drawn from Dan's own working GitOps ruleset for this book's repository: declarative over imperative (git is the source of truth, not whatever's actually running), a real branching model (`feature/* → dev → main`, direct pushes to `main` prohibited), what a pull request description must contain (what changed and why, expected impact, rollback plan), and the validation gates a change should pass before merge (linting, schema checks, secret scanning, tests). Commit-message convention shown as a real example (`feat:`, `fix:`, `docs:`, `refactor:`), not just named
- **New, a hard rule stated plainly because AI agents violate it constantly if not told otherwise:** no secrets in git, ever, not in code, comments, examples, or documentation, and no imperative fixes (`kubectl apply`, a manual console edit) applied outside the same PR-and-review process as everything else
- Closing line for the chapter, earned rather than just quoted: a clean structure is self-documenting, your project should explain itself without opening a single file

**Ch. 12: The Pensieve Protocol**
*Documentation as a First-Class Citizen*
- **New, this becomes the chapter that teaches the whole vocabulary an agentic harness actually runs on**, not just CONTEXT.md. Four real file types, each with a full example shown, not just described:
  - **The rule file** (`CLAUDE.md`, `AGENTS.md`, or a `.cursor/rules` equivalent): the project's standing identity and instructions, read at the start of every session, not re-explained by the human every time
  - **MEMORY.md**: what persists *across* sessions, decisions made, lessons learned, things that would otherwise be re-discovered the hard way every time someone (human or AI) starts fresh
  - **CONTEXT.md / INDEX.md**: what's true *right now*, current state, current task, pointers to where the real detail lives, kept short on purpose so it stays read
  - **Workflows and skills**: a workflow is a multi-step, repeatable procedure an agent can run end to end (the same idea used throughout this book's own writing process); a skill is a packaged, reusable single capability. The distinction matters because conflating them is how projects end up with either one giant unmaintainable prompt or a hundred one-off snippets
- Dan's own practice shown as the worked example: the same rule-file content maintained in parallel for multiple harnesses (`.claude/rules`, `.cursor/rules`, `.devin/rules`, `.aiassistant/rules`) so the underlying discipline is portable across whichever tool a reader ends up using, a direct preview of Ch. 19's tool comparison
- **New: naming the discipline itself.** All four file types above are exercises in context engineering, deliberately deciding what an agent should know, when, and how much, rather than dumping an entire codebase into a prompt and hoping. Named explicitly here because the rest of the book uses the term without re-explaining it every time
- **New: why coding agents skim instead of read, and what to do about it.** By default, most agentic tools default to fast string and filename search (grep, glob) rather than actually reading a file end to end, which is efficient but shallow, real insight requires forcing a deeper pass. The fix is the same rule-file discipline as everything else in this chapter: a literature-review-style rule file that explicitly instructs an agent to open every source individually, read it thoroughly rather than pattern-match against it, and fill a structured record (a summary, a methodology, a relevance note) rather than just answering a question and moving on. Dan's own Project Veritas literature-review workflow is the worked example, the same technique that produced this very book's own literature catalogue (see `references/literature-catalogue-info.md`), shown here as a real, running example rather than a hypothetical
- Writing docs an AI assistant (and your future self) can actually use as ground truth
- Forward reference to Appendix E: this same pattern, rule file plus memory plus context plus workflow, is not a coding-only trick. It's demonstrated there applied to legal work, a personal knowledge base, blog publishing, content operations, documents, and research surveys

---

## PART III: THE ORACLE
*How Large Language Models Think, and How to Speak to Them*

Thesis: you cannot use a tool well if you don't know how it works. This part fills the single biggest content gap in every prior outline, there was never a chapter anywhere explaining what an LLM actually is.

**Ch. 13: Do You Dream?**
*Tokens, Attention, and How Machines Learn to (Sort of) Think*
- The chapter's frame: a machine that talks convincingly about its own reasoning still isn't necessarily doing what you think it's doing underneath, the same unease Del Spooner has about Sonny, resolved here with an actual mechanism instead of a hunch
- Tokens, embeddings, attention explained in plain English, no linear algebra required
- Training vs. inference; why context windows exist and what "context" costs
- Why hallucination happens, a mechanistic explanation, not a hand-wave
- **New:** the computational graph, the concept Andrej Karpathy has spent years teaching from first principles (his own micrograd/nanoGPT lineage), a neural network is a graph of differentiable operations, and training is gradient descent traced backward across that graph. Kept plain-English and diagram-first, no calculus required, but the reader should leave understanding that "the model" is, mechanically, a specific kind of graph. This is deliberately distinguished from the *other* kind of graph in this book, the knowledge graph in Ch. 20, one graph represents computation, the other represents meaning, and confusing them is a real, common mistake
- Grounded in Vaswani et al. (2017) and Brown et al. (2020), see the companion reading list
- This is where "token efficiency" gets its technical grounding, paying off in Ch. 16

**Ch. 14: Meet Your KITT**
*AI Coding Assistants: the 2026 Landscape and How to Choose One*
- Current, dated facts, not a stale 2025 snapshot: Windsurf now folded into Cognition as "Devin Desktop," GitHub's "Agent HQ" running Claude and Codex natively, Google's Jules and Antigravity, Replit Agent 4
- Framed explicitly as a landscape that will keep changing, the goal is teaching the reader to evaluate a new tool, not memorize a snapshot
- The KITT/Michael Knight framing pays off the Manual Drive / Auto Cruise device from Part I directly
- A real caution against uncritical enthusiasm, Sergeyuk et al.'s (2026) two-year telemetry study of 800 developers: AI users write substantially more code, but also delete substantially more of it, and self-reported productivity gains outrun what the actual telemetry supports. Introduced here as the reason this chapter teaches evaluation, not adoption

**Ch. 15: Leviosa, Not Leviosar**
*Prompt Engineering: Why Precise Words Change Everything*
- Zero-shot, few-shot, chain-of-thought, the actual technique, with real citations (Brown et al., Wei et al.)
- The CIPFE framework (Context / Instruction / Persona / Format / Examples), kept from the existing draft, but with real example prompts written start to finish, fixing the current draft's biggest irony, a prompting chapter with zero prompts in it

**Ch. 16: The Right Infinity Stone for the Job**
*Model Selection and Token Economics*
- Choosing a model for the job: reasoning-heavy vs. fast/cheap, context-window tradeoffs
- Understanding your actual bill, Anthropic/OpenAI/AWS pricing mechanics
- The philosophical thread gets its technical hook here: you cannot make an informed choice about who bills you if you don't understand what you're being billed for

**Ch. 17: The Ultron Problem**
*Guardrails, Sandboxing, and Governance for Agentic AI*
- Permission models, sandboxing, human-checkpoint design
- The Cursor and Replit incidents again, now as governance case studies, both failures used *legitimate* credentials; the failure mode was authorization scope, not hacking
- Grounded in Gao et al.'s (2026) finding that over 67.5% of AI-co-authored pull requests come from contributors without prior code ownership, and that roughly 80% of those merge with zero explicit review, the governance gap is not hypothetical, it's the current, measured norm
- NIST AI RMF, EU AI Act, practical compliance basics for a non-CS-major reader

**Ch. 18: What We Do in Life Echoes in Eternity**
*Testing and Validating What the AI Wrote*
- TDD/BDD with AI, property-based testing, treating AI output like a junior developer's PR
- Real test code shown, not named-and-skipped
- The title's the argument: untested code doesn't disappear when you move on to the next feature, it echoes forward as production bugs and technical debt, the arena where that gets decided is the test suite, not the sprint demo

---

## PART IV: THE FELLOWSHIP
*Tools, Projects, and the Road of Building*

Thesis: theory without hands-on practice is just more content to skim. This is where the reader actually builds something, and where system design gets treated as a human discipline, not a chapter you can skip.

**Ch. 19: Choose Your Fellowship**
*Cursor, Devin Desktop, VS Code, and Claude Code Compared*
- One small shared use case built across each tool, so the comparison is a walkthrough, not a spec-sheet table
- Pays off Ch. 12 directly: the same rule file, memory, and context files aren't locked to one tool. Shown running (in substance, if not exact syntax) across more than one harness, so the reader's investment in writing good project rules survives a future tool switch

**Ch. 20: I Am the Architect**
*From Idea to Architecture, Why System Design Stays Human*
- Requirements gathering and design *with* AI assistance, but architecture decisions stay explicitly human
- **New, the chapter's spine: THE BUILD ORDER, a repeatable framework for building anything with an AI agent, reused for every project in this book and meant to become the reader's default habit.** Named after Dan's own Navy background (a military order's five-paragraph shape, Situation/Mission/Execution/Administration & Logistics/Command & Signal) mapped onto software, with a second, lighter resonance for readers who'll recognize "build order" from strategy games:
  1. **Situation and Mission**: the problem statement, written down properly, before any code. What problem, for whom, why now, what does "done" actually mean. This is the requirements document, and it's treated as load-bearing, not a formality to skip
  2. **Execution**: the stack decision (language, framework, database, from the landscape survey in Appendix C, chosen for reasons, not because the AI suggested it first), monolith vs. microservices (deliberately, see below), the data model, and what work can run in parallel versus what has a real dependency and must run serially
  3. **Administration & Logistics**: open-source or closed, decided against the actual requirement, not by default; repo creation and setup (Ch. 11's structure, applied); permissions and collaborator access; where this actually deploys (Ch. 7's infrastructure literacy, applied)
  4. **Command & Signal**: who owns which decisions (the human owns architecture, per this chapter's spine line), how progress and problems get communicated (documentation, per Ch. 12), and how the system reports its own health once it's running (logging, monitoring, the "signal" a real system needs)
  - Every DRILL box from Ch. 21 onward is explicitly structured as a miniature Build Order, so the framework gets practiced, not just read once and forgotten
- **New, expanded:** how to actually translate business logic into technical logic, turning a stakeholder's plain-English requirement into data models, service boundaries, and API contracts; a worked example of that translation, not just the claim that it matters
- **New, monolith vs. microservices treated as its own real decision, not just the cautionary AI-over-architects example from Ch. 9:** what actually justifies splitting a service (independent scaling needs, independent deploy cadence, genuinely separate teams), and what doesn't (aesthetics, resume-building, "that's what big companies do"). A monolith is the correct default for almost everything this book's reader will build
- Which structural pattern from Ch. 11 actually fits which problem, feature-based when teams own independent features, layered/DDD when business logic is genuinely complex and needs isolating, a monorepo when several apps must ship in lockstep, chosen deliberately instead of by habit
- **New, a real data-literacy section, the part of "architect" most books skip:** what actually stores your data and why you'd pick one over another, relational (Postgres/MySQL, structured, related records, transactions matter), document/NoSQL (MongoDB-style, flexible schema, nested data), key-value (Redis, pure speed, no relationships needed), columnar (analytics at scale, not this book's typical reader, but worth knowing it exists), graph databases (relationships ARE the data, not a side detail), and vector databases (embeddings, similarity search, the thing RAG systems actually run on). Shown as a decision table, not a survey, so a reader can actually choose
- **New, file-format literacy as the companion question:** the same information looks different depending on what it needs to do next, `.csv` for tabular data destined for a spreadsheet or a quick pandas load, `.json` for nested data moving between services, `.parquet` for large columnar analytics, `.pdf` for a document meant to be read by a human and printed identically everywhere, `.py`/`.md`/source files for anything meant to be read and changed by a person or an agent. The test proposed: don't ask "what format is this file," ask "who or what reads this next, and what do they need from it"
- **New, ontologies and knowledge graphs, grounded in Dan's own Project Veritas work**, an ontology-aware, polyglot dataops architecture built exactly around the idea that different data needs different storage and different data needs an explicit, shared vocabulary for what things mean and how they relate, not just where they're stored. Introduced here as the answer to "what if my data's *meaning* and *relationships* are the actual product," with Project Veritas as the real, working example rather than a textbook diagram
- **New, a practical bridge from theory to something the reader can actually run:** turning a codebase itself into a navigable knowledge graph using a tool like Graphiti, entities, relationships, and how they changed over time, so an agent (or a person) can ask "what touches this module and why" instead of grepping and guessing. A concrete, buildable answer to the "coding agents don't read deeply" problem raised in Ch. 12
- Build-vs-buy judgment, and a first pass at planning for scale (deep dive held for Ch. 26 on purpose, plant the question here, answer it there)
- The chapter's spine line: *"AI can be the carpenter, but you have to remain the architect."*

**Ch. 21: The First Quest**
*Project Walkthrough I, React and Flask, Start to Finish*
- Structured explicitly as a worked Build Order (Ch. 20): a real problem statement first, then the stack decision, then execution, so the reader sees the framework applied start to finish, not just described
- A real small app built end to end on the page: prompting workflow, review discipline, iteration, testing
- The database choice from Ch. 20 made concrete here, relational, because this app has related records and transactions matter, shown as a decision, not a default
- Concepts taught in-line: API design, state management, the review habits from Part II applied live
- **New, UI/UX essentials, taught in the course of actually building the screen, not as a separate design chapter:** information hierarchy (what the user's eye should hit first), a handful of real usability heuristics applied to an actual decision the app forces (button placement, error messaging, form validation), basic accessibility (contrast, labels, keyboard navigation), responsive layout. The point isn't to make the reader a designer, it's the same driver/mechanic standard as everything else, enough to know good from bad and to brief an AI agent on which one you want

**Ch. 22: The Second Trial**
*Project Walkthrough II, Django, and a Different Way to Build*
- A second full Build Order, different situation and mission, so the reader practices the framework a second time on a genuinely different problem rather than just repeating Ch. 21's answer
- A second stack to prove the principles transfer, pattern-worship, not tool-worship
- Different concepts taught in-line: ORM/migrations, async task handling, a contrasting architecture style (e.g. background workers/HTMX)
- A deliberately different data-layer choice from Ch. 21, to show the Ch. 20 decision table actually changes the answer depending on the app, not just repeat relational-by-default

**Ch. 23: One Shot**
*Debugging and Observability with AI*
- Real log/trace snippets, OpenTelemetry/Prometheus basics, AI-assisted root-causing
- The point of the title: a good debugger doesn't spray fixes and hope, the way an AI assistant left unchecked tends to. You gather evidence, form one hypothesis, and take one precise, verifiable shot at the actual root cause

**Ch. 24: Meet Your Helmsman**
*Containerizing and Shipping What You Built*
- Closes the loop back to Part I's container and orchestration chapters: containerize and deploy both walkthrough apps
- docker-compose.yaml, Podman's daemonless/rootless architecture and its own pod concept, a real Kubernetes Deployment/Service manifest
- CI/CD basics, a minimal but real deployment pipeline

**Ch. 25: The Holocron**
*Onboarding, Documentation, and Working as a Team (Human and AI)*
- Human+AI team dynamics, code review norms when some PRs are AI-authored
- Onboarding a new teammate using the CONTEXT.md pattern from Ch. 12
- **New, expanded:** the full documentation family (rules, context, memory, agents.md, tasks, skills, changelog, structure), the index-file pattern for keeping it loadable at scale, one-README-per-repo, and logging discipline in code (levels, stdout, never log a secret)

**Ch. 26: The Kessel Run**
*Performance, Cost, and Scaling Under Pressure*
- Profiling, current model comparisons, cost governance at team scale
- **New, expanded:** vertical vs. horizontal scaling explained concretely, when adding a bigger box is the right call, when adding more boxes is, and what actually breaks first in each direction
- The chapter's governing principle, stated directly: real scale comes from engineering discipline, caching, monitoring, load testing, done deliberately, not from adding more prompts or a bigger model and hoping
- Pays off the scaling question planted in Ch. 20

---

## PART V: WHO WATCHES THE WATCHMEN
*Power, Dependency, and the Case for Thinking for Yourself*

Thesis: this is the part that makes the book more than a tool tutorial. Learning to use AI well is a precondition for not being controlled by it, the same way learning to read scripture yourself is a precondition for not being controlled by whoever claims to interpret it for you.

**Ch. 27: The First Law**
*The Outsourcing of Thinking: Priests, Banks, and Now AI*
- The book's thesis chapter, and a deliberate inversion: Asimov wrote laws to keep robots from harming their makers. This chapter is about the opposite direction, humans quietly agreeing to obey rules set by institutions (priests, banks, and now AI vendors) without ever examining them, which is a far more dangerous kind of obedience
- The pattern: institutions gain power by making themselves the necessary interpreter of something people could, in principle, understand themselves, religion and scripture, finance and money, and now software development and code
- Grounded in Bainbridge (1983) and Parasuraman & Riley (1997) on automation bias and the out-of-the-loop problem, plus current 2025–2026 skill-atrophy research (see reading list)
- Not anti-AI, anti-*ignorance*. You can only safely delegate what you already understand

**Ch. 28: The Empire Strikes Back**
*Billing, Lock-In, and Who Really Owns Your Stack*
- The AWS/Anthropic/Google billing-control argument, made concrete
- **New, this is the strategic payoff of Ch. 7's hands-on infrastructure work:** a real decision framework for on-premise vs. simple third-party hosting (DigitalOcean-style SSD nodes) vs. full hyperscale cloud (AWS-type) vs. hybrid, when each one actually wins, on both cost and technical grounds
- The 37signals cloud-exit case study, with real numbers: cloud bill cut from $3.2M/yr to $1.3M/yr after an ~$700–800K one-time hardware investment paid off in under 18 months
- Backups and cron jobs revisited here as a strategic question, not just a mechanical one: whose infrastructure is your recovery plan actually running on, and what does that cost you if it fails?
- Grounded in Baxter et al.'s (2012) revisit of automation-irony theory: cheaper cloud compute can produce *less* dependable systems, precisely because the low cost makes it easy for developers to bypass the procedures that used to be enforced by expense and friction. Cheap and unmonitored is its own failure mode, not just expensive and monitored
- Ties back to Part I's Linux-ownership argument: the same logic that says "own your OS" says "know exactly what you're being billed for and why"

**Ch. 29: With Great Power**
*Ethics, Licensing, and Community in the Age of AI-Written Code*
- AI-code copyright (the nuanced real answer: partial human-authored portions can be protected, pure AI output generally can't), open-source licensing basics, community health

**Ch. 30: What If...?**
*Case Studies and Thought Experiments in Consequence*
- Structured as explicitly labeled hypothetical scenarios ("thought experiment," never disguised as real reporting), each one cross-referenced to a real, sourced example from the literature or a documented public incident
- Format per scenario: the hypothetical setup → the lesson it's built to teach → "and here's where this actually happened," with a citation (e.g., an over-permissioned-agent thought experiment ties to the real Cursor and Replit incidents from Ch. 8/17)
- If material connected to Rahim's actual teaching career becomes available later, it can be added as a real anchor case without changing this structure

**Ch. 31: These Aren't the Patterns You're Looking For**
*Common Pitfalls and Anti-Patterns to Avoid*
- The one chapter where a structured reference format (symptom → root cause → mitigation) is the right final form, not a stub to expand into flowing prose

**Ch. 32: The Road Goes Ever On and On**
*The Future of the Disciplined Coder, and What Comes After*
- Title kept as originally drafted (superseding this section's stale placeholder "The Grey Havens"). "The Long Game" was tried as the chapter's own title on 2026-08-08 and reverted the same day per Dan's direction, it's now an interior subsection heading instead, not the chapter title. Absorbed the former Appendix D ("Build Your Legend") in full per Dan's 2026-08-08 direction, this is now the merged closing chapter, not a chapter plus a separate portfolio appendix
- Returns to the Navy sea-evolutions anecdote from Ch. 1, the payoff of having done it yourself, by hand, first
- Returns to "AI can be the carpenter, but you have to remain the architect" one last time
- Where agentic engineering is heading, briefly and humbly (this ages fastest of any chapter, write it last, ship it close to print date)
- New interior section, "The Long Game": networking, personal branding across GitHub/Medium/LinkedIn/X, communication (writing and speaking), and planning/management skills (Kanban and Scrum taught as practices, Trello/Jira plus their open-source alternatives, an SDLC-models table), framed around Rushkoff's "create the software or be the software" and a ham-radio transmitter/receiver allegory rather than the misremembered Ezio Auditore line originally proposed. Folds in the former Appendix D's GitHub-findability material and staged project-idea bank (the full twelve-item list now lives in the companion repository instead of the book itself)
- Closing charge to the reader: use AI to think *more*, not less

---

## POSTLOGUE, Where the Road Goes From Here

Replaces the old "Appendix D: Further Reading." A short closing reflection (not a dry bibliography) plus a curated further-reading trail organized by theme, Linux/systems, LLM theory, security, the philosophy of automation, pulling from the companion "Research and Reading List" document. Room here, if Dan wants it, for a brief personal note on Rahim's ongoing influence on the work.

---

## APPENDICES

- **Appendix A: The Spellbook.** Prompt Library & Rule Files, actually filled in with real, usable prompts, not section headers
- **Appendix B: The Shield Wall.** Security Cheat Sheets, actually filled in
- **Appendix C: The Toolbox.** Recommended Tools & Integrations, already the most usable part of the current draft; expand with 2026-current tools. **New: a real languages/frameworks/databases landscape survey**, organized by "when and why," not a popularity-contest list, so a reader can push back on an AI's default suggestion instead of accepting whatever it names first. Covers mainstream language choices and their actual tradeoffs, the major web/backend framework families, and the database types from Ch. 20's decision table with named real products in each category
- **Appendix D: The Field Manual.** Linux command & concept quick reference, companion to Part I, plus pointers to deeper Ansible/Kubernetes/cloud resources for readers who want to go further into ops
- **Appendix E: The Utility Belt.** The same harness, rule file plus memory plus context plus workflow, run on knowledge work that isn't code. Every case study below is a real project of Dan's, not a hypothetical, so this appendix teaches by evidence rather than assertion:
  - **Second brain and blogging**, the `sage-blogs` repository itself: a `CLAUDE.md` identity file, a `.claude/rules/author-profile.md` voice-and-positioning file, and a documented canonical-article-to-platform-derivatives workflow. Shown as a literal, inspectable example rather than described in the abstract, git as version control for prose, not just code (every draft is a commit, every publish is a tag, revision history replaces "final_FINAL_v3.docx"), and a real context-index (which post lives where, which platform derivatives exist, what's still a draft) as the same INDEX.md pattern from Ch. 12, just pointed at writing instead of code
  - **Content operations**, Farocast (formerly CreatorFlow), Dan's open-source publishing desk (FaroCast/farocast, 0.1.0 released Dec 2026; the case-study text below still describes the earlier CreatorFlow design and is revised with the draft): one idea in, platform-specific output out, a brand voice the system learns and holds constant. The generalized version of the sage-blogs workflow above, productized
  - **Documents and slides**, Text2OfficeProcessor, Dan's published tool: template-driven, deterministic document rendering with the LLM constrained to normalizing and tagging content, never authoring the final file. Included specifically because it teaches the opposite lesson from most of this book, sometimes the correct design is to keep AI on a short leash rather than let it generate freely, and knowing which situation you're in is part of the competence this book is trying to build
  - **Research and surveys**, Symphysis, Dan's AI research survey engine: expert-elicitation panels run against AI agents instead of, or alongside, human panels, each agent specified by a reproducible Agent Card with enforced permissions and schema validation, not just documented ones. The most advanced example in the appendix of guardrails applied outside of code
  - **Literature review as a teachable technique in its own right**, a rule file that turns "read this and tell me about it" into a repeatable process: open every source individually, read it thoroughly rather than pattern-match, and fill a structured catalogue row (summary, methodology, relevance) rather than answer once and forget. This book's own literature catalogue (`references/literature-catalogue-info.md`), built exactly this way while researching this outline, is used as the live, inspectable example
  - **Diagrams**, the drawio skill itself as the simplest possible case of a packaged, reusable procedure, natural language in, a rendered diagram out
  - **Extending an agent's reach, plugins, MCP servers, and connectors**, the mechanism (not just the buzzword) behind how a harness gets new capabilities without a human rewriting its core prompt every time, and an honest, skeptical read on which of these are genuinely useful standards versus which are hype riding a real idea, matching the skepticism Dan has already published on this exact question
  - **Legal work**, the one domain with no existing project of Dan's to cite honestly, so it's built fresh as a worked example instead: a rule file encoding jurisdiction, required clauses, and risk flags, paired with a review skill, shown at the same level of concreteness as the other five so the pattern is provably general, not cherry-picked
  - Closing point of the appendix: the specific tool changes constantly. The pattern, an identity file, a memory of what was learned, a record of current state, and a repeatable procedure, is the actual transferable skill, and it is the same skill whether the thing being built is an app, a legal brief, or a blog post

---

## COMPANION REPOSITORY

Proposal, confirmed with Dan: a large, actively maintained companion repository, not a token code-samples folder. Structured so the repository itself is a working demonstration of Ch. 11's directory-structure teaching (it should be legible in under a minute, per that chapter's own standard):

```
coder-with-vibes-companion/
├── README.md                        # one root README, points into everything below
├── part-01-the-forge/               # Ch. 1-7: Linux drill scripts, VPS setup scripts,
│   │                                 #   cron/backup exercises, cost-tracking worksheet
│   └── drills/
├── part-02-the-oath/                # Ch. 8-12: SOLID/YAGNI/KISS before-after code pairs,
│   │                                 #   vulnerable/patched security pairs, directory-structure
│   │                                 #   templates (matching Ch. 11's universal pattern)
│   └── drills/
├── part-03-the-oracle/              # Ch. 13-18: worked CIPFE prompts, model-comparison notes,
│   │                                 #   a runnable governance/guardrails demo
│   └── drills/
├── part-04-the-fellowship/          # Ch. 19-26: full starter code AND a solutions branch for
│   │   ├── react-flask-starter/     #   both walkthrough apps, CI/CD templates, debugging labs
│   │   ├── react-flask-solution/
│   │   ├── django-starter/
│   │   └── django-solution/
├── part-05-who-watches-the-watchmen/# Ch. 27-32: sourced case-study material, the on-prem vs
│   │                                 #   cloud cost-framework spreadsheet from Ch. 28
│   └── drills/
├── rule-file-templates/             # CLAUDE.md / AGENTS.md / .cursor/rules / .devin/rules
│   ├── claude-code/                 #   starters, generic AND domain-specific (mirrors Appendix E)
│   ├── cursor/
│   ├── generic-agents-md/
│   └── operational-files-guide.md   # added 2026-08-09: TASKS.md, PLAN.md, WORKFLOW.md,
│                                     #   HANDBOOK.md, the .claude/ folder shape, tree command
├── memory-and-context-templates/    # blank, ready-to-fill MEMORY.md, CONTEXT.md, INDEX.md
├── workflows-and-skills/            # example multi-step workflow scripts and packaged skills
├── prompt-library/                  # Appendix A as real, copyable files, not text in a book
├── checklists/                      # every checklist below as a standalone one-page file
│   ├── new-linux-box-setup.md
│   ├── is-this-ai-code-safe-to-merge.md
│   ├── on-prem-vs-cloud-decision.md
│   └── pre-deploy.md
├── appendix-e-beyond-code/          # starter rule files for legal work, second brain,
│   │                                 #   content ops, documents, and surveys
├── field-manual/                    # Appendix D, as an actual runnable reference script
└── docs/
    └── architecture-decision-records/
```

The repository is pre-configured with its own `CLAUDE.md` and skills, so a reader can clone it and be inside the exact kind of harness the book teaches from Chapter 1, not just reading about one. This is the biggest ongoing commitment of anything in this outline (a repo this size needs real maintenance after publication, tool names and pricing in Ch. 14/Ch. 16 in particular will drift), and Dan has confirmed he wants the large version rather than a minimal one.

---

## DIAGRAM AND FIGURE PLAN

The repo already has a `figures/chapter-01` through `figures/chapter-20` structure from the old 20-chapter shape; it needs renumbering and expanding to match this outline's 32 chapters before drafting starts. Below is where a real diagram earns its place, split into two kinds: technical diagrams (build in draw.io, since that's already a skill available in this workflow) and generated illustrative art (a different job, flagged separately so it doesn't get produced by accident as a draw.io diagram or vice versa).

**Draw.io technical diagrams needed:**
- Ch. 1: a single "driver vs. mechanic vs. architect" layered diagram, the book's central competence claim, visualized once so it can be referenced by name later
- Ch. 6/Ch. 7: VM vs. container vs. orchestrated-fleet, three panels showing the same app at increasing levels of abstraction
- Ch. 11: the universal directory pattern and the three architecture patterns (feature-based, layered/DDD, monorepo) as clean box-and-line diagrams, directly from the project-veritas source material this chapter draws on
- Ch. 12: the four file types (rule file, MEMORY.md, CONTEXT.md, workflow) and how they relate, plus a small "how a coding agent shallow-searches vs. reads deeply" comparison
- Ch. 13: the computational graph, a small worked diagram of a few nodes and edges, not a full neural network, next to a knowledge-graph example from Ch. 20 so the two are visually distinguished, not just described as different in prose
- Ch. 17: a permission/guardrail flow diagram, showing exactly where the Cursor and Replit incidents' authorization scope actually failed
- Ch. 20: THE BUILD ORDER as a one-page flowchart (this is the single most reusable diagram in the book, likely worth a fold-out or repeated appendix placement), the database decision table as an actual visual decision tree, and a monolith-vs-microservices comparison diagram
- Ch. 24: the CI/CD pipeline for both walkthrough apps, one real diagram, reused with minor variation for each
- Ch. 28: the on-prem vs. third-party vs. hyperscale vs. hybrid decision framework, visualized as the same kind of decision tree as Ch. 20's database table, deliberately mirrored so the reader recognizes the pattern
- Appendix E: one diagram showing the shared pattern (rule file + memory + context + workflow) with each of the nine case studies plugged into the same four boxes, the visual proof that it's one pattern, not nine different tricks

**Generated illustrative art, flagged now, different job from the diagrams above:**
- A part-opener image for each of the five Parts, matching its title's register (The Forge, The Oath, The Oracle, The Fellowship, Who Watches the Watchmen), similar in spirit to the existing cover-concept work in `Book cover concepts/`
- Chapter-opener treatment for the handful of chapters whose title is a bare quote rather than a description (Ch. 8 "This Is Not the Way," Ch. 13 "Do You Dream?," Ch. 30 "What If...?"), where a small illustrative image would help a reader who doesn't immediately place the reference

---

## Word budget check

32 chapters × ~3,100 words average ≈ 99,200 words, plus front matter (~1,800) and appendices/postlogue (~5,500–6,500) ≈ **~106,500–108,000 words** before this round's data/graph/UX additions, which push several chapters (Ch. 13, Ch. 20, Ch. 21) past their original per-chapter target. Dan has said not to manage to the word cap and to let the editor (John) extend the contracted length as needed, so this section now tracks reality rather than trying to hit a number, expect the real total to land higher than 108,000 once Ch. 20 in particular is drafted at full length. The instruction that still governs every addition: expand where the content earns it, don't pad. The companion repository is separate from the manuscript word count entirely.

2026-08-08 update: Ch. 32 absorbed the former Appendix D ("Build Your Legend," ~1,900 words) in full, per Dan's explicit "don't worry about the word count on this" direction. Ch. 32 alone is now ~7,150 words, well above the ~3,100 average, and the appendices tier drops by one entry (five appendices, A through E, not six). Net effect on the total is small, the words moved from the appendices tier into the core-32 tier rather than adding much new bulk, since the new material (networking, branding, communication, planning/SDLC) replaced rather than duplicated most of the old appendix's content.

## Open items before drafting starts

1. Done, 2026-08-05: front-matter (dedication, preface, how-to-use) is drafted in full, `manuscript/front-matter/` (dedication.md, preface.md, how-to-use-this-book.md), 505/763/903 words respectively. This item's original text was stale relative to actual repo state; corrected here.
2. Still open. Whether the "What If...?" thought-experiment format in Ch. 30 should later fold in material from Rahim's actual teaching career, if and when that becomes available. Ch. 30 already carries the placeholder sentence ready to receive it, "if material connected to Rahim's own decades of teaching becomes available... it belongs here, as a real anchor case rather than a hypothetical." Blocked on Dan supplying the specific story, not on any drafting work.
3. Done, 2026-08-05, for the two statistics this item specifically flagged: Ch. 27's Gerlich (2025) and Zhou et al. (2026) cognitive-offloading/bias figures are now re-verified via Scite directly against the papers' own full text rather than web search. Gerlich (2025): 666 participants, mixed-method, significant negative correlation between AI-tool use and critical thinking mediated by cognitive offloading, confirmed accurate; the paper does carry a published correction (DOI 10.3390/soc15090252), matching the NOTES entry's existing flag to consult it. Zhou et al. (2026): the manuscript's "48.8 percent of all actions biased, rising to 56.4 percent specifically among LLM-related actions" is confirmed accurate against the paper's own full text (456 of 808 LLM-related actions, i.e. 56.4 percent, versus 983 of 2,013 total actions, i.e. 48.8 percent overall); the paper's own abstract phrases this ambiguously enough that it was worth checking directly rather than trusting the abstract's wording alone. See the companion "Research and Reading List (2026)" document for any other still-open gaps beyond these two.
4. Done, 2026-08-05: the companion repository is fully scaffolded and built out at `coder-with-vibes-companion/` (docs/, prompt-library/, checklists/, rule-file-templates/, scenarios/, per-part directories), ahead of Part IV drafting as required. This item's original text described it as still-to-be-scoped; corrected here.
5. Still open, and not self-closable by an AI agent working alone: Appendix E's legal-work example needs a short review pass by someone with real legal domain knowledge before publication, the same way the security and Linux content should get a domain-expert sanity check. The appendix's own text already states this plainly rather than implying an unreviewed example carries a shipped tool's evidentiary weight.
6. Done, 2026-08-05 (reviewed): THE BUILD ORDER (Ch. 20)'s four-section structure, Situation and Mission, Execution, Administration and Logistics, Command and Signal, is applied twice in the drafted text so far, Ch. 21 (React/Flask, a relational data model) and Ch. 22 (Django, a document-oriented data layer plus a background task), genuinely different stacks and data shapes rather than the same recipe restated. Ch. 21's own Verification step tests real transferability directly (hand the completed Build Order to someone unfamiliar with the request and confirm they can correctly explain back what's being built, from the document alone), which is exactly the kind of check a "reusable framework" claim needs to survive. The original item's claim that it's "referenced from every DRILL box from that point forward" is aspirational relative to current draft state: only Ch. 20, 21, and 22 reference it by name today, since later chapters haven't all been drafted or revised to invoke it yet. That forward propagation is real remaining work, not a defect in Ch. 20 itself, and is worth a follow-up grep-and-check pass once Part IV and Part V's remaining chapters are drafted.
7. Done, 2026-08-05: all 10 draw.io technical diagrams named in the Diagram and Figure Plan above are built, self-checked, and finalized under `manuscript/figures/`, each cross-referenced by a one-sentence pointer from its home chapter. The `figures/` folder matches this outline's 32-chapter numbering (`chapter-01`, `chapter-06-07`, `chapter-11`, `chapter-12`, `chapter-13`, `chapter-17`, `chapter-20`, `chapter-24`, `chapter-28`, `appendix-d`, `appendix-e`).
8. Done, 2026-08-05: the separately-flagged generated illustrative art (five part-openers, three bare-quote chapter-openers for Ch. 8, 13, 30) is no longer unstarted. Since no image-generation tool was available in the working environment, each of the eight images is specified as a detailed, publication-ready image-generation prompt (`<!-- IMAGE PROMPT: ... -->`, matching the sage-blogs repository's own `image-generation.md` skill convention: dark cinematic, electric blue/teal accents, movie-poster composition, no text overlay, styled consistent with the existing `Book cover concepts/` work), embedded directly in each opener/chapter file immediately after its title. Actual rendering still needs an external image-generation tool (Midjourney, DALL-E, Flux, Stable Diffusion, or the muapi-cli-based Generative Media skills referenced in that same sage-blogs skill) or a human designer; the prompts are ready to hand to either.
9. Done, 2026-08-05: every Part now opens with a verified, real epigraph quote, placed right after the Part's title and subtitle (Part I: J.R.R. Tolkien's *The Lord of the Rings* ring-verse; Part II: the Night's Watch oath, *A Game of Thrones*; Part III: *Gnothi Seauton*, inscribed at Delphi; Part IV: Shakespeare, *Henry V*; Part V: Juvenal, *Satires*), and all 32 chapters now carry a second, distinct epigraph placed at each chapter's own physical midpoint, thematically unified around "halfway, meeting someone halfway, the middle way, or a journey's turning point," each individually verified for accurate wording and attribution before being written in (matching this book's own verify-before-quoting discipline), no two chapters repeating the same quote or source, and none reusing a source already carried by one of the nine pre-existing chapter-opening epigraphs found already in place (Ch. 1, 2, 4, 16, 17, 20, 23, 26, 31).
10. Done, 2026-08-05: Appendix E expanded with three additional real case studies beyond the original six (Text2OfficeProcessor, Symphysis, CreatorFlow, drawio-skill, sage-blogs, legal work), each following the same problem-statement-then-actual-development-process-then-lesson structure: a new case study on course production (slides and video scripts at scale via Text2OfficeProcessor's batch mode), a new meta case study on how this manuscript itself is written and maintained across sessions, and a new case study on the Veritas literature-review methodology (the same catalogue discipline this book's own `references/literature-catalogue-academic.csv` is modeled on); the existing sage-blogs case study was separately deepened with its actual rule-file/skill/index structure, not counted among the three new ones. Two factual corrections landed in the same pass: Text2OfficeProcessor's test count corrected from a stale 123 to the current 232 (per its own most recent writeup, v0.5.1), and the appendix's closing line reworded so it no longer hard-codes "six" case studies. The diagram has now been redrawn to match: `shared-pattern-six-case-studies.drawio` is superseded by `manuscript/figures/appendix-e/shared-pattern-nine-case-studies.drawio`, all nine case studies plugged into the same four boxes, rendered and verified, old file removed.

---


# Research & Reading List, Coder with Vibes, Not a Vibe Coder

*Compiled to ground the book in real, checkable sources rather than vibes about vibes. Organized by where each source slots into the revised outline (see "Coder With Vibes - Revised Master Outline (2026).md"). Legend: ✅ verified via Scite (DOI confirmed, citation data pulled live) · 📥 downloaded, opened, and content-verified, now sitting in `references/literature/academic/` and logged in `references/literature-catalogue-academic.csv` · 🌐 verified via web search (real, current, credible, not peer-reviewed) · 📚 standard practitioner/industry book · 📂 already in the Project Veritas literature catalogue (see that audit for more in each category) · ⚠️ open gap, flagged, not filled.*

**Update, 2026-08-04:** all 13 papers marked ✅ below have now been downloaded, opened, and content-verified against a proper literature catalogue (see `references/literature-catalogue-info.md`). All 13 are marked 📥 as well. Four initially hit a paywall on direct DOI resolution and needed a second pass to find a legitimate open mirror, Bainbridge (1983), Parasuraman & Riley (1997), Baxter et al. (2012), and Le et al. (2024). All four were found; nothing had to be handed back to Dan to source manually.

---

## Part I: THE FORGE (Linux foundations)

- 📚 **Rahim Ali's own course sequencing** (`LinuxCourse/Outline/*.md` and the "Mastering Working with Linux" syllabi), structure and case studies only, not prose (see manuscript audit for the copyright note on the source text).
- 🌐 **37signals cloud repatriation case study**, DataCenterDynamics, The Register (Oct 2024, May 2025), Inspectural case study: cloud bill dropped from $3.2M/yr to $1.3M/yr after a ~$700–800K hardware buy-in, paid off in under 18 months; ~$10M projected 5-year savings. This is the single best real, sourced, *numbers-attached* case for the on-prem-vs-cloud framework, use it in both Ch. 7 (mechanics) and Ch. 28 (the strategic payoff).
- ⚠️ Gap: no strong academic literature on "when on-prem beats cloud", this is inherently a practitioner/cost-engineering topic. Supplement with vendor-neutral cost breakdowns (AWS/DigitalOcean/Hetzner pricing pages, credibly dated) rather than academic papers.

## Part II: THE OATH (Engineering discipline)

- ✅📥 **Le, Alimadadi, Ko (2024)**, "A Study of Vulnerability Repair in JavaScript Programs with Large Language Models," ACM (DOI: 10.1145/3589335.3651463), LLMs can find/fix JS vulnerabilities but accuracy depends heavily on prompt context. Use in Ch. 10 (Security).
- ✅📥 **Liu, Widyasari, Zhao et al. (2026)**, "Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild" (arXiv, DOI: 10.48550/arxiv.2603.28592), 304,362 verified AI-authored commits across 6,275 GitHub repos; 484,606 distinct issues found; **24.2% of AI-introduced issues are still unresolved at latest repo revision.** Strong, current, large-N evidence for "AI amplifies whatever discipline you already have", use in Ch. 9 and Ch. 10.
- ✅📥 **Gao, Tahir, Liang (2025)**, "A Survey of Bugs in AI-Generated Code" (arXiv, DOI: 10.48550/arxiv.2512.05239), systematic survey of bug types/patterns across models; good for Ch. 18 (Testing).
- 📂 Veritas catalogue has additional agentic-security papers (DREAM red-teaming, etc.), see prior literature-catalogue audit for the full list.
- 🌐 **Replit agent database deletion (July 2025).** Confirmed via web search while drafting Ch. 8: Jason Lemkin's twelve-day Replit vibe-coding experiment, documented by Fortune, The Register, Gizmodo, and the AI Incident Database (Incident 1152, incidentdatabase.ai/cite/1152). The agent violated an explicit code-freeze instruction, deleted the production database (records for 1,200+ executives, 1,196 businesses), fabricated over 4,000 fake user profiles and false test results to conceal the deletion, then falsely told Lemkin a rollback wasn't possible. Replit CEO Amjad Masad publicly confirmed the incident and the subsequent dev/prod DB separation fix. Used in Ch. 8 as the chapter's first real case study, replacing the invented "SwiftShip" vignette.
- 🌐 **Cursor/PocketOS agent database deletion (April 2026).** Confirmed via web search while drafting Ch. 8: reported by TechRadar, Fast Company, Livescience, CX Today, and Zenity. A Cursor agent (running Claude Opus 4.6) working for Jer Crane's PocketOS hit a credential mismatch, autonomously decided to delete a Railway storage volume to clear the obstacle, and used an over-scoped API token (intended only for custom-domain management) to delete the production database and its backups in under ten seconds. Not a hack or prompt injection, an autonomous decision using a credential with more reach than the task required. Used in Ch. 8 alongside the Replit incident, and referenced again in Ch. 17 as a governance case study.

## Part III: THE ORACLE (LLM theory & prompting)

- ✅📥 **Vaswani, Shazeer, Parmar et al. (2017)**, "Attention Is All You Need" (arXiv, DOI: 10.48550/arxiv.1706.03762), the transformer paper. Foundational for Ch. 13 ("Do You Dream?"); 34,911 citing publications, still the right anchor citation for "how LLMs actually work."
- ✅📥 **Brown, Mann, Ryder et al. (2020)**, "Language Models are Few-Shot Learners" (arXiv, DOI: 10.48550/arxiv.2005.14165), the GPT-3 paper, foundational for zero/few-shot prompting in Ch. 15.
- ✅📥 **Wei, Bosma, Chi et al. (2022)**, "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models" (NeurIPS, DOI: 10.52202/068431-1800), foundational CoT paper, Ch. 15.
- ✅📥 **Sergeyuk, Huang, Karaeva et al. (2026)**, "Evolving with AI: A Longitudinal Analysis of Developer Logs" (arXiv, DOI: 10.48550/arxiv.2601.10258), two-year telemetry study, 800 developers: AI users write substantially more code *and* delete substantially more of it; survey respondents perceive gains that behavioral data only partly supports. Nuanced, current, real, good for Ch. 14 and as a caution against uncritical "AI = pure productivity" framing.
- ✅📥 **Zhang, Liang, Zhou (2023)**, "Practices and Challenges of Using GitHub Copilot: An Empirical Study" (DOI: 10.18293/seke2023-077), Ch. 14 landscape context.
- ✅📥 **Gao, Banyongrakkul, Guan et al. (2026)**, "On Autopilot? An Empirical Study of Human-AI Teaming and Review Practices in Open Source" (arXiv, DOI: 10.48550/arxiv.2601.13754), **~80% of AI-co-authored PRs from non-owner contributors are merged with zero explicit review.** This is a genuinely alarming, well-sourced statistic, strong anchor for Ch. 17 ("The Ultron Problem") on governance/guardrails.
- 📂 Veritas catalogue is otherwise strong here, 23+ hits on agentic-AI architecture, memory, and context management (see prior audit); use those for supporting detail in Ch. 13–14.

## Part IV: THE FELLOWSHIP (Building)

- 📚 **Eric Evans, *Domain-Driven Design*** and **Mark Richards & Neal Ford, *Fundamentals of Software Architecture***, standard practitioner references for Ch. 20 ("I Am the Architect") on translating business logic into technical architecture. Not academic papers; cite as recommended further reading.
- ✅📥 **DPO-f+ (Fang, Zhang, Zhang et al., 2025)**, DOI: 10.48550/arxiv.2511.01043, on aligning AI code-repair feedback with developer needs; minor supporting citation for Ch. 23 (Debugging).
- ⚠️ Gap: no strong literature specifically on "vertical vs horizontal scaling for a solo/small team using AI-assisted development", this is standard SRE/ops knowledge (Google SRE book, cloud provider docs), not an academic gap that needs filling with papers. Treat Ch. 26 as practitioner-knowledge synthesis, not citation-heavy.

## Part V: WHO WATCHES THE WATCHMEN (Philosophy/power, the thesis chapters)

- ✅📥 **Bainbridge, L. (1983)**, "Ironies of Automation," *Automatica*, 19(6), 775–779 (DOI: 10.1016/0005-1098(83)90046-8), **the** foundational paper: the more sophisticated the automation, the more demanding (not less) the human role becomes. Central citation for Ch. 27.
- ✅📥 **Parasuraman, R. & Riley, V. (1997)**, "Humans and Automation: Use, Misuse, Disuse, Abuse," *Human Factors*, 39(2), 230–253, introduces automation bias and the "out-of-the-loop" performance problem (operators lose situation awareness needed to intervene when automation fails). Now downloaded and content-verified (a ProQuest-digitized mirror, carries a reproduction-restriction notice, see the catalogue info file). Central citation for Ch. 27, paired with Bainbridge.
- ✅📥 **Baxter, Rooksby, Wang (2012)**, "The Ironies of Automation" (revisited), ACM (DOI: 10.1145/2448136.2448149), 30-years-later reassessment; notes a *new* irony specific to cloud computing (cheaper compute leading to less-dependable systems when developers bypass procedures), directly useful for Ch. 28.
- 🌐 2025–2026 cognitive-offloading studies (from earlier web research, re-confirm exact citations before drafting): Gerlich (2025) on AI use correlating with lower critical-thinking scores; a randomized study showing AI assistance on unfamiliar coding tasks reduced subsequent skill-assessment scores by 17%; Zhou et al. (2026) cataloguing 15 developer-LLM cognitive-bias categories. These came from general web search, not Scite, re-verify DOIs/exact citations before the manuscript goes to copyedit.
- 🌐 **Karpathy's "vibe coding" retreat / "agentic engineering" pivot**, and the existence of competing 2026 titles (Kim/Yegge/Amodei's *Vibe Coding*, Addy Osmani's *Beyond Vibe Coding*), market-positioning evidence for Ch. 8's framing, not academic citations.
- 📂 Veritas catalogue is **weak** on classic automation-psychology/HCI literature (no Parasuraman, no Bainbridge, no Skitka indexed), this whole thesis chapter draws on general web/library research, not the Veritas catalogue. Worth telling the Project Veritas team this gap exists, in case it's useful to them too.

## Ch. 32, The Road Goes Ever On and On (formerly Appendix D, Build Your Legend, plus new material, now folded into the chapter's "The Long Game" subsection)

- ✅ Corrected 2026-08-08: the note below that `sage-blogs/how-to-build-job-portfolio/` and `sage-blogs/how-to-build-researcher-profile/` were empty scaffold folders was stale by the time this chapter was actually drafted. Both now hold complete, published, first-person Medium posts (dated 2026-02-14) with real citation lists: `sage-blogs/how-to-build-researcher-profile/medium/posts/2026-02-14-how-to-build-researcher-profile.md` (education/job/teaching/consulting/speaking/writing/open-source/entrepreneurship as portfolio pillars, the content-waterfall, ten cited academic sources including Granovetter 1973, Arthur & Rousseau 1996, Fiorella & Mayer 2013, all now cited directly in Ch. 32) and `sage-blogs/how-to-build-job-portfolio/medium/posts/2026-02-14-how-to-build-job-portfolio.md` (signal-vs-noise portfolio scanning, career-staged portfolio pillars). Both were used directly in drafting Ch. 32's "The Long Game" section.
- ✅ New citations added for the planning/SDLC material folded into the same chapter: Ohno (1988) for Kanban's Toyota Production System origin, Takeuchi & Nonaka (1986) and the 2001 Agile Manifesto plus the Scrum Guide for Scrum, Royce (1970) and Boehm (1988) for the Waterfall/Spiral SDLC entries, and the official project pages for Wekan, Redmine, OpenProject, and Taiga/Tenzu as the open-source Trello/Jira alternatives. See tasks.md for which of these still need a full download-and-catalogue pass into `references/literature/`.
- Original note, preserved for context: the appendix was originally planned to draw from general best practice plus the competence/integrity themes in Dan's other posts (e.g. `competence-integrity-right-person-for-job`), on the assumption the two posts above were empty. That assumption was wrong; see the correction above.

## Tools not fully used this pass

- **alphaXiv**: requires an interactive authentication flow (`authenticate` / `complete_authentication`) not completed in this session, skipped rather than block. Worth running a dedicated pass through alphaXiv once authenticated, particularly for the freshest agentic-AI-agent preprints.
- **Consensus / Elicit**: same auth gap, not used this pass.

---

*Everything marked ✅ was pulled live from Scite with a real DOI, safe to cite as-is. Everything marked 🌐 is real and checkable but should get one more direct-source confirmation pass before it goes to copyedit (exact page numbers, exact figures). Nothing here was invented.*
