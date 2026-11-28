# Literature Catalogue, Coder with Vibes, Not a Vibe Coder

Structured the same way `project-veritas/docs/research/` does it: a CSV catalogue with a stable schema, source PDFs stored under `literature/academic/`, and this file as the human-readable index. Built by pulling every source flagged in `Research and Reading List (2026).md` and downloading what was legally retrievable.

**As of 2026-08-07, this catalogue covers peer-reviewed academic papers only.** Every other kind of cited source, news articles, blog posts, court opinions, industry/consultancy reports, standards documents, government pages, gets its own local copy under `literature/web/` and its own entry in the sibling catalogue `references/literature-catalogue-web.csv` (same schema idea, plus a URL and an Accessed Date column since most of these sources are live web pages rather than fixed-date publications). See CLAUDE.md's citation rules for the full download-and-catalogue-every-source standing rule, and `references/sources-needed.md` for any source currently blocked pending a manual download from Dan.

## Current inventory (2026-08-05)

- **Catalogue file:** `literature-catalogue-academic.csv`, 18 entries. The original 13 are downloaded and stored as PDFs; entries 14-18, added 2026-08-05 during a second research pass, are logged with full citation and verified via direct arXiv/publisher lookup (title, authors, and venue confirmed against the primary source), but the PDFs themselves have not yet been downloaded into `literature/academic/`, that's the next step for those five.
- **Source files:** `literature/academic/*.pdf`, 13 PDFs, all content-verified (opened and checked the actual first-page text matches the claimed title and authors, not just the filename). Entries 14-18 still need their PDFs pulled down the same way.
- **New in this pass (entries 14-18):** Mei et al. (2025) on context engineering (Ch.12), Sager et al. (2025) on computer-use agents (Ch.19), Kolt (2025) "Governing AI Agents" (Ch.17), Gerlich (2025) on cognitive offloading (Ch.27), and Zhou et al. (2026) on cognitive biases in LLM-assisted development (Ch.27). All five were found via a Project-Veritas-catalogue mining pass and independently re-verified by direct arXiv/journal lookup, since the Veritas catalogue's own CSV extraction had truncated author fields and unreliable arXiv IDs for several of them.
- **Schema** (matches project-veritas's evolved practice, not their original rule-file draft): `S No, Source Title, Authors, Year, Publisher/Journal, Content Summary, Methodology, Findings, Contributions, Relevance to Book`.
- **Citation rule, carried over from project-veritas's own literature-review rulefile:** never cite by `S No` in any manuscript text. `S No` is an internal catalogue index only and gets renumbered as the catalogue changes. Always cite as `<author> et al., <year>`, with DOI or arXiv ID where available.

## What's in the catalogue

All 13 are peer-reviewed papers or conference proceedings, obtained as full, legitimate open-access copies (arXiv preprints, ACM open-access proceedings, author-hosted mirrors, or a properly licensed ProQuest-sourced copy). None are paywalled placeholders or summaries-only.

By book chapter:
- **Ch. 9 / Ch. 10** (engineering discipline, security): Liu et al. 2026, Le et al. 2024
- **Ch. 12** (context engineering): Mei et al. 2025 (entry 14, new)
- **Ch. 13** (how LLMs work): Vaswani et al. 2017
- **Ch. 14** (AI tool landscape): Sergeyuk et al. 2026, Zhang et al. 2023
- **Ch. 17** (guardrails/governance): Gao, Banyongrakkul, Guan et al. 2026, Kolt 2025 (entry 16, new)
- **Ch. 18** (testing): Gao, Tahir, Liang 2025
- **Ch. 19** (AI tool landscape/trajectory): Sager et al. 2025 (entry 15, new)
- **Ch. 23** (debugging): Fang, Zhang, Zhang et al. 2025
- **Ch. 27** (the thesis chapter): Bainbridge 1983, Parasuraman & Riley 1997, Baxter et al. 2012, Gerlich 2025 (entry 17, new), Zhou et al. 2026 (entry 18, new)
- **Ch. 28** (billing/infrastructure): Baxter et al. 2012 (double-duty, its cloud-specific irony connects both chapters)

Non-academic 2026 sources cited in the manuscript but intentionally NOT in this academic CSV (industry reports, research-org studies, and news reporting, not peer-reviewed papers): METR's 2025 and 2026 productivity studies (Ch.14), CodeRabbit's defect-rate report (Ch.9, Ch.14), Sonar's developer trust survey (Ch.14), Uber's and Forrester's token-spend stories (Ch.16), Anthropic's own coding-skills research post (Ch.27), the Hugging Face breach reporting and the EU AI Act enforcement reporting (Ch.17, Ch.30). All of these are logged with full source details in `references/bibliography.md`.

## One flag worth knowing about

The Parasuraman & Riley (1997) PDF was sourced via a ProQuest-digitized mirror and carries a notice: "Reproduced with permission of the copyright owner. Further reproduction prohibited without permission." It's fine to read, cite, and quote from academically (standard fair use for a cited scholarly source), but don't redistribute the PDF file itself beyond this research archive without checking the actual licensing terms first.

## What's deliberately NOT duplicated here

- **Practitioner books** referenced in the reading list (Eric Evans's *Domain-Driven Design*, Richards & Ford's *Fundamentals of Software Architecture*): these are commercial, in-print books, not papers. Cite them properly in the manuscript; don't source pirated copies.
- **Project Veritas's own agentic-AI/coding-agent literature** (23+ hits noted in the earlier audit, covering agent architecture, memory, and context management): those already live in `project-veritas/docs/research/`, cited from there rather than duplicated into this repo. If any of those turn out to be load-bearing for a specific chapter, pull the individual PDF across at that point rather than mirroring their whole collection.
- **Update, 2026-08-05:** the three 2025-2026 cognitive-offloading statistics flagged above as needing verification have now been run down and resolved. Gerlich (2025) checked out as described (a published correction to the article exists and should be read alongside the original before final copyedit). The "17%-skill-reduction study" was not an anonymous randomized study as originally described, it's Anthropic's own research team's 2026 study, 52 engineers, and is now cited correctly as Anthropic (2026) rather than left unattributed. Zhou et al. (2026) checked out with richer, more precise numbers than originally described, 48.8% of observed programmer actions showed a measurable cognitive bias, rising to 56.4% during programmer-LLM interactions specifically, now the actual figures used in Chapter 27 rather than the vaguer original description. All three are now in this catalogue (entries 17-18 for Gerlich and Zhou; the Anthropic study is a research-org blog post, not a peer-reviewed paper, so it's logged in `references/bibliography.md` instead per this catalogue's academic-only scope).

## Downloads that needed a second attempt

Four of the thirteen returned an HTML paywall page on the first try (direct DOI resolution to Elsevier/ACM/SAGE). All four were still retrievable legitimately through open mirrors found by a second search pass: Bainbridge (1983) via an open-hosted copy, Parasuraman & Riley (1997) via a ProQuest mirror (see the flag above), and both Baxter et al. (2012) and Le et al. (2024) had author-hosted or ACM-marked open-access copies once the specific URL was found rather than just the DOI redirect. Nothing had to be handed back to Dan to source manually this round.

## 2026-08-08 addition

The academic catalogue now runs to 37 entries and the web catalogue to 16; this file's own "Current inventory" section above still reflects its 2026-08-05 snapshot and hasn't been fully re-audited against the live CSVs since, treat the CSVs themselves as authoritative on count. Three new academic entries this pass, all downloaded and content-verified: Kosmyna et al. (2025), the MIT Media Lab "Your Brain on ChatGPT" EEG study (Ch.27), Stanković et al. (2026), a formal comment flagging real methodological concerns in that same study, cited alongside it rather than left unchallenged (Ch.27), and Sapkota, Roumeliotis & Karkee (2025), a peer-reviewed AI-agents-vs-agentic-AI taxonomy (Ch.14). Four new web entries: Veracode's 2025 GenAI Code Security Report (Ch.8), NIST's AI 600-1 Generative AI Profile (Ch.14), the Gallup/Walton Family Foundation/GSV Ventures Gen Z "AI Paradox" survey (Ch.14), and Karpathy's original 2025-02-02 vibe-coding post (Ch.8), the last of which has only a partial local copy since X blocks unauthenticated automated fetches; logged in `references/sources-needed.md` for a manual capture.
