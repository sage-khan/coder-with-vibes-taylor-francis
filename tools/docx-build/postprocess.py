#!/usr/bin/env python3
"""Post-process book-draft.docx: fix Block Text style, lock table rows against splitting,
repeat header rows, keep figure+caption together, verify image/table counts."""
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

IN = "book-draft.docx"
OUT = "book-final.docx"

doc = Document(IN)

# --- 1. Fix Block Text style (pandoc's actual style name for blockquotes:
#     chapter epigraphs and PIT STOP callouts) ---
bt = doc.styles["Block Text"]
bt.font.name = "Georgia"
bt.font.italic = True
bt.font.size = Pt(11)
bt.paragraph_format.keep_together = True
bt.paragraph_format.space_before = Pt(10)
bt.paragraph_format.space_after = Pt(10)

# --- 2. Figure + caption: keep together, keep with next ---
for style_name in ("Captioned Figure", "Image Caption"):
    if style_name in [s.name for s in doc.styles]:
        st = doc.styles[style_name]
        st.paragraph_format.keep_together = True
        st.paragraph_format.keep_with_next = True

# --- 3. Source Code block: keep together so a snippet doesn't split mid-block ---
if "Source Code" in [s.name for s in doc.styles]:
    sc = doc.styles["Source Code"]
    sc.paragraph_format.keep_together = True
    sc.font.size = Pt(9.5)

# --- 4. Table rows: prevent row splitting across a page (w:cantSplit),
#     repeat header row on every page (w:tblHeader on row 0),
#     ensure borders are visible. ---


def set_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    cant_split = OxmlElement("w:cantSplit")
    trPr.append(cant_split)


def set_header_repeat(row):
    trPr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    trPr.append(tbl_header)


def set_table_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "999999")
        borders.append(el)
    tblPr.append(borders)


def shade_header_row(row, fill="D9E2EC"):
    for cell in row.cells:
        tcPr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:fill"), fill)
        tcPr.append(shd)
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.bold = True


table_count = 0
row_count = 0
for table in doc.tables:
    table_count += 1
    set_table_borders(table)
    # keep the whole table from being orphaned at the very bottom of a page
    table.rows[0].cells[0]
    for i, row in enumerate(table.rows):
        set_cant_split(row)
        row_count += 1
        if i == 0:
            set_header_repeat(row)
            shade_header_row(row)
    # keep_with_next on the paragraph immediately preceding the table would need
    # tracking the previous sibling; handled at the XML body level below instead.

# Ensure the paragraph immediately before each table has keep_with_next=True,
# so a table doesn't get separated from its lead-in sentence.
body = doc.element.body
children = list(body)
for idx, child in enumerate(children):
    if child.tag.endswith("}tbl") and idx > 0:
        prev = children[idx - 1]
        if prev.tag.endswith("}p"):
            from docx.text.paragraph import Paragraph
            prev_para = Paragraph(prev, doc)
            prev_para.paragraph_format.keep_with_next = True

# --- 4b. Force Word/LibreOffice to auto-recompute all fields (TOC entries,
#     page numbers) the moment the file is opened, so the reader never has to
#     manually press F9 / "Update Field". ---
settings = doc.settings.element
update_fields = OxmlElement("w:updateFields")
update_fields.set(qn("w:val"), "true")
settings.append(update_fields)

# --- 5. Verification ---
image_rels = [r for r in doc.part.rels.values() if "image" in r.reltype]
print(f"Tables: {table_count}, total rows locked with cantSplit: {row_count}")
print(f"Embedded images: {len(image_rels)}")

doc.save(OUT)
print("Wrote", OUT)
