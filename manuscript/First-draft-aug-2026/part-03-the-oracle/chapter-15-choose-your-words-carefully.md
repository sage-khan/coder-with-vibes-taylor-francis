# Chapter 15: Choose Your Words Carefully
**Gist:**
- *Zero-shot, few-shot, and chain-of-thought are real, citable techniques (Brown et al., Wei et al.), not just vibes about "asking nicely."*
- *CIPFE, Context/Instruction/Persona/Format/Examples, built out as a full worked prompt, start to finish, not just named.*
- *A vague prompt and a fully-specified one don't differ in style. They differ in whether the model is guessing or actually working the problem you meant.*
- *Loop engineering names what ReAct becomes at scale: an ordinary `for`/`while` loop, except the body is reasoning and tool use instead of arithmetic, repeated until the output is actually good enough.*

> "The difference between the almost right word and the right word is really a large matter, 'tis the difference between the lightning-bug and the lightning." - Mark Twain, letter to George Bainton, 1888

Inigo Montoya makes the same point in nine words instead of Twain's twenty, every time Vizzini says "inconceivable" about something that has just conceivably happened: "You keep using that word. I do not think it means what you think it means." Getting a word almost right is not a partial success. It sends the whole request somewhere you never intended, confidently, and leaves you arguing with the result instead of with the phrasing that caused it. A prompt behaves this way considerably more often than people assume. The difference between a vague request and a precise one is not a matter of style. It is frequently the difference between a genuinely useful answer and a fluent, confident, wrong one. My wife would often tell me that it wasn't what I said that caused the occasional fights we had, it's how I said it. Believe it or not, the same holds for a language model. Try the same request on an uncensored one sometime and you will be surprised by how much of what you thought was the model's judgment was really just your own phrasing coming back at you.

### Say What You Mean

Four of these techniques are worth knowing as real, citable research rather than vibes about "asking nicely."

**TABLE 15.1: Citable Prompting Techniques**

| Technique | Function | Source |
|---|---|---|
| Zero-shot | Asks a model to do a task with no examples at all, relying purely on its general training, "write a function that validates an email address." Works reasonably well for common, well-represented tasks, considerably less well for anything unusual or specific to your own codebase's conventions | General prompting practice |
| Few-shot | Shows the model one or more worked examples of the exact input-output pattern you want before asking it to continue the pattern itself | Brown, Mann, Ryder et al. (2020), demonstrating capabilities a zero-shot prompt alone couldn't reliably reach |
| Chain-of-thought | Explicitly asks the model to reason through intermediate steps before producing a final answer, "think through this step by step before giving your final answer," giving it room to correct itself mid-reasoning instead of committing to a first plausible-sounding answer immediately | Wei, Wang, Schuurmans et al. (2022), showing measurably improved performance on tasks requiring actual multi-step reasoning rather than pattern recall |
| ReAct (Reason plus Act) | The model alternates explicit reasoning steps with concrete actions, a tool call, a file read, a search, observes the real result each action produces, and folds that observation into its next reasoning step before deciding what to do next | Yao, Zhao, Yu et al. (2022) |

ReAct belongs alongside the other three specifically because it's the mechanism an agentic tool is actually running on when it isn't just answering a question, it's using a tool, checking the result, and deciding what to do next. It's worth knowing where that pattern actually comes from: not a specific vendor's proprietary trick, but a citable, peer-reviewed technique any harness can implement, and the reason an agent that checks its work as it goes tends to recover from a wrong turn considerably better than one committed to a single, unverified chain of reasoning. There's also a name for what happens once you stop treating that single reason-act-observe cycle as one clever step, and start treating the whole repeated cycle as the actual design of the system.

You already know the underlying mechanism, because you've been writing it since your first `for` loop: a `for` loop repeats a fixed number of times, a `while` loop repeats until some condition changes, a `do-while` loop guarantees at least one pass before it ever checks. Loop engineering is that exact same idea, scaled up from a control structure buried inside one function into the organizing principle behind an entire workflow, a system that gets better through repeated cycles of execution, evaluation, and adjustment rather than trying to get everything right in a single pass. Each cycle uses whatever the previous cycle actually learned to inform the next one, which is the whole difference between iteration as a way of repeating something and iteration as a way of improving it.

Picture an agent given the job of writing and debugging a piece of Python code. The weak version of that agent generates the code once, ships it, and hopes. The loop-engineered version writes the code, runs it, reads exactly what the interpreter or the test suite says went wrong, revises the implementation in direct response to that specific failure, and reruns the whole cycle until the tests pass or it hits a stopping condition you defined up front, which is the same discipline Chapters 8 and 9 already asked you to apply by hand, now written as the loop it actually always was:

```python
while tests_fail:
    generate_or_modify_code()
    run_tests()
    analyze_feedback()
```

The only real difference between that and a loop in any ordinary program is what's happening inside the body. Here, each pass is an act of reasoning, judging what went wrong, choosing what to try next, deciding whether the new attempt is actually better, instead of a fixed arithmetic step. That's loop engineering in one sentence: iteration doing the work of learning and correction, not just repetition.

None of this is a concept AI agents invented, even though the term itself is recent. Structured programming has leaned on `for`, `while`, and `repeat-until` constructs to execute an operation repeatedly until a goal is reached since long before anyone had a language model to prompt (Busbee & Braunschweig, n.d.), and control theory and cybernetics established feedback loops as the actual mechanism behind self-correction and stability in a system, mechanical or otherwise, decades earlier still (IEEE Technology Navigator, n.d.). "Loop" earned its own entry in a genuine academic lexicon on software's cultural history back in 2008, well before "AI agent" was a phrase anyone used casually (Hou Je Bek, 2008). Loop engineering, in an agentic system, is that same classical feedback loop, just built out of reasoning, tool calls, and evaluation instead of sensors and actuators.

> **PIT STOP:** take a piece of code you already have, or ask an agent to generate something small enough to break on purpose, that currently fails a test or produces the wrong answer. Run one full loop-engineering cycle yourself, by hand: read the actual failure message, make one specific change directly in response to it, rerun it, and write down what changed between your first attempt and your second. Notice how much more targeted the second attempt was than a plausible first guess would have been.

Several named frameworks exist for exactly this, and they are worth knowing by name because you will run into them: CO-STAR (Context, Objective, Style, Tone, Audience, Response), which came out of a Singapore GovTech competition and is the most widely taught; CRISPE, which leans hard on persona and on asking for alternatives rather than one answer; RTF (Role, Task, Format), the minimal version that is genuinely enough for most one-off questions; and RISEN, built for multi-step work where the sequence and the constraints matter more than the tone. Read them side by side and they are all saying the same thing in different orders.

The arrangement I actually use is my own, and I will say so plainly rather than dress it up as a standard. Call it CIPFE: Context, Instruction, Persona, Format, Examples. Examples sits at the end because it is the piece I most often catch myself skipping, and it is the piece that does the most work. Use whichever of these five you will actually remember under deadline pressure; the names are scaffolding, the pieces are the point. It's worth seeing the whole thing built out, start to finish, rather than described in the abstract, because a prompting chapter that never shows a full prompt has skipped the entire point.

Here is a genuinely weak prompt, the kind that produces exactly the kind of confidently wrong output this book keeps warning about: "write a Python function to process user data." Nothing here tells the model what "process" means, what shape the data is in, what should happen on bad input, or what the caller actually expects back. The model will guess, plausibly and confidently, and there is a real chance its guess is nothing like what you needed.

> "Out beyond ideas of wrongdoing and rightdoing, there is a field. I'll meet you there." - Rumi, trans. Coleman Barks

Here is the same request rebuilt through CIPFE. Context: "This function is part of a small internal tool that imports a CSV of employee records, each row containing name, email, and start date, and needs to prepare them for insertion into a Postgres database." Instruction: "Write a Python function that validates each row, rejecting any row with a malformed email address or a start date in the future, and returns two lists, valid rows and rejected rows with a reason for each rejection." Persona: "Write it the way a careful senior engineer would, favoring explicit error messages over silent failures." Format: "Return a single, complete, runnable Python function with type hints and a docstring, no surrounding explanation." Examples: a short sample input row and the exact expected output shape for both a valid and an invalid case, written out literally in the prompt. Read that whole prompt once more against the one-line version above it. The model isn't guessing anymore. It has the actual shape of the problem, the actual failure conditions that matter, the actual tone you want, the actual format you'll immediately be able to use, and a concrete example anchoring what "correct" looks like.

None of this is actually a new skill invented for prompting a model. Edward T. Thompson, Reader's Digest's editor-in-chief for nineteen years, wrote a short essay in 1979 for International Paper's "Power of the Printed Word" series called "How to Write Clearly," aimed at people writing memos and reports for other people, decades before anyone had a language model to prompt. His advice reads almost like an early draft of CIPFE: outline before you write, know who you're actually writing for, avoid jargon, use word combinations your reader already recognizes, and prefer concrete, immediately visualizable words over abstract ones. The overlap isn't a coincidence. A model, like a busy human reader, cannot ask you a clarifying question mid-sentence, and it will fill an ambiguous gap with its own best guess rather than pause and wait for you to notice the gap exists. Writing clearly for a model and writing clearly for a person you're not in the room with turn out to be close to the same discipline, aimed at two different kinds of reader who share the same limitation: neither can read your mind, only your words.

> **PIT STOP:** take the very next real prompt you were about to type into an AI agent, stop, and rewrite it through all five CIPFE letters before sending it. Compare the two versions side by side before you decide the extra thirty seconds wasn't worth it.

This is not extra work for its own sake. It is the direct, practical cost of skipping precisely what Chapters 8 and 9 already warned you about: a vague instruction to an AI agent produces a confidently plausible answer to a question you didn't quite ask, and the gap between those two things is where production incidents, over-architected solutions, and quietly wrong data all come from.

---

## DRILL

**Objective:** Rewrite a genuinely vague prompt into a full CIPFE prompt and observe the actual difference in output quality.

**Manual Drive:** Take a real task you need done, write the laziest, vaguest one-line prompt you can honestly imagine yourself typing under time pressure, and run it against an AI agent. Then rebuild the same request fully through Context, Instruction, Persona, Format, and Examples, and run that version too.

**Verification:** Compare both outputs against your actual requirements, in writing, line by line. Identify at least two specific things the vague prompt got wrong or left ambiguous that the CIPFE version got right.

**Auto Cruise:** Ask the AI agent itself to critique the difference between the two prompts it was given, and check whether its self-assessment of what made the second prompt better matches your own analysis.

**Stretch:** Take the same CIPFE prompt and add an explicit chain-of-thought instruction, asking the model to reason through edge cases before writing the final function, and compare whether the resulting code actually handles more edge cases than the version without it.

---

## NOTES

1. Brown, Mann, Ryder et al. (2020), "Language Models are Few-Shot Learners," arXiv:2005.14165.
2. Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E., Le, Q., and Zhou, D. (2022), "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models," NeurIPS, DOI: 10.52202/068431-1800.
3. Thompson, E. T. (1979), "How to Write Clearly," International Paper Company, "Power of the Printed Word" series; archived in the ERIC database, document ED236588.
4. Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., and Cao, Y. (2022), "ReAct: Synergizing Reasoning and Acting in Language Models," ICLR 2023, arXiv:2210.03629.
5. Mark Twain's "lightning-bug and the lightning" line comes from a letter to George Bainton dated October 15, 1888, printed in Bainton's *The Art of Authorship* (1890); Twain himself credited the core wordplay to an earlier quip by humorist Josh Billings, circa 1869, and used his own variant again in a 1901 speech to New York's St. Andrew's Society.
6. Hou Je Bek, W. (2008). Loop. In M. Fuller (Ed.), *Software Studies: A Lexicon* (p. 179). MIT Press. https://direct.mit.edu/books/edited-volume/1924/chapter/52862/Loop (accessed 2026-08-07 15:20).
7. Busbee, K., & Braunschweig, S. (n.d.). 5.1: Iteration control structures. In *Programming Fundamentals*. Engineering LibreTexts. https://eng.libretexts.org/Bookshelves/Computer_Science/Programming_and_Computation_Fundamentals/Programming_Fundamentals_(Busbee_and_Braunschweig)/05:_Loops/5.01:_Iteration_Control_Structures (accessed 2026-08-07 15:20).
8. IEEE Technology Navigator. (n.d.). Feedback loop. IEEE. https://technav.ieee.org/topic/feedback-loop (accessed 2026-08-07 15:20).
9. *The Princess Bride* (1987), directed by Rob Reiner, based on William Goldman's 1973 novel. The line is Inigo Montoya's, to Vizzini.
10. Rumi, J. (13th century). Rendered by Coleman Barks in *The Essential Rumi* (1995). Barks works from earlier English translations rather than the Persian directly, so this is a poetic rendering rather than a literal translation.
