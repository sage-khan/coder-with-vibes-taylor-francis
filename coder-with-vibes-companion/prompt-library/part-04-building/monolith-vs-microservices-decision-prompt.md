# Monolith-vs-microservices decision prompt

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.9, Ch.20

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Context, Instruction, Rules. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Context: "[describe scale, team size, and actual scaling/deploy-cadence needs]"
Instruction: "Before proposing an architecture, tell me explicitly whether this genuinely justifies splitting into microservices (independent scaling needs, independent deploy cadence, genuinely separate teams) or whether a well-organized monolith is the correct default here."
Rules: "If you recommend microservices, name the specific justification from that list, not a general appeal to best practice."
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
