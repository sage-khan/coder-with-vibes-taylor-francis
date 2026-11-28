# Full CIPFE prompt template

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.15

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Context, Instruction, Persona, Format, Examples. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Context: "[what this code is part of, what data it touches, what system it integrates with]"
Instruction: "[the specific task, stated precisely enough that a competent junior developer couldn't reasonably misread it]"
Persona: "[the specific engineering judgment you want it to bring, e.g. 'a careful senior engineer who favors explicit error messages over silent failures']"
Format: "[exact output shape you need, e.g. 'a single complete runnable function with type hints and a docstring, no surrounding explanation']"
Examples: "[at least one concrete input and its exact expected output, written out literally]"
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
