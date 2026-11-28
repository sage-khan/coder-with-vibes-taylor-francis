# Personal Writing Second Brain (template)

Matches Appendix E's "A second brain for your own writing." The problem this solves: keeping a public writing practice, a blog, a newsletter, a recurring column, from degenerating into a folder of files named `final_v2_ACTUALFINAL.md` with no real memory of what's already been said or where it's actually gone.

## How to use this template

1. Fill in `CLAUDE.md` with your own voice rules: what you never do (a banned-phrase list, a formatting rule you always follow), and a short, honest description of what your writing actually sounds like.
2. Every piece gets its own folder under `posts/`, one canonical long-form version written first, then real, purpose-built adaptations for each platform it also goes out on, never a copy-paste.
3. `INDEX.csv` tracks every post's actual status. `TOPICS.csv` rolls that up by subject, so "have I already said this" is a lookup, not a guess.
4. Commit every draft. A publish only counts as real once the source, the platform-specific export, and the live link are all recorded in `INDEX.csv`.

## Files

- `CLAUDE.md`: voice and identity rule file.
- `INDEX.csv`: one row per post: title, status (drafted/published/where), date, live link.
- `TOPICS.csv`: one row per subject you write about, with pointers to every post that touches it, so you can check what you've already argued before repeating yourself.
- `posts/`: one folder per piece, canonical version plus platform adaptations.
- `skills/`: on-demand instructions for occasional tasks (cataloguing a new source, stripping AI writing tics from a draft, generating a cover-art prompt), loaded only when that specific task comes up, not every session.
