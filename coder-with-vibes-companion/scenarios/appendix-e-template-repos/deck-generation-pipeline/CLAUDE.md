# Deck Generation Rule File (template)

Fill in every bracketed section below with your own template's real specifics. This file is meant to grow every time a generation run breaks something in a new way; a rule you had to learn the hard way once is a rule worth writing down permanently.

## What this project is

A pipeline that turns markdown source content into a branded slide deck by cloning a real, fixed template, never by generating a new one from scratch.

## Non-negotiables

- Never regenerate or "improve" the template file in `template/`. Only ever clone it and fill placeholders.
- Placeholder names are exact and case-sensitive: [list your real placeholder names here, e.g. `{{TITLE}}`, `{{BULLET_1}}`].
- Maximum bullets per content box: [your real number]. A markdown module producing more than this must be split, never auto-shrunk to fit.
- Fonts and sizes are fixed by the template. The model never chooses or overrides either.
- Logos and brand images are never regenerated, resized, or re-encoded. They are copied byte-for-byte from `template/assets/`.

## What the model's job actually is

Deciding what content goes into which placeholder, based on the markdown source. Nothing else. It does not touch layout, does not touch styling, does not invent new slide types not already present in the template.

## Known failure modes (add to this list every time you find a new one)

- [ ] Bullet overflow when source content exceeds the per-box maximum
- [ ] A linked image silently pointing at the wrong asset after cloning (check every linked element after any change to the cloning step)
- [ ] A background or theme element reverting to a default instead of the template's actual brand colors

## Verification step, non-optional

After every generation run, open the actual rendered output and look at it. Do not mark a run complete based on the pipeline reporting success; report of success and actual correctness are not the same thing.
