#!/usr/bin/env python3
"""Customize pandoc's default reference.docx: US Letter, book-style fonts, headings, quote/table styles."""
import subprocess
from pathlib import Path

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

IN = "base-reference.docx"
OUT = "reference.docx"

if not Path(IN).exists():
    subprocess.run(["pandoc", "-o", IN, "--print-default-data-file", "reference.docx"], check=True)

doc = Document(IN)

# --- Page size: US Letter, 1" margins ---
for section in doc.sections:
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1.1)
    section.right_margin = Inches(1)

HEADING_FONT = "Calibri"
BODY_FONT = "Georgia"
ACCENT = RGBColor(0x1F, 0x3A, 0x5F)  # dark navy-teal, book-ish

# --- Normal / body text ---
normal = doc.styles["Normal"]
normal.font.name = BODY_FONT
normal.font.size = Pt(11)
normal.paragraph_format.space_after = Pt(8)
normal.paragraph_format.line_spacing = 1.15
normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

# --- Headings ---
h1 = doc.styles["Heading 1"]
h1.font.name = HEADING_FONT
h1.font.size = Pt(22)
h1.font.bold = True
h1.font.color.rgb = ACCENT
h1.paragraph_format.space_before = Pt(6)
h1.paragraph_format.space_after = Pt(14)
h1.paragraph_format.page_break_before = False  # page breaks handled explicitly in source
h1.paragraph_format.keep_with_next = True

h2 = doc.styles["Heading 2"]
h2.font.name = HEADING_FONT
h2.font.size = Pt(16)
h2.font.bold = True
h2.font.color.rgb = ACCENT
h2.paragraph_format.space_before = Pt(18)
h2.paragraph_format.space_after = Pt(8)
h2.paragraph_format.keep_with_next = True

h3 = doc.styles["Heading 3"]
h3.font.name = HEADING_FONT
h3.font.size = Pt(13)
h3.font.bold = True
h3.font.italic = True
h3.font.color.rgb = ACCENT
h3.paragraph_format.space_before = Pt(14)
h3.paragraph_format.space_after = Pt(6)
h3.paragraph_format.keep_with_next = True

# --- Title / Subtitle (for the title page custom-style divs) ---
try:
    title = doc.styles["Title"]
except KeyError:
    title = doc.styles.add_style("Title", 1)
title.font.name = HEADING_FONT
title.font.size = Pt(30)
title.font.bold = True
title.font.color.rgb = ACCENT
title.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
title.paragraph_format.space_before = Pt(200)
title.paragraph_format.space_after = Pt(12)

try:
    subtitle = doc.styles["Subtitle"]
except KeyError:
    subtitle = doc.styles.add_style("Subtitle", 1)
subtitle.font.name = BODY_FONT
subtitle.font.size = Pt(15)
subtitle.font.italic = True
subtitle.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle.paragraph_format.space_after = Pt(40)

for style_name in ("Author", "Date"):
    try:
        st = doc.styles[style_name]
    except KeyError:
        st = doc.styles.add_style(style_name, 1)
    st.font.name = BODY_FONT
    st.font.size = Pt(13) if style_name == "Author" else Pt(11)
    st.font.italic = (style_name == "Date")
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    st.paragraph_format.space_after = Pt(6)

# --- Blockquote (epigraphs, PIT STOP callouts) ---
quote = doc.styles["Quote"] if "Quote" in [s.name for s in doc.styles] else doc.styles.add_style("Quote", 1)
quote.font.name = BODY_FONT
quote.font.italic = True
quote.font.size = Pt(11)
quote.paragraph_format.left_indent = Inches(0.4)
quote.paragraph_format.right_indent = Inches(0.4)
quote.paragraph_format.space_before = Pt(10)
quote.paragraph_format.space_after = Pt(10)
quote.paragraph_format.keep_together = True

# --- Lists: keep each item together, sane spacing ---
for style_name in ("List Bullet", "List Number", "Compact"):
    if style_name in [s.name for s in doc.styles]:
        st = doc.styles[style_name]
        st.font.name = BODY_FONT
        st.font.size = Pt(11)
        st.paragraph_format.space_after = Pt(4)
        st.paragraph_format.keep_together = True

# --- Table style: visible borders, shaded header ---
if "Table Grid" in [s.name for s in doc.styles]:
    tg = doc.styles["Table Grid"]
    tg.font.name = BODY_FONT
    tg.font.size = Pt(10)

doc.save(OUT)
print("Wrote", OUT)
