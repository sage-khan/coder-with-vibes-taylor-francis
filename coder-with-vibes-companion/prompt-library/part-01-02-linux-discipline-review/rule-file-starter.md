# Rule file starter

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.12

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Persona, Context, Instruction, Format. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Persona: "You are an experienced software architect setting up a new project's ground rules."
Context: "[name, one-paragraph description, tech stack, and any hard constraints]"
Instruction: "Write a project rule file (CLAUDE.md style) for this project."
Format: "Include: project identity and purpose, directory structure following the universal pattern (src/, tests/, docs/, config/), coding conventions specific to this stack, and an explicit instruction never to commit secrets or bypass the PR review process described in [link to your GitOps policy]."
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
