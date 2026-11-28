# Debugging root-cause prompt, One Shot discipline

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.23

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Context, Instruction, Rules. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Context: "[paste trace/metrics]"
Instruction: "Here is a structured trace and the relevant metrics for a performance problem. Do not propose a fix yet. First, state your single best hypothesis for the root cause based only on this evidence, and what specifically in the data supports it."
Rules: "Only after I confirm or correct your hypothesis, propose the minimal fix that addresses it."
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
