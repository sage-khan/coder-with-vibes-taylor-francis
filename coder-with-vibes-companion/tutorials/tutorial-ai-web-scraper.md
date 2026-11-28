# Tutorial: Build an AI Web Scraper

Most scraping tutorials stop at "here's how to pull the HTML down," which is the easy ten percent of the actual job. The real work, the part clients actually pay for, is turning a pile of inconsistent, half-broken pages into something structured and readable. This tutorial builds the whole pipeline: fetch, clean, summarize, export, aimed at a real use case, tracking competitor pricing pages, rather than a toy example.

## Requirements

The client is someone who needs to monitor a set of web pages that change periodically, competitor pricing pages, industry news, a supplier's stock listing, and get a clean, structured digest rather than having to visit each page by hand. Concretely:

1. **Fetch a list of URLs reliably**, including pages that render content with JavaScript, not just static HTML, since a meaningful share of real target sites won't work with a plain HTTP request.
2. **Extract the actual content**, not the navigation bar, ads, and cookie banners, from each page.
3. **Summarize what changed or what matters**, in plain language, not just dump raw scraped text back at the user.
4. **Export a clean digest** (JSON and a human-readable Markdown report) on a schedule, so this can run unattended.
5. **Respect the sites being scraped**: check `robots.txt`, rate-limit requests, and identify the scraper honestly in its user agent, because a tool that gets a client's IP blocked or crosses into legally gray territory isn't a deliverable, it's a liability.

Definition of done: given five real, publicly accessible URLs (a mix of static pages and at least one JavaScript-rendered page), you can run the pipeline end to end and get back a Markdown digest that accurately reflects each page's actual current content, with no boilerplate noise, and a JSON file suitable for feeding into a diff against tomorrow's run.

## Stack

**`httpx` plus `trafilatura` for static pages, Playwright only for pages that actually need it.** This is a deliberate two-tier approach rather than reaching for a full browser automation tool on every request. `httpx` is a fast, modern HTTP client; `trafilatura` is a purpose-built content-extraction library that's specifically good at stripping navigation, ads, and boilerplate from a raw HTML page, genuinely better at this one job than writing your own BeautifulSoup selectors page by page, because it was built and tuned against thousands of real-world page layouts rather than the handful you happen to be testing against. Playwright, a real headless browser, only gets used for the subset of URLs that fail a quick static-content check (an empty or near-empty body after `trafilatura` runs, a strong signal the real content is JavaScript-rendered), because spinning up a browser for every single request is ten to twenty times slower and heavier than it needs to be for pages that don't require it.

**`robotexclusionrulesparser` for `robots.txt` compliance**, checked before every fetch, not as an afterthought. This isn't optional polish. Scraping a page a site has explicitly disallowed in its `robots.txt` is the kind of thing that turns a legitimate monitoring tool into a legal and reputational problem for whoever's running it.

## Architecture

```
url_list.txt --> check_robots_txt() --> [allowed URLs only]
                                              |
                                              v
                                   fetch_static(url) via httpx
                                              |
                                    content thin/empty? ---- yes ---> fetch_rendered(url) via Playwright
                                              | no                              |
                                              v                                 v
                                        extract_content() [trafilatura]  <------
                                              |
                                              v
                                  summarize_page() [LLM] --> digest entry
                                              |
                                              v
                              digest.json + digest.md (Markdown report)
```

## Stage 1: fetch and check robots.txt first

```
Persona: You are a Python developer building an ethical, well-behaved
web scraping tool.

Context: I'm building scraper.py. Before fetching anything, every URL
needs a robots.txt check for the tool's own user agent string, and
every fetch needs to be rate-limited (no more than one request per
domain per 2 seconds) and identify itself honestly with a real user
agent string, not one pretending to be a browser.

Instruction: Write is_allowed(url, user_agent) using robotexclusionrulesparser
against the site's robots.txt, and fetch_static(url) using httpx with
a real, descriptive User-Agent header, a rate limiter keyed by domain,
and a 10-second timeout. fetch_static should return the raw HTML or
None on failure, never raise an unhandled exception for a single bad
URL in a larger batch.

Format: One file, scraper.py, plus requirements.txt (httpx,
trafilatura, robotexclusionrulesparser, playwright).
```

Run this against a handful of real, permissive URLs first and confirm you're actually seeing rate-limited, identified requests, check the site's own access logs if you have them, or at minimum confirm the delay is real by timing the run.

## Stage 2: extract real content, detect when static fetching isn't enough

```
Persona: You are a Python developer building the content-extraction
layer of a scraping tool.

Context: fetch_static(url) returns raw HTML or None. Now I need actual
readable content out of that HTML, and a reliable way to detect when
a page's real content is JavaScript-rendered and the static fetch
returned mostly empty boilerplate.

Instruction: Write extract_content(html) using trafilatura to pull the main
readable text (title, body text, and publish date if trafilatura can
find one). Then write needs_rendering(extracted_content) that returns
True if the extracted text is suspiciously short (under 200 characters)
relative to the raw HTML's length, a strong signal the real content
never made it into the static response.

Format: Extend scraper.py with both functions.
```

## Stage 3: fall back to a real browser only when needed

```
Persona: You are a Python developer adding a headless-browser fallback
for JavaScript-rendered pages.

Context: needs_rendering() flags pages where the static fetch clearly
missed the real content. For those specifically, I need an actual
rendered fetch.

Instruction: Write fetch_rendered(url) using Playwright's async API: launch a
headless Chromium browser, navigate to the URL, wait for network
activity to settle (networkidle), and return the fully rendered HTML.
Wire this into the main pipeline so it only runs for URLs that
needs_rendering() flagged, not every URL by default.

Format: Extend scraper.py. Add a note in a code comment explaining why
this fallback is conditional rather than the default path, cost and
speed, so a future maintainer doesn't "simplify" it into always using
Playwright.
```

Test this specifically against one page you know is JavaScript-heavy (a single-page app product listing is a good real example) and confirm the static path correctly flags it and the Playwright fallback correctly recovers real content where the static fetch got nothing useful.

## Stage 4: summarize and export the digest

```
Persona: You are an analyst producing a daily digest of monitored web
pages for someone who won't read the raw pages themselves.

Context: Here is the extracted content for one page, its URL, and the
date it was fetched.

Instruction: Summarize what this page currently says in three to five
sentences, focused on anything that reads like it changed recently or
matters for competitive monitoring (a price, a new feature, a stock
status), not a generic restatement of the whole page.

Format: {"url": ..., "fetched_at": ..., "summary": ...} as one JSON
object per page.
```

Collect every page's entry into `digest.json`, and separately render a `digest.md` file, one section per URL, readable without opening the JSON at all. Schedule the whole pipeline with cron (Chapter 7's own territory) for unattended daily runs, and keep yesterday's `digest.json` around specifically so a future version of this tool can diff today's summary against yesterday's and flag only what actually changed, rather than re-summarizing unchanged pages every single day.

## What verified actually looks like

Run the full pipeline against five real URLs: at least three ordinary static pages, one page you've confirmed is JavaScript-rendered, and one URL that's disallowed in its own `robots.txt` (test this against a real site's actual robots.txt, most have at least one disallowed path). Confirm the digest correctly covers the four allowed pages with accurate, specific summaries (not generic boilerplate), confirm the JavaScript-rendered page's content is real and not empty, and confirm the disallowed URL was skipped entirely and logged as skipped, not silently fetched anyway. A scraper that ignores robots.txt under the hood while claiming to respect it in its own code comments isn't a passing test, it's a bug that happens to still produce output.
