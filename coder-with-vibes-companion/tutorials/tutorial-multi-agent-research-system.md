# Tutorial: Build a Multi-Agent Research System

I want to start with why you'd reach for five agents instead of one good prompt, because that's the question a skeptical client is going to ask you, and you should have a real answer ready. A single LLM call asked to "research this topic thoroughly and write a report" tends to do all of it shallowly: it skims a handful of sources, never checks its own claims against them, and writes a report that reads confidently right up until you fact-check the third paragraph. Splitting the job into distinct roles, someone who plans what needs researching, someone who actually goes and researches it, someone whose only job is checking the researcher's work, someone who writes, and someone who critiques the draft before it goes out, isn't bureaucracy for its own sake. It's the same reason a real newsroom doesn't let one person report, fact-check, and edit their own piece. Each role gets to be actually good at one narrow thing instead of mediocre at five.

## Requirements

Picture the client brief: a small investment newsletter wants a weekly research report on a named company or sector, five to eight pages, every factual claim traceable to a real source, delivered by Monday morning with no human researcher on staff to produce it. Concretely, the system needs to:

- Take a topic (a company name, a sector, a question) and produce a written report of a specified length.
- Break that topic into a small number of concrete sub-questions before doing any actual searching, so the research is directed rather than a random walk.
- Actually search the live web for each sub-question and pull real content back, not rely on the model's training-data memory of a topic that may be stale or wrong.
- Verify that every factual claim the researcher produced is actually supported by the source it claims to be supported by, and drop or flag anything that isn't.
- Write a coherent report from the verified findings, not from the raw, unverified research.
- Critique that draft against the original brief (did it actually answer the sub-questions, is anything unsupported, is it padded) and send it back for a revision pass if it fails, capped at a small number of revision rounds so the system can't loop forever.

## Stack

Python, an LLM with function-calling (Claude or GPT-4-class models both work here), and a real web-search API for the researcher role. This tutorial uses Tavily, a search API built specifically for feeding LLM agents clean, already-summarized web results rather than raw HTML you'd have to parse yourself; a plain SerpAPI or Bing Search call works too if you'd rather parse results yourself, but Tavily's whole design point is cutting that parsing step out, which is the actual reason to reach for it here instead of a general-purpose search API.

The harder decision is the orchestration layer, how the five roles actually hand work to each other. A naive approach chains five sequential function calls in a plain Python script: planner runs, then researcher, then verifier, then writer, then critic. That works right up until the critic rejects a draft and you need to send it back to the writer, or worse, back to the researcher because the critique reveals a real gap in the underlying research, not just a writing problem. A plain linear script can't express "go back two steps," only a human editing the script by hand can. That's the actual case for a graph-based orchestrator like LangGraph over a hand-rolled sequence: it models the workflow as a graph with real conditional edges, so "critic rejects, route back to writer" or "critic finds a research gap, route back to researcher" is a normal edge in the graph, not a special case you bolt on. If you'd rather not add a framework dependency at all, the hand-rolled version is genuinely fine for a first build, a `while` loop with an explicit revision counter and an if/else routing the critic's verdict; just know you're trading a dependency for hand-maintained control flow, and it's worth knowing that's the trade you're making, not backing into it by accident.

## Architecture

```
topic --> [Planner] --> sub-questions
sub-questions --> [Researcher] --(Tavily search, per sub-question)--> raw findings + sources
raw findings --> [Verifier] --> confirmed findings (unsupported claims dropped/flagged)
confirmed findings --> [Writer] --> draft report
draft report --> [Critic] --pass--> final report
                       \--fail--> back to Writer (or Researcher, if the gap is factual) [max 2 rounds]
```

Every arrow that returns findings also carries the source URLs forward with it, all the way to the writer, because a report whose citations were dropped somewhere in the pipeline is exactly the failure this whole design exists to prevent.

## Stage 1: the planner

```
Persona: You are a research editor breaking a broad topic into a
concrete, answerable research plan, not writing the research yourself.

Context: I'm building a multi-agent research system. The first agent,
the planner, takes a topic string and turns it into 3-5 specific,
independently-answerable sub-questions that together would cover a
genuinely useful report on the topic. A vague sub-question like "recent
news" is not acceptable; each one needs to be something a web search
could concretely answer.

Instruction: Write a plan_research(topic: str) function that calls the LLM
with a prompt instructing it to output 3-5 specific sub-questions as a
JSON list, given the topic. Validate the response is actually a JSON
list of non-empty strings before returning it; retry once with an
explicit "return valid JSON only" instruction if parsing fails.

Format: One file, research_system.py, plus requirements.txt (this
stage needs your LLM SDK of choice only).
```

Run it on a real topic, something with substance, not "AI," and check the sub-questions by eye: are they specific enough that you could hand each one to a human intern and know exactly what to go find?

## Stage 2: the researcher

```
Persona: You are building the agent that actually goes and finds
information, not one that writes from memory.

Context: research_system.py has plan_research producing sub-questions.
Here is that code: [paste it]. I'm using the Tavily search API
(pip install tavily-python) to get real, current web results for each
sub-question.

Instruction: Write a research_subquestion(question: str) function that calls
the Tavily API with the sub-question, and returns a structured list of
findings, each one a dict with a claim (a specific, extracted fact,
not the whole search result blob), and the exact source URL and title
it came from. Then write research_all(sub_questions: list) that runs
this for every sub-question and returns the combined findings list.

Format: Extend research_system.py. Require a TAVILY_API_KEY
environment variable; fail loudly with a clear message if it's unset,
don't silently return empty results.
```

Look at the actual findings list before moving on. Every single claim needs a real, checkable URL attached; if any don't, that's a bug in this stage, not something to paper over later.

## Stage 3: the verifier

```
Persona: You are a fact-checker whose only job is confirming a claim
is actually supported by its cited source, not improving the writing.

Context: research_all() returns findings, each a claim plus a source
URL and title. Here is that code: [paste it]. Some claims will be
accurate paraphrases of the source; some, because the researcher agent
is itself an LLM call, may overstate or misread what the source
actually said. I need those caught before anything gets written.

Instruction: Write a verify_findings(findings: list) function that, for each
finding, sends the claim and the source's title/URL back to the LLM
with an instruction to state whether the claim is clearly supported,
clearly unsupported, or the source needs to actually be re-fetched to
tell (in which case, fetch the URL's text content and re-check). Drop
any finding rated unsupported; keep the rest, tagged as verified.

Format: Extend research_system.py. Print a one-line summary at the end
of this stage: how many findings went in, how many survived
verification, so a silent quality problem doesn't hide from you.
```

Run this against Stage 2's real output and actually read what got dropped. If nothing ever gets dropped, that's suspicious, not reassuring; it usually means the verifier prompt is too lenient.

## Stage 4: the writer

```
Persona: You are a research writer producing a coherent report from
already-verified findings, not doing any research or fact-checking of
your own.

Context: verify_findings() returns a list of confirmed claims with
sources. Here is that code: [paste it]. I need a report assembled
strictly from these, with inline citations, not from general
knowledge the model might have about the topic.

Instruction: Write a write_report(topic: str, confirmed_findings: list,
target_length_words: int) function. The prompt must instruct the model
to use only the provided findings, cite the source URL inline after
each claim it uses, and explicitly flag in the output if the provided
findings are too thin to responsibly hit the target length, rather
than padding with unsupported generalizations to hit a word count.

Format: Extend research_system.py. Return the draft as a string plus
the word count actually achieved.
```

## Stage 5: the critic, and the revision loop

```
Persona: You are an editor reviewing a draft against the original
research brief, empowered to reject it, not just suggest polish.

Context: write_report() produces a draft. Here is the full pipeline so
far: [paste it]. I need a critic step that checks the draft against
the original sub-questions (does it actually answer all of them), the
confirmed findings (is every claim in the draft traceable to one), and
general coherence, and either passes it or sends it back with specific
required changes.

Instruction: Write a critique_report(topic, sub_questions, confirmed_findings,
draft) function returning a verdict (pass/fail) and, on fail, a list
of specific required changes. Then write run_pipeline(topic) that
chains all five stages, and on a fail verdict, re-runs write_report
with the critique appended to its context, capped at 2 revision
rounds, after which it returns the best available draft with a visible
"unresolved critique" note rather than looping forever.

Format: Extend research_system.py with the full run_pipeline(topic)
entry point. Add a CLI: python research_system.py "topic here".
```

## What verified actually looks like

Run the full pipeline on three different topics: one where good, current sources genuinely exist (should produce a clean, well-cited report), one deliberately narrow or obscure topic where sources are thin (the writer should flag the thinness rather than pad, and you should be able to see that flag in the output), and one where you can independently verify a couple of the report's specific claims yourself against the cited URLs (they should actually hold up). If the critic never once rejects a draft across all three runs, tighten its prompt; a critic that always passes on the first try isn't doing the job the whole pipeline exists to justify.
