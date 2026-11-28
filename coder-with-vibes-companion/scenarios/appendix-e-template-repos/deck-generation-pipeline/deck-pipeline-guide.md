# Deck Generation Pipeline (template)

Matches Appendix E's "Decks that don't drift." The problem this solves: an AI agent turning markdown notes into a branded slide deck will, left unconstrained, break the template in a new way every single time, an overflowing bullet, a stretched logo, a background that quietly reverts. The fix isn't a better prompt, it's a tighter leash: the model's only job is deciding what content goes where, never touching the template's actual structure.

## How to use this template

1. Put your real template (the actual `.pptx`, `.key`, or HTML/CSS deck template you already use) in `template/`. Never let an agent regenerate this file; it should only ever be cloned.
2. Fill in `CLAUDE.md` with your template's actual non-negotiables: exact placeholder names, exact fonts, maximum bullet counts per box, what a slide is never allowed to do. Be as long and as specific as it takes; Appendix E's own version of this file ran to nearly two thousand lines by the time it was actually catching everything.
3. Write your source content as plain markdown, one file per module or per deck, under `content/`.
4. The pipeline (`pipeline/`) is a placeholder for the four real stages this pattern needs: read the raw content, normalize it into a slide-by-slide plan, render the plan into your cloned template, then check the result. Wire each stage to whatever your actual tool of choice is; the point is the stage boundaries, not any specific library.
5. Log every generation run in `CHANGELOG.md`, one row per deck, so a bad batch is traceable to a specific run instead of a mystery.

## Files

- `CLAUDE.md`: the rule file. Start from the stub here and grow it every time something breaks in a new way.
- `template/`: your real, cloned-not-regenerated template lives here.
- `content/`: your markdown source content, one file per deck or module.
- `pipeline/pipeline-stages-guide.md`: the four-stage shape (read, normalize, render, check) with a stub for each stage.
- `CHANGELOG.md`: one row per generation run: date, source file, output, and a pass/fail note from actually opening and looking at the result.

The one rule worth keeping even if you strip everything else from this template: whatever an agent builds for you, actually open and look at the output before you trust it. A silently broken image link or an overflowing bullet will not show up in a log.
