# Directory-structure audit prompt

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.11

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Context, Instruction, Format. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Context: "Here is the current file tree of [project]: [paste tree]."
Instruction: "Identify any instance of the following anti-patterns: a God Directory (one folder with 20+ unrelated files), Scattered Concerns (one feature spread across unrelated directories), Deep Nesting (more than 3-4 levels), or ambiguous names (/stuff, /misc, /new_folder). For each one found, propose the specific, minimal restructuring that fixes it."
Format: "Confirm the project still has exactly one README.md at the root afterward."
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
