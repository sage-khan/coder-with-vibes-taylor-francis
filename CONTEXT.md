# Repository context

Current-state snapshot of this repository: what exists, what's genuinely done, and what's genuinely still open. This file is for whoever is picking up work here next (Dan, Ayesha, an editor, or an AI assistant), not for the reader of the finished book. It gets overwritten in place as facts change; history of *how* we got here lives in `CHANGELOG.md`, and a much more granular working log lives in `.claude/SESSIONS.md`.

Last verified against the tree: 2026-08-07.

## What this repository is

The working repository for *Coder with Vibes, Not a Vibe Coder: How to Do *Your* Work Using AI Without Outsourcing Your Mind and Soul*, by Dan "Sage" Khan, Rahim Ali, and Syeda Ayesha Zeeshan; Rahim Ali in memoriam. Contracted to Taylor & Francis under the working title *Coder With Vibes: How to Work With AI Without Outsourcing Your Brain and Soul* (ISBN 9781041256229; eBook 9781003747574, Auerbach Publications imprint, eBook published 24 March 2027, book page https://www.taylorfrancis.com/books/mono/10.1201/9781003747574/coder-vibes-dan-sage-khan-rahim-ali-syeda-ayesha-zeeshan); see "Title" below for how the two names relate.

## Manuscript status

The live draft is `manuscript/First-draft-aug-2026/`. The older 20-chapter scaffold under `manuscript/OLD/` is reference only.

- **Structure**: 5 parts, 32 chapters, front matter (dedication, preface, how to use this book), an afterword, 6 appendices (A through F), and back matter (about the authors, bibliography, index). See `Concept drafts/Coder With Vibes - Revised Master Outline (2026).md` for the full outline with chapter-by-chapter rationale.
- **Prose completion**: everything above is full draft prose, not scaffolds or bullet outlines.
- **Word count**: roughly 128,000 words as compiled. Main text (front matter, the 5 parts and their 32 chapters, afterword) is about 104,100; appendices A through F about 17,600; back matter about 6,400. Contract target is 100,000 words, so the draft runs about 28 percent over as delivered, or about 4 percent over counting main text alone. The contract has stated flexibility on both word count and the 31 August 2026 due date; raising the ceiling with the commissioning editor is an open conversation, and the appendices are the obvious lever if it can't move.
- **Citations**: every chapter carrying an externally-attributed claim, quote, or statistic has a numbered NOTES section at its end, cross-referenced in `references/bibliography.md` (218 entries) and, for academic sources, `references/literature-catalogue-academic.csv`. All previously flagged unverified claims were checked against primary sources on 2026-08-07.
- **Figures**: 25 images embedded, all rendered and present: 17 technical draw.io diagrams (source and PNG under `manuscript/First-draft-aug-2026/figures/`) and 8 illustrative openers (5 part openers plus Ch.8, Ch.13, Ch.30).
- **Index**: `references/index.md`, 174 terms generated against the compiled PDF with word-boundary matching. Page numbers are for this build only and need regenerating once T&F typesets.

### Compiled output

`tools/docx-build/` builds the whole book to a single docx (`assemble.py` -> `style_reference.py` -> pandoc to `book-draft.docx` -> `postprocess.py` -> `book-final.docx`); see `tools/docx-build/docx-build-guide.md`. The current build is 395 pages, 46 tables, 25 embedded images. Identical copies live in `exports/`, `~/Downloads/`, and `~/Downloads/Submission/` (which also holds the permissions schedule docx and a flattened `Figures/` export).

Editing `manuscript/` without rebuilding leaves the delivered docx stale. That has already cost one review round-trip; the rebuild is not optional.

### Open items

- **The companion repository has no public URL yet.** The book points readers at it in ten places. T&F supplies the permanent link; when it arrives it goes into Appendix C and How to Use This Book, and the five directory references become usable.
- **Permissions clearance** is T&F's process. `references/permissions-schedule.md` is compiled and current, and exported to docx. The Bon Jovi lyric in Chapter 3 is the likeliest refusal and cuts cleanly.
- **Source archiving backlog**: roughly 150 NOTES entries predate the download-at-citation-time rule and have no local copy, and the same set is missing accessed dates in `references/bibliography.md`. Both jobs mean opening each source anyway, so they're one pass. Tracked in `tasks.md`.
- **Chapter 30** was written to carry a personal anecdote about Rahim Ali's teaching career. The chapter reads complete without it; the anecdote is Dan's to supply, not something to invent.
- **Appendix F's legal case study** hasn't had a legal-domain reviewer. It's sound as a demonstration of the AI-workflow pattern, but that isn't subject-matter sign-off.

## Companion repository status

`coder-with-vibes-companion/` (repo root, sibling of `manuscript/`) is complete: 294 files, roughly 103,500 words of markdown. It holds a 19-prompt library, 5 security checklists with worked before-and-after examples, rule-file templates, 31 practice-scenario and project-bank files, a full environment-setup walkthrough, starter and solution code for both Part IV walkthrough apps (Ch.21's React/Flask app, Ch.22's Django/Celery app) with CI, 6 executable Jupyter notebooks, per-part drill scaffolds for all 5 parts, and 65 start-to-finish tutorials covering every project idea in `references/notes/tasks-handson.md`.

Verified by execution on 2026-08-07, not by reading: all 6 notebooks run end to end, all 4 apps pass their tests and lint clean, both Django apps' migrations are in sync, and both frontends build. See `companion-guide.md` for the reader-facing tour and `getting-started-guide.md` for setup.

## Title

The current working title, used everywhere in this repository going forward, is *Coder with Vibes, Not a Vibe Coder: How to Do Your Work Using AI Without Outsourcing Your Mind and Soul*. The contract itself and the original proposal documents (`Contract/`, `Proposals/`) still carry the originally contracted title, *Coder With Vibes: How to Work With AI Without Outsourcing Your Brain and Soul*, and are left untouched; that's the version Taylor & Francis has on file, and reconciling the two is a conversation for the actual publishing relationship, not a file-rename exercise.

## Where things live

See the root `CLAUDE.md` file's "Where things live" section for the canonical map of every directory in this repository (manuscript, companion repo, outline, research/references, proposals, contract). That file is the standing source of truth for repository layout and house style; this file is the standing source of truth for *current state*.
