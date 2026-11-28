# Appendix E Template Repos

Appendix E ("The Utility Belt") walks through six real, non-code scenarios where the exact same four-piece harness this book teaches for software, a rule file, a memory, a record of current state, and a repeatable procedure, solved a real knowledge-work problem instead. Each folder here is a minimal, copyable starting point for one of those scenarios, inspired directly by Dan's own repositories but stripped down to the reusable pattern rather than any one project's specific, private implementation.

None of these are finished products. They're scaffolds: a rule file already asking the right questions for that domain, a memory or catalogue template with real column headers instead of placeholder text, and a guide file explaining what to fill in and why. Clone the one that matches your own problem, rename it, and start filling in your own specifics, the same way you'd fork a starter template for a web app rather than writing `package.json` from scratch.

| Folder | Matches Appendix E's | What it's for |
|---|---|---|
| `deck-generation-pipeline/` | "Decks that don't drift" | Turning markdown notes into a branded slide deck (or any templated document) without an AI agent quietly breaking your template |
| `personal-writing-second-brain/` | "A second brain for your own writing" | Keeping a blog, newsletter, or any recurring public-writing practice from losing track of what you've already said and where it's gone |
| `long-manuscript-harness/` | "Your own personal writing assistant" | Writing something book-length, across many sessions, without drifting in voice or re-litigating settled decisions |
| `literature-review-catalogue/` | "Powerboosting your academic research" | Managing a real literature review, hundreds or thousands of sources, without losing track of what's actually been read versus skimmed |
| `content-ops-pipeline/` | "An honest, unfinished thing" | A staged, honestly-tracked architecture for a multi-platform content pipeline, useful even (especially) before it's fully built |
| `document-catalogue-and-case-building/` | "Proving the pattern somewhere new" and "A pile of paper is just an unread codebase" | Turning an unstructured pile of documents, a legal case, a grant application, an internal investigation, into a structured, traceable catalogue before anything gets drafted |

Every folder follows the same internal shape on purpose, because that consistency is the actual lesson: a `CLAUDE.md` (rename it `AGENTS.md` or `.cursorrules` if your tool reads a different filename) stating the domain's own non-negotiables, a memory or catalogue file with real structure instead of a blank page, and a short guide file walking through how to adapt it. Appendix A has a full teaching section on how to write a rule file and a skill file from scratch if you want to build a seventh scenario of your own.
