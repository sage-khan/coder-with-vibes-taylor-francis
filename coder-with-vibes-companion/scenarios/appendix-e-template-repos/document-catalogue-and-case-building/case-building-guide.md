# Document Catalogue and Case Building (template)

Matches Appendix E's "Proving the pattern somewhere new" and "A pile of paper is just an unread codebase." Both sections describe the same pattern: an unstructured pile of documents, a legal case, a grant application, an internal investigation, is genuinely no different from an undocumented codebase, and the fix is the same fix, just pointed at paper instead of Python.

## How to use this template

1. Get everything into one place first. Scan and OCR anything that's still a photo of text (`tesseract` handles this for free) before doing anything else.
2. `git init` the whole thing. Every version of your own understanding of the case becomes a commit, not a file named `demand-letter-v3-ACTUALFINAL.docx`.
3. Build `catalogue.csv` before drafting a single sentence: one row per document, what it is, its date, who sent or signed it, and a plain, specific note on what it actually establishes. Spot-check a real chunk of this against the source documents yourself before trusting it.
4. Run a connections pass, specifically and separately: where do two catalogued documents corroborate each other, where do they flatly contradict each other, where does the timeline the paperwork actually supports diverge from the story you walked in assuming. Log findings in `connections.md`.
5. Only after that pass, draft anything. Every factual claim in a draft has to trace back to a specific row in `catalogue.csv`, document and page, never to a model's general sense of how these things usually go.
6. `CLAUDE.md` states the jurisdiction, required clauses, and specific risk flags for your kind of document, paired with a review pass that checks any draft against that same rule file before a human signs off.

## Files

- `CLAUDE.md`: domain rules: jurisdiction, required clauses, risk flags, and the non-negotiable traceability rule.
- `catalogue.csv`: one row per source document.
- `connections.md`: corroborations, contradictions, and timeline discrepancies found in the connections pass.
- `drafts/`: anything actually being drafted, with every claim traceable back to `catalogue.csv`.

This template generalizes past legal work specifically: it runs identically on a grant application, an insurance appeal, or any persuasive document built from a pile of source material, same catalogue-first rule either way.
