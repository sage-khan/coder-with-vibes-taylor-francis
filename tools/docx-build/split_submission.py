#!/usr/bin/env python3
"""Break the manuscript into individual chapter/unit .docx files for Taylor &
Francis resubmission, per their 12-step guide:
  - step 4: one file per chapter, Ch_01.docx .. Ch_32.docx (zero-padded 1-9)
  - step 5: Ch_00.docx carries title, authors, dedication, TOC (chapter
    numbers/titles only), About the Authors, preface (no foreword or
    acknowledgments exist in this manuscript)
  - step 8: figures are NOT embedded in the chapter text, only referenced by
    their existing in-text caption; the actual figure files ship separately
    (see make_figures.py / Figures/)
  - step 2: 12-pt Times New Roman, double-spaced, Word heading styles
    (reference-manuscript.docx, built by style_reference_manuscript.py)

Also produces Appendix_A.docx .. Appendix_E.docx and Afterword.docx, which
the 12-step guide doesn't name explicitly but which need the same one-file-
per-unit treatment to satisfy "broken down into individual chapters."

Usage: python3 split_submission.py <output_dir>
"""
import re
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chapter_abstracts import ABSTRACTS

HERE = Path(__file__).resolve().parent
MANU = HERE.parent.parent / "manuscript" / "First-draft-aug-2026"
REFDOC = HERE / "reference-manuscript.docx"
BUILD = HERE / "_split_build"

IMG_PROMPT_RE = re.compile(r"<!--\s*IMAGE PROMPT.*?-->", re.DOTALL | re.IGNORECASE)
GIST_NO_BLANK_RE = re.compile(r"(\*\*Gist:\*\*)\n(-\s)")
IMG_LINE_RE = re.compile(r'^!\[[^\]]*\]\([^)]+\)\s*\n?', re.MULTILINE)


def clean(text: str, file_dir: Path) -> str:
    text = IMG_PROMPT_RE.sub("", text)
    text = GIST_NO_BLANK_RE.sub(r"\1\n\n\2", text)
    # Step 8 of the publisher's guide: figures are never embedded in the
    # chapter text, only referenced by their in-text caption (already present
    # as a separate "**Figure N-M: Caption**" bold line). The actual image
    # files ship separately and correctly numbered via make_figures.py.
    text = IMG_LINE_RE.sub("", text)
    return text


def read(relpath: str) -> str:
    p = MANU / relpath
    return clean(p.read_text(encoding="utf-8"), p.parent)


def chapter_title(relpath: str) -> str:
    first_line = (MANU / relpath).read_text(encoding="utf-8").splitlines()[0]
    return first_line.lstrip("#").strip()


PART_OPENERS = {
    1: "part-01-the-forge/00-part-opener.md",
    8: "part-02-the-oath/00-part-opener.md",
    13: "part-03-the-oracle/00-part-opener.md",
    19: "part-04-to-arms/00-part-opener.md",
    27: "part-05-who-watches-the-watchmen/00-part-opener.md",
}

CHAPTERS = {
    1: "part-01-the-forge/chapter-01-the-foundation-of-all-coders-with-vibes.md",
    2: "part-01-the-forge/chapter-02-speak-friend-and-enter.md",
    3: "part-01-the-forge/chapter-03-be-water-my-friend.md",
    4: "part-01-the-forge/chapter-04-the-sorcerers-apprentice.md",
    5: "part-01-the-forge/chapter-05-what-the-dark-lord-wished-you-to-see.md",
    6: "part-01-the-forge/chapter-06-machines-virtualized.md",
    7: "part-01-the-forge/chapter-07-rise-of-the-machines.md",
    8: "part-02-the-oath/chapter-08-the-obstacle-is-the-way.md",
    9: "part-02-the-oath/chapter-09-the-argonath.md",
    10: "part-02-the-oath/chapter-10-this-message-will-self-destruct.md",
    11: "part-02-the-oath/chapter-11-the-room-of-requirement.md",
    12: "part-02-the-oath/chapter-12-the-pensieve.md",
    13: "part-03-the-oracle/chapter-13-do-you-dream.md",
    14: "part-03-the-oracle/chapter-14-meet-your-jarvis.md",
    15: "part-03-the-oracle/chapter-15-choose-your-words-carefully.md",
    16: "part-03-the-oracle/chapter-16-avengers-assemble-carefully.md",
    17: "part-03-the-oracle/chapter-17-the-ultron-problem.md",
    18: "part-03-the-oracle/chapter-18-what-we-do-in-life-echoes-in-eternity.md",
    19: "part-04-to-arms/chapter-19-choose-your-weapon.md",
    20: "part-04-to-arms/chapter-20-i-am-the-architect.md",
    21: "part-04-to-arms/chapter-21-the-first-quest.md",
    22: "part-04-to-arms/chapter-22-django-unchained.md",
    23: "part-04-to-arms/chapter-23-in-god-we-trust.md",
    24: "part-04-to-arms/chapter-24-meet-your-helmsman.md",
    25: "part-04-to-arms/chapter-25-the-holocron.md",
    26: "part-04-to-arms/chapter-26-the-kessel-run.md",
    27: "part-05-who-watches-the-watchmen/chapter-27-the-first-law.md",
    28: "part-05-who-watches-the-watchmen/chapter-28-the-empire-strikes-back.md",
    29: "part-05-who-watches-the-watchmen/chapter-29-with-great-power.md",
    30: "part-05-who-watches-the-watchmen/chapter-30-what-if.md",
    31: "part-05-who-watches-the-watchmen/chapter-31-the-disease-and-the-cure.md",
    32: "part-05-who-watches-the-watchmen/chapter-32-the-road-goes-ever-on.md",
}

APPENDICES = {
    "A": "appendices/appendix-a-the-spellbook.md",
    "B": "appendices/appendix-b-the-shield-wall.md",
    "C": "appendices/appendix-c-the-toolbox.md",
    "D": "appendices/appendix-d-the-field-manual.md",
    "E": "appendices/appendix-e-the-utility-belt.md",
}


def build_toc() -> str:
    lines = ["# Table of Contents", ""]
    part_names = {
        1: "PART I: THE FORGE", 8: "PART II: THE OATH", 13: "PART III: THE ORACLE",
        19: "PART IV: TO ARMS!", 27: "PART V: WHO WATCHES THE WATCHMEN",
    }
    for n, relpath in CHAPTERS.items():
        if n in part_names:
            lines.append(f"\n**{part_names[n]}**\n")
        lines.append(f"- {chapter_title(relpath)}")
    lines.append("\n**AFTERWORD**\n")
    lines.append(f"- {chapter_title('afterword/afterword.md')}")
    lines.append("\n**APPENDICES**\n")
    for letter, relpath in APPENDICES.items():
        lines.append(f"- {chapter_title(relpath)}")
    return "\n".join(lines)


def build_ch00() -> str:
    chunks = []
    chunks.append(
        "---\n"
        'title: "CODER WITH VIBES, NOT A VIBE CODER"\n'
        'subtitle: "How to Do Your Work Using AI Without Outsourcing Your Mind and Soul"\n'
        "author:\n"
        '  - "Dan \\"Sage\\" Khan"\n'
        '  - "Rahim Ali"\n'
        '  - "Syeda Ayesha Zeeshan"\n'
        'date: "In memoriam Rahim Ali (d. December 2025)"\n'
        "---\n"
    )
    chunks.append(read("front-matter/dedication.md"))
    chunks.append(build_toc())
    chunks.append(read("back-matter/about-the-authors.md"))
    chunks.append(read("front-matter/preface.md"))
    chunks.append(read("front-matter/how-to-use-this-book.md"))
    return "\n\n".join(chunks)


def abstract_block(text: str) -> str:
    """A raw-OOXML paragraph, highlighted yellow, per step 3 of the
    publisher's guide: an abstract immediately follows the chapter number
    and title, used for web-search metadata only, not printed in the book."""
    label = escape("ABSTRACT (metadata only; not for print): ")
    body = escape(text)
    return (
        "\n\n```{=openxml}\n"
        "<w:p><w:r>"
        '<w:rPr><w:highlight w:val="yellow"/><w:b/></w:rPr>'
        f'<w:t xml:space="preserve">{label}</w:t>'
        "</w:r><w:r>"
        '<w:rPr><w:highlight w:val="yellow"/></w:rPr>'
        f'<w:t xml:space="preserve">{body}</w:t>'
        "</w:r></w:p>\n"
        "```\n\n"
    )


def insert_abstract(chapter_md: str, n: int) -> str:
    """Splice the chapter's abstract in directly after its '# Chapter N: Title'
    H1 line, ahead of everything else (epigraph, Gist, body)."""
    lines = chapter_md.split("\n", 1)
    heading, rest = lines[0], lines[1] if len(lines) > 1 else ""
    return heading + abstract_block(ABSTRACTS[n]) + rest


def build_chapter(n: int) -> str:
    relpath = CHAPTERS[n]
    parts = []
    if n in PART_OPENERS:
        parts.append(read(PART_OPENERS[n]))
    parts.append(insert_abstract(read(relpath), n))
    return "\n\n".join(parts)


def convert(md_text: str, out_docx: Path):
    BUILD.mkdir(exist_ok=True)
    src = BUILD / "unit.md"
    src.write_text(md_text, encoding="utf-8")
    draft = BUILD / "unit-draft.docx"
    subprocess.run(
        ["pandoc", str(src), "-f", "markdown+raw_html-native_divs", "-t", "docx",
         f"--reference-doc={REFDOC}", "-o", str(draft), "--standalone", "--wrap=preserve"],
        check=True, cwd=HERE,
    )
    postprocess_simple(draft, out_docx)


def postprocess_simple(in_docx: Path, out_docx: Path):
    """Lighter version of postprocess.py's table/list fixups, applied per unit."""
    from docx import Document
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

    doc = Document(in_docx)

    if "Block Text" in [s.name for s in doc.styles]:
        bt = doc.styles["Block Text"]
        bt.paragraph_format.keep_together = True

    def set_cant_split(row):
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))

    def set_header_repeat(row):
        trPr = row._tr.get_or_add_trPr()
        el = OxmlElement("w:tblHeader")
        el.set(qn("w:val"), "true")
        trPr.append(el)

    def set_table_borders(table):
        tblPr = table._tbl.tblPr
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

    for table in doc.tables:
        set_table_borders(table)
        for i, row in enumerate(table.rows):
            set_cant_split(row)
            if i == 0:
                set_header_repeat(row)
                shade_header_row(row)

    settings = doc.settings.element
    upd = OxmlElement("w:updateFields")
    upd.set(qn("w:val"), "true")
    settings.append(upd)

    doc.save(out_docx)


def main():
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("Chapters")
    out_dir.mkdir(parents=True, exist_ok=True)

    print("Ch_00 (front matter)...")
    convert(build_ch00(), out_dir / "Ch_00.docx")

    for n in range(1, 33):
        pad = f"{n:02d}"
        print(f"Ch_{pad} ({chapter_title(CHAPTERS[n])})...")
        convert(build_chapter(n), out_dir / f"Ch_{pad}.docx")

    print("Afterword...")
    convert(read("afterword/afterword.md"), out_dir / "Afterword.docx")

    for letter, relpath in APPENDICES.items():
        print(f"Appendix_{letter}...")
        convert(read(relpath), out_dir / f"Appendix_{letter}.docx")

    print(f"\nDone. {len(list(out_dir.glob('*.docx')))} files in {out_dir}")


if __name__ == "__main__":
    main()
