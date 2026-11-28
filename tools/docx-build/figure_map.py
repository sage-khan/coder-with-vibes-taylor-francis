#!/usr/bin/env python3
"""Canonical map of every captioned, production-ready figure in the manuscript
to its Taylor & Francis figure number (per the publisher's 12-step guide,
step 7: "Figure 1-2, where 1 is the chapter number and 2 means the figure is
the second in the chapter"). Appendices use their letter (Figure D-1, etc.).

Excludes the 8 AI-generated atmospheric part/chapter-opener illustrations,
which carry no caption and are not part of this numbering scheme; those are
flagged separately for removal per the publisher's note that AI-generated
images cannot be accepted.
"""

# (figure_number, source_png_relative_to_manuscript_root, caption)
FIGURES = [
    ("1-1", "part-01-the-forge/../figures/chapter-01/driver-mechanic-architect.drawio.png", "Driver, Mechanic, Architect"),
    ("5-1", "figures/chapter-05/osi-model-stack.drawio.png", "The OSI Model"),
    ("7-1", "figures/chapter-06-07/vm-container-fleet.drawio.png", "VM, Container, Fleet"),
    ("11-1", "figures/chapter-11/directory-patterns.drawio.png", "The Universal Directory Layout"),
    ("12-1", "figures/chapter-12/four-file-types.drawio.png", "The Four Session-Start Files"),
    ("12-2", "figures/chapter-12/shallow-vs-deep-search.drawio.png", "Shallow Search vs. Deep Read"),
    ("13-1", "figures/chapter-13/computational-vs-knowledge-graph.drawio.png", "Computational Graph vs. Knowledge Graph"),
    ("17-1", "figures/chapter-17/authorization-scope-failure.drawio.png", "Where the Authorization Chain Broke"),
    ("20-1", "figures/chapter-20/monolith-vs-microservices.drawio.png", "The Strangler Fig Pattern"),
    ("20-2", "figures/chapter-20/cap-theorem-triangle.drawio.png", "The CAP Theorem"),
    ("20-3", "figures/chapter-20/database-decision-tree.drawio.png", "The Database Decision Tree"),
    ("20-4", "figures/chapter-20/the-build-order-flowchart.drawio.png", "The Build Order"),
    ("24-1", "figures/chapter-24/cicd-pipeline.drawio.png", "The Shared CI/CD Pipeline"),
    ("28-1", "figures/chapter-28/hosting-decision-tree.drawio.png", "Where to Host It"),
    ("32-1", "figures/chapter-32/learning-path.drawio.png", "The Ten-Stage Learning Path"),
    ("D-1", "figures/appendix-d/linux-performance-tools.drawio.png", "Linux Performance Tools"),
    ("E-1", "figures/appendix-e/shared-pattern-nine-case-studies.drawio.png", "One Harness, Nine Domains"),
]

# Fix the one bad relative path above (chapter-01 lives directly under figures/, not part-01/figures)
FIGURES[0] = ("1-1", "figures/chapter-01/driver-mechanic-architect.drawio.png", "Driver, Mechanic, Architect")

# The 8 AI-generated atmospheric illustrations: no caption, not part of the
# Figure N-M numbering scheme, flagged for removal/replacement per Stephanie's note.
AI_GENERATED_IMAGES = [
    "figures/part-01/part-01-the-forge-opener.png",
    "figures/part-02/part-02-the-oath-opener.png",
    "figures/part-03/part-03-the-oracle-opener.png",
    "figures/part-04/part-04-to-arms-opener.png",
    "figures/part-05/part-05-who-watches-the-watchmen-opener.png",
    "figures/chapter-08/ch08-obstacle-is-the-way-opener.png",
    "figures/chapter-13/ch13-do-you-dream-opener.png",
    "figures/chapter-30/ch30-what-if-opener.png",
]
