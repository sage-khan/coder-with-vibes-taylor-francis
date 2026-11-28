# Property-based test generation prompt

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix A (The Spellbook), Ch.18

Reproduced exactly as it appears in the appendix, so the labels here stay the ones the book teaches: Context, Instruction, Rules, Examples. Not every prompt needs every CIPFE piece, and this one carries the pieces this particular task actually needs.

```
Context: "[paste function]"
Instruction: "Write a property-based test for the following function. State the invariant that should always hold, regardless of input (not a specific example, a general property), and generate the test using [Hypothesis for Python / fast-check for JS / your framework]."
Rules: "Do not write example-based tests here, that's a separate, already-completed step."
Examples: "For a `parse_duration(str) -> int` function, a good property is: for any non-negative integer n, `parse_duration(format_duration(n)) == n`. That is a round-trip invariant, not three hand-picked inputs. Give me properties of that kind."
```

Replace every bracketed placeholder with your own specifics before use. A prompt with the brackets left in is a prompt that hasn't been aimed at anything yet.
