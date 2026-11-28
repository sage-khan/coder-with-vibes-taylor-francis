# Security-hardening audit prompt

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.10

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Instruction, Format, Rules, Examples. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Instruction: "Audit the following code for OWASP Top 10 web vulnerabilities and OWASP Top 10 for LLM Applications risks: [paste code]."
Format: "For each finding, state the specific vulnerability class, the exact line or pattern responsible, a concrete exploit scenario (not just the vulnerability's name), and the minimal patch that closes it without changing legitimate behavior."
Rules: "Do not report a finding you can't point to a specific line for."
Examples: "A good finding reads: `HIGH: raw string interpolation into SQL at db/reports.py:88. A crafted date parameter reaches the query unescaped. Use a parameterized query.` A bad one reads: `The database code could be more secure.` Give me the first kind."
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
