# Governance/permission-audit prompt

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.17

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Context, Instruction, Format. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Context: "[paste config/environment files]"
Instruction: "List every credential, API key, and permission scope that an AI agent working on [project] currently has access to. For each one, state whether its actual scope matches the narrowest set of actions the agent's current tasks require, or whether it's broader than necessary."
Format: "Flag anything you'd classify as overprivileged, the way an over-scoped Railway or database token was the root cause in the Cursor/PocketOS incident."
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
