#!/usr/bin/env python3
"""Build a plain-manuscript reference.docx for the Taylor & Francis resubmission:
12-pt Times New Roman, double-spaced, Word's own built-in heading styles, per
the publisher's 12-step guide (step 2). Deliberately plainer than the
book-style reference.docx used for the internal full-book proof PDF -
production will apply their own typesetting design; this is manuscript
copy, not a design proof.
"""
import subprocess
from pathlib import Path

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

IN = "base-reference.docx"
OUT = "reference-manuscript.docx"

if not Path(IN).exists():
    subprocess.run(["pandoc", "-o", IN, "--print-default-data-file", "reference.docx"], check=True)

doc = Document(IN)

for section in doc.sections:
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

FONT = "Times New Roman"
BLACK = RGBColor(0x00, 0x00, 0x00)


def set_double_space(pf):
    pf.line_spacing = 2.0
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)


normal = doc.styles["Normal"]
normal.font.name = FONT
normal.font.size = Pt(12)
normal.font.color.rgb = BLACK
normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
set_double_space(normal.paragraph_format)

h1 = doc.styles["Heading 1"]
h1.font.name = FONT
h1.font.size = Pt(16)
h1.font.bold = True
h1.font.color.rgb = BLACK
h1.paragraph_format.page_break_before = False
h1.paragraph_format.keep_with_next = True
set_double_space(h1.paragraph_format)

h2 = doc.styles["Heading 2"]
h2.font.name = FONT
h2.font.size = Pt(14)
h2.font.bold = True
h2.font.color.rgb = BLACK
h2.paragraph_format.keep_with_next = True
set_double_space(h2.paragraph_format)

h3 = doc.styles["Heading 3"]
h3.font.name = FONT
h3.font.size = Pt(13)
h3.font.bold = True
h3.font.italic = True
h3.font.color.rgb = BLACK
h3.paragraph_format.keep_with_next = True
set_double_space(h3.paragraph_format)

try:
    title = doc.styles["Title"]
except KeyError:
    title = doc.styles.add_style("Title", 1)
title.font.name = FONT
title.font.size = Pt(22)
title.font.bold = True
title.font.color.rgb = BLACK
title.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
title.paragraph_format.space_after = Pt(12)

try:
    subtitle = doc.styles["Subtitle"]
except KeyError:
    subtitle = doc.styles.add_style("Subtitle", 1)
subtitle.font.name = FONT
subtitle.font.size = Pt(14)
subtitle.font.italic = True
subtitle.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle.paragraph_format.space_after = Pt(24)

for style_name in ("Author", "Date"):
    try:
        st = doc.styles[style_name]
    except KeyError:
        st = doc.styles.add_style(style_name, 1)
    st.font.name = FONT
    st.font.size = Pt(12)
    st.font.italic = (style_name == "Date")
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    st.paragraph_format.space_after = Pt(6)

quote = doc.styles["Quote"] if "Quote" in [s.name for s in doc.styles] else doc.styles.add_style("Quote", 1)
quote.font.name = FONT
quote.font.italic = True
quote.font.size = Pt(12)
quote.paragraph_format.left_indent = Inches(0.5)
quote.paragraph_format.right_indent = Inches(0.5)
set_double_space(quote.paragraph_format)

for style_name in ("List Bullet", "List Number", "Compact"):
    if style_name in [s.name for s in doc.styles]:
        st = doc.styles[style_name]
        st.font.name = FONT
        st.font.size = Pt(12)
        set_double_space(st.paragraph_format)

if "Block Text" in [s.name for s in doc.styles]:
    bt = doc.styles["Block Text"]
    bt.font.name = FONT
    bt.font.italic = True
    bt.font.size = Pt(12)
    set_double_space(bt.paragraph_format)

if "Table Grid" in [s.name for s in doc.styles]:
    tg = doc.styles["Table Grid"]
    tg.font.name = FONT
    tg.font.size = Pt(11)

doc.save(OUT)
print("Wrote", OUT)
