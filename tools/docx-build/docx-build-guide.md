# Full-manuscript DOCX build

Assembles the entire book (front matter, all five parts and their chapters, the
afterword, and all five appendices) into one Word document, in reading order,
with every diagram embedded at its correct position, tables that never split a
row across a page break, and list/bullet items that never split mid-item.

Built following the DOCX conventions in `ec-council/.devin/rules/md2ppt-docx.md`
(Part 2, "MD to DOCX") and the standard Anthropic `docx` skill, adapted for a
single long manuscript rather than a templated report: this pipeline uses
Pandoc for the markdown-to-OOXML conversion itself (safer than hand-authoring
~106,000 words as `docx-js` literals) plus a `python-docx`/`lxml` post-process
for the table- and list-integrity properties Pandoc's writer doesn't set on
its own.

## Regenerating after manuscript edits

```bash
cd tools/docx-build
python3 assemble.py          # concatenates manuscript/ in reading order -> combined.md
python3 style_reference.py   # builds reference.docx (fonts, heading colors, page size)
pandoc combined.md \
  -f markdown+raw_html-native_divs -t docx \
  --reference-doc=reference.docx --toc --toc-depth=2 \
  -o book-draft.docx --standalone --wrap=preserve
python3 postprocess.py       # -> book-final.docx
```

Copy `book-final.docx` to `exports/` under the book's real title when done.

## What each script does

- **`assemble.py`** — walks `manuscript/` in the book's actual reading order
  (`front-matter/` → `part-01-the-forge/` … `part-05-who-watches-the-watchmen/`
  → `afterword/` → `appendices/`), strips the internal `<!-- IMAGE PROMPT -->`
  art-direction comments (not reader-facing content), resolves every relative
  `../figures/...` image path to an absolute one so Pandoc finds it regardless
  of where the combined file lives, inserts a raw-OOXML page break before every
  major section, and fixes the one systemic markdown quirk that breaks Pandoc's
  list parser: the manuscript's `**Gist:**` label is followed immediately by
  its bullet list with no blank line, which is valid GitHub-flavored markdown
  but makes Pandoc fold the whole block into one run-on paragraph with literal
  `-` characters instead of a real list. A blank line is inserted at build
  time only — the source files are never touched. Prints a verification
  summary (image count, table count, stray em dashes, any missing image file)
  so a broken manuscript edit is caught before the docx is even built.
- **`style_reference.py`** — customizes Pandoc's own default `reference.docx`:
  US Letter page size, Georgia body / Calibri headings, a title page, and,
  critically, `keep_together` on the paragraph styles Pandoc actually uses for
  tight lists (`Compact`) so a single bullet's text can't be split across a
  page break by the initial pass.
- **`postprocess.py`** — the properties Pandoc's docx writer has no markdown
  syntax to express, so they're set directly at the OOXML level after
  conversion: `w:cantSplit` on every table row (a row can never be divided
  across a page break), `w:tblHeader` on each table's first row (the header
  row reprints automatically at the top of the page a table continues onto),
  visible borders and a shaded, bold header row on every table, `keep_together`
  fixed on Pandoc's actual blockquote style (`Block Text` — used for chapter
  epigraphs and PIT STOP callouts), figure+caption kept together, and
  `w:updateFields` set in `settings.xml` so Word recalculates the Table of
  Contents and page numbers the moment the file is opened, with no manual
  "Update Field" step needed.

## Verifying a rebuild

```bash
libreoffice --headless --convert-to pdf book-final.docx
pdfinfo book-final.pdf | grep Pages
pdftoppm -png -r 100 -f <page> -l <page> book-final.pdf pages/check
```

Spot-check at minimum: the title page and TOC ordering, one page where a table
crosses a page boundary (header row should repeat, no row split), one page
carrying a diagram, and the final page (should end cleanly, not mid-sentence).
