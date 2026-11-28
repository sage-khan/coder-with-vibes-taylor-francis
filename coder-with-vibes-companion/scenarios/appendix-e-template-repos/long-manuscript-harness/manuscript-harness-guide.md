# Long Manuscript Harness (template)

Matches Appendix E's "Your own personal writing assistant," the pattern this book you're reading was itself written under. The problem this solves: a book-length, multi-session manuscript needs every fresh sitting, yours or an AI assistant's, to pick up exactly where things left off, without drifting in voice, re-arguing settled decisions, or letting an unsourced claim slip through into something that becomes uncorrectable once it's printed.

## How to use this template

1. `CLAUDE.md` holds your concrete, checkable voice rules and structural conventions, the same category of rule this book's own `CLAUDE.md` uses (dash rules, citation-tier policy, heading conventions).
2. `SESSIONS.md` is a dated, append-only log: what was asked, what actually changed, what's still open. Read it first every time you resume work; write an entry before ending any session, especially before a risky or large edit.
3. `references/bibliography.md` and a source catalogue (see the `literature-review-catalogue` template for the catalogue's own shape) grow alongside the manuscript, never written in one pass at the end.
4. Run an independent verification pass on any attributed fact or quote before it ships, a different session or agent re-checking the claim against its original source rather than trusting the first draft.

## Files

- `CLAUDE.md`: voice, structure, and citation rules.
- `SESSIONS.md`: the dated session log. Newest entry at the top.
- `references/bibliography.md`: grows as real citations accumulate; never write more into this file than a clean, verified entry.
- `MEMORY.md`: durable facts and decisions worth carrying across sessions that don't belong in the rule file itself (a naming decision, a structural choice already settled and not up for re-litigation).
