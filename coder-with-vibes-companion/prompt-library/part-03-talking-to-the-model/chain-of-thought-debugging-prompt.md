# Chain-of-thought debugging prompt

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.15, Ch.23

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Instruction, Context, Format. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Instruction: "Think through this step by step before giving your final answer."
Context: "[paste the actual trace/log/metric]"
Format: "First, list every hypothesis this evidence is consistent with. Second, for each hypothesis, state what additional evidence would confirm or rule it out. Third, only then, state your single best hypothesis and why it beats the alternatives."
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
