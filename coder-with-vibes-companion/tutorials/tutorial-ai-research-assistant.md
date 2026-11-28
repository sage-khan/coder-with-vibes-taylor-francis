# Tutorial: Build an AI Research Assistant

I've lost entire afternoons to a single research question, not because the answer was hard to find, but because finding it meant opening thirty browser tabs, half of which turned out to be restating each other, two of which flatly contradicted the rest, and none of which I could point back to with confidence a week later when someone asked "where did you get that." This tutorial builds the tool that should exist for that exact afternoon: give it a topic, and it searches for real sources, reads each one individually instead of skimming for keywords, tells you where they actually agree and disagree, and hands you back a report where every claim traces to something real.

## Requirements

The realistic client is a consultant, analyst, or content strategist who needs a well-sourced brief on an unfamiliar topic within the hour, not a week of manual reading, and who cannot afford to hand a client a report with a single fabricated citation in it. The assistant needs to do four concrete things:

1. **Search the live web** for real, current sources on a given topic, not rely on the model's own training data, which goes stale the moment a topic is time-sensitive.
2. **Summarize each source individually**, the same discipline Appendix E's literature-review section teaches: read one source at a time and record what it actually says, rather than blending several sources into one summary before any single one has been read properly.
3. **Compare across sources explicitly**: where do they agree, where do they flatly contradict each other, and where does one source claim something none of the others even mention.
4. **Export a report with real citations**, every claim traceable to a specific fetched source, and anything the model can't trace back to an actual source gets flagged instead of asserted.

Definition of done: given a real topic, you get back a Markdown report with a summary section, a per-source breakdown, an explicit "where sources disagree" section, and a reference list where every single URL was actually fetched during this run, not invented.

## Stack

**Tavily for the search layer**, not a raw scrape-your-own-search-results approach and not relying on the model's built-in knowledge alone. Tavily is a web search API built specifically for LLM agents: it returns structured, pre-chunked content formatted for a model to reason over, rather than raw HTML a model then has to parse itself, and it's built to reduce exactly the hallucination risk this tool exists to prevent by grounding answers in live, current web content. The alternative, wiring up a general-purpose search engine's API directly and scraping the resulting pages yourself, means writing and maintaining your own HTML-parsing and content-extraction layer, a real engineering cost this tool doesn't need to carry when a purpose-built alternative already solves it.

**Python plus the Anthropic API** for the summarization, comparison, and report-writing stages, the same core stack as every other tutorial in this directory. No dedicated "agent framework" (LangChain, LlamaIndex, or similar) here, deliberately: the actual control flow, search, then summarize each result, then compare, then compile, is four sequential, well-defined steps, not an open-ended agent loop that needs a framework's planning and tool-routing machinery to manage. Reaching for a framework to orchestrate four steps you can just write directly is the same unnecessary-dependency mistake Chapter 2's YAGNI discussion warns against.

## Architecture

```
topic  -->  search_sources()  -->  list of {url, title, snippet}
                                          |
                                          v
                              fetch_and_summarize() [LLM, once per source]
                                          |
                                          v
                              compare_sources() [LLM, reads all summaries at once]
                                          |
                                          v
                              compile_report() [LLM]  -->  report.md
```

Every source gets summarized in isolation before the comparison step ever runs, the same "read individually, don't skim for keywords" discipline as the literature-review prompt in Appendix A. The comparison step is the only stage that sees every summary at once, and it's the stage that actually earns its keep: it's where the real disagreements surface, the same way Appendix E's "connections pass" on a pile of case documents is where a case actually reveals itself, not in any single document read alone.

## Stage 1: search for real sources

```
Persona: You are a Python developer building a research tool that
calls the Tavily search API.

Context: I'm building research_assistant.py. The Tavily API key is
stored in a TAVILY_API_KEY environment variable, never hardcoded.
Given a topic string, I need real, current web sources on it, not
the model's own background knowledge.

Instruction: Write a search_sources(topic, max_results=6) function using the
tavily-python client that returns a list of dicts, each with url,
title, and content (the source's pre-chunked content Tavily returns).

Format: One file, research_assistant.py, plus a requirements.txt
pinning tavily-python and anthropic.
```

Run this against a real topic first and print the raw results. Confirm every URL actually resolves in a browser before you let a model anywhere near this data; a search API returning a dead or paywalled link isn't a source, it's a promise of one.

## Stage 2: summarize each source on its own

```
Persona: You are a research analyst who reads one source at a time
and never blends two sources together in a single summary.

Context: Here is one source's content from search_sources(): [paste
one result's content field]. This is being summarized individually,
before any comparison across sources happens.

Instruction: Summarize what this specific source actually says about
[topic]. State its main claim, any numbers or dates it cites, and
its apparent stance if the topic is at all contested. Do not add
anything this source doesn't actually say.

Format: {"url": "...", "claim": "...", "key_facts": [...], "stance":
"..."}, as JSON.
```

Wire this into a `summarize_source(source, topic)` function and run it once per result from Stage 1, keeping each summary tied to its originating URL. Test it against a topic you already know something about, and check the summaries against the actual source pages yourself; a summary that states something the source doesn't say is the specific failure this whole tool exists to prevent, and it's cheaper to catch here than in the final report.

## Stage 3: find where the sources actually disagree

```
Persona: You are an editor whose entire job is catching where a set
of sources contradict each other before a report goes out with the
contradiction hidden in it.

Context: Here are all the per-source summaries from Stage 2: [paste
the full list of summary JSON objects].

Instruction: Identify three things across this full set: where multiple
sources genuinely agree (cite which ones), where two or more sources
flatly contradict each other (state the contradiction explicitly, not
just that they differ), and any claim made by only one source with no
corroboration elsewhere.

Format: {"agreements": [...], "contradictions": [...],
"uncorroborated": [...]}, each entry referencing the specific source
URLs involved.
```

This is the stage worth actually reading closely rather than trusting blindly. If it comes back with an empty contradictions list every single time regardless of topic, that's suspicious, not reassuring, the same "check the self-report against the actual ground truth" discipline this book applies everywhere else; skim two or three of the summaries yourself and see if you can spot a disagreement the model missed.

## Stage 4: compile the report, nothing unsourced

```
Situation: research_assistant.py has per-source summaries and a
cross-source comparison for the topic "[topic]." This report may go
directly to a client, so every claim in it has to be traceable to a
specific fetched source.

Cast: A careful research writer who would rather flag a gap than
paper over it with a confident-sounding but unsupported sentence.

Rules: Every factual claim in the report must cite a specific source
URL from this run. Do not restate anything from the model's own
background knowledge as if it came from a fetched source. If the
comparison step found a genuine disagreement, the report must surface
it explicitly, not average it into a single smoothed-over statement.

Input: The full list of per-source summaries and the Stage 3
comparison object.

Product: A Markdown report: a short overview, a "Where sources agree"
section, a "Where sources disagree" section naming the specific
sources on each side, and a References section listing every URL
actually used.

Test: Before returning the report, check every sentence in it against
the input data. If a sentence can't be traced to a specific summary
or the comparison object, cut it or flag it as [UNSOURCED] rather
than let it stand unmarked.
```

Wire this into a `compile_report()` function that writes the model's output straight to `report.md`.

## What verified actually looks like

Run the full pipeline against three genuinely different kinds of topic: something well-established and mostly uncontested, something actively debated where you already know real experts disagree, and something narrow and recent enough that only a handful of sources exist. For the contested topic, confirm the "Where sources disagree" section actually names a real disagreement, not a manufactured one. For the narrow topic, confirm the tool doesn't pad out six sources when only two genuinely exist, an honest three-source report beats a padded six-source one with three near-duplicates. Then, the check that actually matters most: open every single URL in the References section and confirm each one is real and actually says what the report claims it says. A research assistant that fabricates even one citation isn't a shortcut, it's a liability wearing a research tool's clothing.
