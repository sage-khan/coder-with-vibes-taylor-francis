# Tutorial: Build an SEO Optimization Assistant

Every "AI SEO tool" demo I've seen makes the same mistake: it asks the model for keyword ideas and search volumes in the same breath, and the model, having no actual access to search data, just makes numbers up that sound plausible. This tutorial builds the version that doesn't do that. The model's job here is judgment, what to prioritize and why, in plain language a business owner can act on. The numbers underneath that judgment come from a real data source, every time, never from the model's own head.

## Requirements

The realistic client is a small agency or a solo consultant handling SEO for a handful of local-business clients, without the budget for an enterprise tool like Ahrefs or SEMrush (both run into the hundreds of USD a month). The tool needs to:

- Pull a client's actual page content (title, meta description, header structure, body text) directly from a live URL, not from a description of the page someone typed in.
- Fetch real keyword search-volume and competition data for a candidate keyword list, never inventing a volume number itself.
- Compare the page's current on-page SEO against that real keyword data and produce specific, prioritized recommendations, not a generic "add more keywords" note.
- Generate a content brief for a *new* page targeting a specific keyword gap, structured enough that a writer could work from it directly.
- Clearly separate what it found (deterministic, checkable facts about the page) from what it recommends (judgment), so a client can verify the first half themselves.

## Stack

Python, an LLM API for the judgment and writing work, `httpx` plus `BeautifulSoup` for pulling and parsing the live page (no headless browser needed for this, most pages' SEO-relevant HTML is present in the initial response, not rendered client-side afterward). For real keyword data, the DataForSEO API is the right call over trying to scrape Google's own search results directly, scraping search results yourself is fragile, against Google's terms, and breaks constantly; DataForSEO is a paid but genuinely affordable API built specifically to serve exactly this kind of search-volume and SERP data programmatically. The alternative, Google's own Keyword Planner via the Ads API, exists but requires an active Google Ads account and a more involved OAuth setup, worth it if you're already running ads for the client, overkill if you're not.

## Architecture

A `fetch_page` step pulls and parses the live URL into structured fields (title, meta description, H1/H2 text, word count, existing internal links). A separate `fetch_keyword_data` step takes a candidate keyword list and returns real search volume and competition scores from DataForSEO, cached locally so you're not re-paying for the same lookup twice in one session. Only once both of those deterministic steps have run does the LLM see anything, and what it sees is the real page content plus the real keyword numbers side by side, its job is entirely to reason over data that's already been verified, never to supply the data itself.

## Stage 1: pull and parse the live page

```
Persona: You are a Python developer building an SEO analysis CLI tool.

Context: I'm building seoassist.py. The first piece is pulling a live
URL and extracting its SEO-relevant structure: title tag, meta
description, every H1 and H2 in order, total word count of the visible
body text, and a list of internal links (same-domain hrefs).

Instruction: Write a fetch_page(url) function using httpx and BeautifulSoup
that returns this as a structured dict. Handle a missing title or meta
description as None, not a crash.

Format: One file, seoassist.py, plus a requirements.txt (httpx,
beautifulsoup4).
```

Run it against a real client page first. Print the result and confirm every field actually matches what you see when you view the page's source yourself.

## Stage 2: real keyword data, never invented

```
Persona: You are a Python developer integrating a real third-party
keyword-data API, not simulating one.

Context: seoassist.py can already parse a page. Here is that code:
[paste it]. Now I need real search volume and competition data for a
list of candidate keywords, from the DataForSEO API (I have an
account and API credentials).

Instruction: Write a fetch_keyword_data(keywords: list[str]) function that
calls DataForSEO's keyword data endpoint and returns, per keyword, the
real monthly search volume and a competition score. Cache results to a
local JSON file keyed by keyword, so a repeated lookup in the same
project doesn't re-spend API credits.

Format: Extend seoassist.py with the new function and the cache file
handling.
```

Run this against five or six real keywords relevant to the client's actual business, and sanity-check the returned volumes against what you'd intuitively expect, a wildly implausible number usually means a malformed API call, not a surprising insight.

## Stage 3: the actual recommendations

```
Persona: An SEO consultant reviewing a client's page against real
keyword opportunity data, giving specific, actionable advice, not
generic checklist items.

Context: Here is the parsed page structure: [fetch_page output]. Here
is real search volume and competition data for keywords relevant to
this page's topic: [fetch_keyword_data output]. Only use the numbers
provided; never state a search volume or competition figure that
isn't in this data.

Instruction: Identify which high-volume, lower-competition keywords from the
data are genuinely relevant to this page's actual topic and currently
missing (or underused) in the title, meta description, and headers.
Recommend specific replacement text for the title tag and meta
description (respecting real length limits, roughly 60 characters for
title, 155 for meta description), and specific header additions.

Format: A short "what's working" note, then a numbered list of
recommendations, each one naming the exact current text, the proposed
replacement, and the specific keyword data justifying the change.
```

Wire this into `seoassist.py` as `analyze_page(url)`, chaining all three stages. Run it end to end against a real client page.

## Stage 4: a content brief for a genuine gap

```
Context: Here is the keyword data already fetched: [data]. Here is the
list of pages that already exist on this client's site: [list of URLs
and titles].

Instruction: Identify one real keyword opportunity from the data that no
existing page currently targets. Produce a content brief for a new
page: a working title, a target word count, the 3-5 subheadings it
should cover and why, and the primary and two secondary keywords to
work in naturally.

Format: A structured brief a freelance writer could work from without
any further back-and-forth.
```

## What verified actually looks like

Run `analyze_page` against a real client URL and confirm every keyword volume number in the output actually traces back to a `fetch_keyword_data` call, not the model's own estimate, spot-check by searching that exact number in your cached JSON file. Feed it a page that's already well-optimized and confirm it says so honestly rather than manufacturing recommendations to look useful. Generate a content brief and confirm the target keyword genuinely doesn't already have a page competing for it on the client's own site.
