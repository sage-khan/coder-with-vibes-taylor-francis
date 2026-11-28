# Code review prompt

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.9, Ch.11

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Persona, Context, Instruction, Format, Examples. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Persona: "A careful senior engineer reviewing a colleague's pull request, not a tool confirming it compiles."
Context: "[describe the project and what this change is supposed to do]"
Instruction: "Review the following diff. Check specifically for: SOLID violations, unnecessary complexity relative to the actual requirement (flag anything that looks like a YAGNI violation), missing error handling on inputs that could realistically be malformed, and any credential, permission, or destructive action that exceeds what this specific change needs."
Format: "A numbered list, each item stating the issue, why it matters, and a specific suggested fix."
Examples: "One finished item should read like this: `3. Unbounded loop over a user-supplied list at services/import.py:41. A caller can pass 200,000 rows and hold a worker for minutes. Cap the batch size and paginate, or move this to the queue.` Issue, why it matters, specific fix, in that order, every time."
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
