# Loop-engineered generate-test-fix prompt

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.15

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Instruction, Rules, Format. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Instruction: "Write [the function/script], then run it against the tests I've given you. If any test fails, read the actual failure output, make one targeted change in direct response to it, and rerun the full test suite again. Repeat this cycle until every test passes or you hit [N] attempts, whichever comes first."
Rules: "One change per cycle. Never edit a test to make it pass. If two cycles in a row produce the same failure, stop and say what you think is actually wrong instead of trying a third time."
Format: "After each cycle, state which test failed, what you changed, and why you believe that specific change addresses that specific failure, before moving to the next cycle."
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
