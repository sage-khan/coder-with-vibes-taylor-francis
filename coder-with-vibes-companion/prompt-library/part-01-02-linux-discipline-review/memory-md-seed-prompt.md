# MEMORY.md seed prompt

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.12

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Context, Instruction, Format. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Context: "Read this project's git history and existing documentation."
Instruction: "Draft an initial MEMORY.md capturing the real architectural decisions you can infer, not guessed context, only what the commit messages and code actually support, each entry as a date, a decision, and the reasoning behind it."
Format: "Flag any decision where the reasoning genuinely isn't inferable from what's on disk, rather than inventing a plausible-sounding one."
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
