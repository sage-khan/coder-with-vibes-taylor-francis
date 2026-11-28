# Tutorial: Build an AI Browser Extension

**Goal:** a Chrome extension that summarizes the page you're on, rewrites text you've selected, translates it, or pulls structured data out of it, all from a right-click menu, without leaving the tab.

**Definition of done:** you can install the unpacked extension, right-click on a real, messy article page, choose Summarize Page, and get back an accurate summary in an overlay on the page itself within a few seconds. You've also tested it against a page with a strict Content Security Policy and confirmed it fails visibly and gracefully instead of just doing nothing.

## Requirements

The realistic user here is someone who spends the day moving between dozens of pages, a researcher, a salesperson doing account research, a content marketer scanning competitor sites, who wants a handful of AI actions available everywhere without switching to a separate chat tab and copy-pasting text back and forth. It needs to work on real pages, not clean demo pages: sites with ads, cookie banners, and inconsistent HTML. It needs to be fast enough to feel like a page feature, not a five-second wait. And it needs to send only the text actually needed for the action, not the entire page's raw HTML, both for cost and because raw HTML is full of navigation and ad noise that degrades the result.

## Stack

Chrome Extension, Manifest V3, plain JavaScript. Three pieces: a content script (runs inside the page, has DOM access), a background service worker (the only place the Anthropic API actually gets called from, since a content script's requests are visible to the page it's injected into and you don't want an API key anywhere near page-context JavaScript), and a small popup for direct actions. For pulling clean article text out of a messy page, use Mozilla's Readability library, the same extraction engine behind Firefox's own Reader View, rather than grabbing `document.body.innerText` and hoping for the best. The difference matters in practice: raw `innerText` drags in nav menus, cookie banners, and related-article widgets, which both wastes tokens and pollutes the summary with junk the reader never asked about. Readability's whole job is separating the actual article from that surrounding noise, and it's a known, maintained library rather than something worth re-implementing by hand.

## Architecture

The content script listens for a right-click (via the extension's context menu API) and, depending on the chosen action, either grabs the current text selection directly or runs Readability against the full page to get clean article text. It sends that text plus the requested action to the background service worker via Chrome's message-passing API. The service worker builds the right prompt for that specific action and calls the Anthropic API. The result comes back to the content script, which injects a small, dismissible overlay into the page to show it. Nothing here holds any state between actions; every request is independent, which keeps the failure modes simple; a request that fails just shows an error in the overlay instead of leaving something half-updated.

## Stage 1: scaffold the extension and prove message passing works

```
Persona: You are a JavaScript developer building a Chrome Extension,
Manifest V3.

Context: I'm building a browser extension with three pieces: a content
script, a background service worker, and a popup. Before any AI is
involved, I need to prove the plumbing works.

Instruction: Write manifest.json (Manifest V3, permissions: activeTab,
contextMenus, scripting), a content script that listens for a message
from the background worker and shows a simple alert with whatever text
it receives, and a background service worker that, on extension icon
click, sends the message "hello from background" to the active tab's
content script.

Format: manifest.json, content.js, background.js, in a single
extension/ directory.
```

Load it as an unpacked extension in `chrome://extensions`, click the icon on a real page, and confirm the alert actually fires. Don't move on until this trivial round trip works; every later stage builds on this exact message-passing path.

## Stage 2: add the context menu and Readability-based extraction

```
Persona: You are a JavaScript developer adding page-content extraction
to an existing Chrome extension.

Context: The extension can already pass messages between the
background worker and a content script. Here is the current code:
[paste it]. I need four context-menu actions: Summarize Page, Rewrite
Selection, Translate Selection, Extract Data. Page-level actions need
clean article text, not raw innerText; selection-level actions need
exactly the highlighted text.

Instruction: Register the four context-menu items (contextMenus API,
conditioned so selection-only actions only appear when text is
actually selected). Bundle Mozilla's Readability library into the
content script and use it for the page-level actions; use
window.getSelection() for the selection-level ones. On a menu click,
send the extracted text and the chosen action to the background
worker.

Format: Updated manifest.json, content.js, background.js.
```

Test each menu item on a real, cluttered page before adding any AI. Confirm Summarize Page's extracted text is actually the article, not the cookie banner and the newsletter signup box that happen to load above it.

## Stage 3: wire each action to the Anthropic API

```
Persona: You are a JavaScript developer wiring an LLM call into a
Chrome extension's background service worker.

Context: The background worker now receives (text, action) pairs from
the content script. I need four distinct prompts, one per action, each
following the SCRIPT shape from Appendix A: Situation, Cast, Rules,
Input, Product, Test.

Instruction: For each of the four actions, build a prompt with these Rules
specifically: Translate must state which language it detected the
source as, and must say so explicitly rather than guessing silently if
it's not confident; Extract Data must return null for any field it
can't actually find rather than inventing a plausible-looking value;
Summarize must not include anything not actually present in the
extracted text. Call the Anthropic API from the background worker
(never the content script) and send the result back to the content
script.

Format: Updated background.js with four distinct prompt-building
functions, one per action.
```

## Stage 4: show the result on the page, and handle real failure

```
Persona: You are a JavaScript developer finishing the display and
error-handling layer of a Chrome extension.

Context: The background worker returns either a real result or an
error (API down, rate limited, or the page's Content Security Policy
blocked script injection entirely). Here is the current code: [paste
it].

Instruction: Build a small, dismissible overlay injected into the page
showing the result, or a clear, visible error message if the call
failed or injection itself was blocked. Add a length guard: if the
extracted page text exceeds roughly 15,000 characters, truncate it and
show "page truncated, results may be partial" in the overlay rather
than silently sending a partial page and pretending the summary covers
everything.

Format: Updated content.js and background.js.
```

## What verified actually looks like

Test on three real pages. A long, real news article: confirm the summary is accurate against what you'd get reading it yourself, and doesn't hallucinate a detail that isn't there. A page with a strict Content Security Policy (several banking and government sites block script injection outright): confirm you get a visible, honest failure message instead of the extension silently doing nothing, which is the worse failure mode because it looks like it's still thinking. A non-English page: confirm the translation stage actually names the source language it detected rather than translating with false confidence. A reviewer clicking "Extract Data" on a page with no structured data present should get an honest empty result, not an invented one.
