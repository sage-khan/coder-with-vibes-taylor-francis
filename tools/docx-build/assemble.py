#!/usr/bin/env python3
"""Assemble the full manuscript into one ordered markdown file for pandoc->docx conversion."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent / "manuscript" / "First-draft-aug-2026"
OUT = Path(__file__).resolve().parent / "combined.md"

PAGE_BREAK = '\n\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'

# (label, path, is_new_major_section)
FILES = [
    ("front:dedication", "front-matter/dedication.md"),
    ("front:preface", "front-matter/preface.md"),
    ("front:how-to-use", "front-matter/how-to-use-this-book.md"),
]

PARTS = [
    ("part-01-the-forge", ["00-part-opener.md",
        "chapter-01-the-foundation-of-all-coders-with-vibes.md",
        "chapter-02-speak-friend-and-enter.md",
        "chapter-03-be-water-my-friend.md",
        "chapter-04-the-sorcerers-apprentice.md",
        "chapter-05-what-the-dark-lord-wished-you-to-see.md",
        "chapter-06-machines-virtualized.md",
        "chapter-07-rise-of-the-machines.md"]),
    ("part-02-the-oath", ["00-part-opener.md",
        "chapter-08-the-obstacle-is-the-way.md",
        "chapter-09-the-argonath.md",
        "chapter-10-this-message-will-self-destruct.md",
        "chapter-11-the-room-of-requirement.md",
        "chapter-12-the-pensieve.md"]),
    ("part-03-the-oracle", ["00-part-opener.md",
        "chapter-13-do-you-dream.md",
        "chapter-14-meet-your-jarvis.md",
        "chapter-15-choose-your-words-carefully.md",
        "chapter-16-avengers-assemble-carefully.md",
        "chapter-17-the-ultron-problem.md",
        "chapter-18-what-we-do-in-life-echoes-in-eternity.md"]),
    ("part-04-to-arms", ["00-part-opener.md",
        "chapter-19-choose-your-weapon.md",
        "chapter-20-i-am-the-architect.md",
        "chapter-21-the-first-quest.md",
        "chapter-22-django-unchained.md",
        "chapter-23-in-god-we-trust.md",
        "chapter-24-meet-your-helmsman.md",
        "chapter-25-the-holocron.md",
        "chapter-26-the-kessel-run.md"]),
    ("part-05-who-watches-the-watchmen", ["00-part-opener.md",
        "chapter-27-the-first-law.md",
        "chapter-28-the-empire-strikes-back.md",
        "chapter-29-with-great-power.md",
        "chapter-30-what-if.md",
        "chapter-31-the-disease-and-the-cure.md",
        "chapter-32-the-road-goes-ever-on.md"]),
]

APPENDICES = [
    "appendix-a-the-spellbook.md",
    "appendix-b-the-shield-wall.md",
    "appendix-c-the-toolbox.md",
    "appendix-d-the-field-manual.md",
    "appendix-e-the-utility-belt.md",
]

BACK_MATTER = [
    "back-matter/about-the-authors.md",
]

IMG_PROMPT_RE = re.compile(r"<!--\s*IMAGE PROMPT.*?-->", re.DOTALL | re.IGNORECASE)
IMG_REF_RE = re.compile(r'(!\[[^\]]*\]\()(\.\./figures/[^)]+)(\))')
EMDASH_RE = re.compile(r"—")


GIST_NO_BLANK_RE = re.compile(r"(\*\*Gist:\*\*)\n(-\s)")


def clean(text: str, file_dir: Path) -> str:
    text = IMG_PROMPT_RE.sub("", text)
    # Source convention has no blank line between "**Gist:**" and its bullet
    # list, which is valid GFM but makes pandoc's markdown reader fold the
    # whole thing into one run-on paragraph (list markers render as literal
    # "- " text instead of a real Word list). Insert the blank line here,
    # at build time only, without touching the manuscript source.
    text = GIST_NO_BLANK_RE.sub(r"\1\n\n\2", text)

    def fix_img(m):
        alt_open, relpath, close = m.groups()
        abspath = (file_dir / relpath).resolve()
        return f"{alt_open}{abspath}{close}"

    text = IMG_REF_RE.sub(fix_img, text)
    return text


def read(relpath: str) -> str:
    p = ROOT / relpath
    return clean(p.read_text(encoding="utf-8"), p.parent)


def main():
    chunks = []
    image_count = 0
    table_count = 0

    # YAML title-block metadata: pandoc renders this as a proper title page,
    # followed by --toc, followed by the body (correct page order).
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
    # Force the body to start on its own fresh page after the auto-inserted TOC.
    chunks.append(PAGE_BREAK)

    first = True
    for label, relpath in FILES:
        if not first:
            chunks.append(PAGE_BREAK)
        first = False
        chunks.append(read(relpath))

    for part_dir, files in PARTS:
        for fname in files:
            chunks.append(PAGE_BREAK)
            chunks.append(read(f"{part_dir}/{fname}"))

    chunks.append(PAGE_BREAK)
    chunks.append(read("afterword/afterword.md"))

    for fname in APPENDICES:
        chunks.append(PAGE_BREAK)
        chunks.append(read(f"appendices/{fname}"))

    for relpath in BACK_MATTER:
        chunks.append(PAGE_BREAK)
        chunks.append(read(relpath))

    # The bibliography lives in references/ because it is maintained alongside the
    # source catalogues, not inside the manuscript tree; it still ships as back matter.
    refs = Path(__file__).resolve().parent.parent.parent / "references"
    for name in ("bibliography.md", "index.md"):
        f = refs / name
        chunks.append(PAGE_BREAK)
        chunks.append(clean(f.read_text(encoding="utf-8"), f.parent))

    combined = "\n\n".join(chunks)

    # sanity: no em dashes should have survived (house style), no leftover IMAGE PROMPT text
    stray_em = EMDASH_RE.findall(combined)
    stray_prompt = "IMAGE PROMPT" in combined
    img_refs = re.findall(r'!\[[^\]]*\]\([^)]+\)', combined)
    tbl_rows = re.findall(r'^\|.*-{2,}.*\|\s*$', combined, re.MULTILINE)

    OUT.write_text(combined, encoding="utf-8")
    print(f"Wrote {OUT} ({len(combined.split())} words)")
    print(f"Image references: {len(img_refs)}")
    print(f"Table separator rows: {len(tbl_rows)}")
    print(f"Stray em dashes: {len(stray_em)}")
    print(f"Stray 'IMAGE PROMPT' text left: {stray_prompt}")
    for ref in img_refs:
        path = ref.split("(", 1)[1].rstrip(")")
        if not Path(path).exists():
            print(f"MISSING IMAGE: {path}")


if __name__ == "__main__":
    main()
