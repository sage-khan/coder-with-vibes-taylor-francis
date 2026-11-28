# Database decision-table prompt

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.20

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Context, Instruction, Format, Examples. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Context: "[describe the actual shape, relationships, and access patterns of your data]"
Instruction: "Walk through the decision table from Chapter 20 explicitly: does this data need relational transactions, a flexible/nested schema, pure key-value speed, large-scale analytics, graph relationships as the actual product, or embedding-based similarity search?"
Format: "State your recommendation and explicitly rule out at least one alternative with a specific reason, not just 'it's less common.'"
Examples: "One row done properly: `Postgres with a JSONB column | Feed items whose shape varies by source, sitting alongside relational feeds and subscribers | Loses the cross-document joins a dedicated document store would give you.`"
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
