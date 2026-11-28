# Sources needing a manual download

Running list of citations where an automated fetch (WebFetch/WebSearch) was blocked, paywalled, or otherwise couldn't retrieve a local copy. Dan downloads these himself (a PDF, a saved page, whatever's available) and drops the file in `~/Downloads/`; whoever picks this list back up moves it into `literature/web/` (or `literature/academic/` if it turns out to be a peer-reviewed paper), logs it into the matching catalogue CSV, and removes the entry below.

Format per entry: citation, URL, chapter it's used in, why the automated fetch failed, date flagged.

## Currently needed

Nine sources for Chapter 32 ("The Long Game"), logged in `literature-catalogue-academic.csv` rows 38-46 with full metadata but no local file, since none are freely downloadable (paywalled journal archives or a purchase-only book). Flagged 2026-08-08.

- Rushkoff, D. (2010). *Program or Be Programmed: Ten Commands for a Digital Age*. OR Books. Used in: Ch 32 (creator-versus-consumer opening quote). Book, not available as a free full text.
- Fiorella, L., & Mayer, R. E. (2013). The relative benefits of learning by teaching and teaching expectancy. *Contemporary Educational Psychology, 38*(4), 281-288. Used in: Ch 32 (networking section, protege effect). Paywalled (Elsevier / ScienceDirect).
- Granovetter, M. S. (1973). The strength of weak ties. *American Journal of Sociology, 78*(6), 1360-1380. Used in: Ch 32 (networking section). Paywalled (University of Chicago Press / JSTOR).
- Topel, R. H., & Ward, M. P. (1992). Job mobility and the careers of young men. *The Quarterly Journal of Economics, 107*(2), 439-479. Used in: Ch 32 (networking section). Paywalled (Oxford/JSTOR). Note: the sage-blogs source this was originally drawn from cites two different, inconsistent DOIs for this paper (10.2307/2118407 in one place, 10.2307/2118478 in another); the manuscript's own citation deliberately omits a DOI until this is resolved against the actual paper.
- Arthur, M. B., & Rousseau, D. M., eds. (1996). *The Boundaryless Career: A New Employment Principle for a New Organizational Era*. Oxford University Press. Used in: Ch 32 (networking section). Book, not available as a free full text.
- Ohno, T. (1988). *Toyota Production System: Beyond Large-Scale Production*. Productivity Press. Used in: Ch 32 (Kanban origin). Book, not available as a free full text.
- Takeuchi, H., & Nonaka, I. (1986). The new new product development game. *Harvard Business Review, 64*(1), 137-146. Used in: Ch 32 (Scrum origin). Paywalled (HBR archive).
- Royce, W. W. (1970). Managing the development of large software systems. *Proceedings of IEEE WESCON, 26*, 1-9. Used in: Ch 32 (Waterfall, SDLC table). Old conference proceedings, not consistently available as a clean free copy; a PDF circulates but sourcing quality varies (see the HUJI mirror flagged during research).
- Boehm, B. W. (1988). A spiral model of software development and enhancement. *IEEE Computer, 21*(5), 61-72. Used in: Ch 32 (Spiral Model, SDLC table). Paywalled (IEEE Xplore).

## Resolved (kept for reference, not action items)

- Karpathy, A. (2025, February 3). Post on X coining "vibe coding," x.com/karpathy/status/1886192184808149383. Used in: Chapter 8 (the "throwaway weekend projects" scoping quote). Flagged 2026-08-08 (automated fetch only captured the `og:title` opening sentence); resolved same day when Dan supplied a full logged-in screenshot, now at `literature/web/karpathy-2025-vibe-coding-tweet-screenshot.png`. The screenshot also corrected the date: the post was timestamped 12:17 AM Feb 3, 2025, not Feb 2 as first cited from WebSearch results; the date was fixed in Chapter 8's body text, its NOTES entry, and `bibliography.md`.

