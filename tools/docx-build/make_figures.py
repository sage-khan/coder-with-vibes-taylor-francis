#!/usr/bin/env python3
"""Convert every mapped figure PNG to a flattened, properly numbered JPEG
for Taylor & Francis resubmission (per their 12-step guide: figures must be
.jpg/.gif/.tiff/.jpeg/.eps, one figure per file, named by figure number,
e.g. Figure 1-2.jpg).
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figure_map import FIGURES

MANU = Path(__file__).resolve().parent.parent.parent / "manuscript" / "First-draft-aug-2026"
OUT_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("Figures")
OUT_DIR.mkdir(parents=True, exist_ok=True)

for num, rel, caption in FIGURES:
    src = MANU / rel
    dst = OUT_DIR / f"Figure {num}.jpg"
    # Flatten transparency onto white (drawio PNGs are RGBA), high quality, no alpha.
    subprocess.run(
        ["convert", str(src), "-background", "white", "-alpha", "remove",
         "-alpha", "off", "-quality", "95", str(dst)],
        check=True,
    )
    print(f"Figure {num}.jpg  <-  {rel}   ({caption})")

print(f"\nWrote {len(FIGURES)} figures to {OUT_DIR}")
