# Literature Review Catalogue (template)

Matches Appendix E's "Powerboosting your academic research." The problem this solves: the real bottleneck in a serious literature review is never finding papers, it's losing track of which ones you've genuinely read versus skimmed, which ones actually matter to your argument, and which claims you've actually verified against the source rather than half-remembered.

## How to use this template

1. Every source gets exactly one row in `catalogue-academic.csv` (peer-reviewed papers, standard references) or `catalogue-other.csv` (blog posts, vendor documentation, anything with a real named author but not peer-reviewed). Keep these two lists separate on purpose, so a well-written blog post never gets miscited later as if it were peer-reviewed.
2. `CLAUDE.md` states the update discipline: catalogue only what's genuinely new since the last recorded update date, verified against file timestamps, not taken on faith.
3. The non-negotiable rule: a source that can't be retrieved (paywalled, no archived copy) gets logged as unretrievable in the catalogue and handed back to a human, never quietly replaced with something that sounds close enough.

## Files

- `CLAUDE.md`: the catalogue-discipline rule file.
- `catalogue-academic.csv`: one row per peer-reviewed or standard-reference source.
- `catalogue-other.csv`: one row per non-peer-reviewed but real, accountable source.
- `catalogue-info.md`: a short index of what topics/folders the catalogue currently covers, so a fresh session knows what's already been surveyed before searching for something new.
