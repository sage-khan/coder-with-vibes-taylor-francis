# Anti-pattern self-audit prompt

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.31

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Context, Instruction, Rules, Examples. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Context: "[paste Chapter 31's symptom/root-cause/mitigation table]"
Instruction: "Audit [project] against this list of anti-patterns. For each one, mark it present, partially present, or genuinely absent, and cite the specific file or configuration that supports your judgment."
Rules: "Don't mark something absent just because you didn't check for it."
Examples: "A usable answer names the file and the line: `God Directory: src/utils/ holds 34 unrelated modules including the payment retry logic.` An unusable one says `there may be some organizational issues.`"
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
