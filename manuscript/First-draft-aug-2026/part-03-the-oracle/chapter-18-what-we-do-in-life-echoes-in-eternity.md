# Chapter 18: What We Do in Life Echoes in Eternity

**Gist:**
- *TDD and BDD applied to AI-assisted work flip the usual order: the test defines "correct" before the agent ever writes the implementation.*
- *Property-based testing catches the edge cases neither a human nor an AI agent reliably thinks to hand-write as examples.*
- *Treat AI-generated code exactly like a junior developer's PR you respect but don't yet fully trust, never merge on "it compiled and the happy path worked."*
- *Asking a model to check its own work, or a second model to check the first one's, is a real technique with a real name, LLM-as-a-judge, and a real, documented failure rate you need to know before you lean on it.*

> "What we do in life echoes in eternity." - Maximus, Gladiator (2000)

Maximus says it to men about to fight and probably die, and it lands because it is about consequence, not comfort. What you do echoes forward, whether or not you're still there to see the echo. Untested code obeys exactly the same rule. It doesn't announce itself as broken the moment it ships; it sits quietly in production, doing something subtly wrong, until it surfaces months later as a production incident or a security hole that gets traced back to a decision nobody remembers making. The arena where that outcome actually gets decided is the test suite, written or skipped, at the moment the code was new, not the sprint demo where everyone nodded because the happy path worked on a shared screen.

### Trust, Then Verify

Test-driven development, applied to AI-assisted work, flips the usual order in a way that's specifically useful here: write the test for what the code should do before the AI agent writes the implementation, so the definition of "correct" exists independently of whatever the agent happens to produce, rather than being reverse-engineered from its output after the fact. Behavior-driven development extends the same idea into plain-language scenarios, "given a user with an expired session, when they request a protected resource, then they should receive a 401 and be redirected to login," which double as both a test specification and a piece of documentation a non-engineer stakeholder could actually read and confirm matches what they meant. Property-based testing goes a step further still: instead of hand-writing individual example inputs, you specify a property that should always hold, "sorting a list, then sorting it again, should produce the same result as sorting it once," and a testing framework generates a large number of varied, often adversarial inputs automatically, checking that the property survives all of them, which catches edge cases no human, or AI agent, reliably thinks to write by hand.

> **PIT STOP:** pick the smallest function in a project you own and write its test first, before touching the function itself. Run the test and watch it fail. That failure is the part people skip, and it is the only proof you have that the test is testing anything at all.

Here is what that actually looks like as real code rather than a description. Say an agent has just handed you a `parse_date` function. The example-based test you would write by hand looks like this:

```python
def test_parse_date_examples():
    assert parse_date("2024-02-29") == date(2024, 2, 29)
    assert parse_date("2024-13-01") is None
```

Both assertions pass. You feel reasonably confident, and you are wrong, because you have confirmed exactly the two cases you already had in mind. The property-based version asks a different question entirely:

```python
from hypothesis import given, strategies as st

@given(st.dates())
def test_parse_date_roundtrips(d):
    assert parse_date(d.isoformat()) == d

@given(st.text())
def test_parse_date_never_raises(s):
    parse_date(s)  # returns a date or None, but never explodes
```

Those eight lines generate hundreds of inputs on every run: leap years, month boundaries, year zero, dates in the far future, and, from the second test, arbitrary garbage strings including empty ones, unicode, and strings that look almost like dates but aren't. The first time I ran something close to this against an agent's date parser, it failed on `"2024-02-30"`, which the function accepted and silently rolled forward to 1 March. Every hand-written example I would have thought to write had passed.

Run both against a function an agent just wrote and it is not redundant. The example test proves the obvious cases work. The property test asks whether the function holds up under pressure it was never explicitly handed, which is exactly the pressure production applies and a hand-written test suite does not. Neither one replaces the other, and skipping the second is how a function that passes every test you wrote still fails on the first real input nobody anticipated.

> "Extraordinary claims require extraordinary evidence." - Carl Sagan, Cosmos, 1980

The right mental posture toward AI-generated code, stated plainly, is to treat it exactly like a pull request from a junior developer you respect but don't yet fully trust: read it, run it, question anything that looks clever without an obvious justification, and never merge purely because it compiled and the happy path worked in a quick manual check. Gao, Tahir, and Liang (2025), in their systematic survey of bug patterns specifically in AI-generated code, catalogue exactly the kinds of failures this posture is meant to catch, patterns that recur across models and contexts rather than one-off flukes, which is precisely why a systematic testing discipline, not vigilance alone, is what actually closes the gap.

Everything this chapter has covered so far tests code an AI agent wrote once. A related but genuinely distinct discipline, agent evaluation, tests the agent's own ongoing behavior across repeated runs, and it's worth knowing the difference rather than assuming your test suite already covers it. Wolfe (2026), writing at Deep (Learning) Focus, lays out the actual shape of that discipline: define what success on a task concretely looks like before you measure anything, build a small, realistic set of tasks the agent will actually be tested against rather than one you invented in five minutes, and configure graders, code-based checks where the output has a verifiable right answer, model-based judges where it doesn't, to score each run automatically rather than eyeballing transcripts by hand. Griciunas (2025), writing at SwirlAI, frames the same discipline as a loop rather than a one-time setup: prototype, define metrics, build evals, run them against a proof of concept, watch real user behavior and production observability once it ships, and feed failing evals straight back into the next round of prompt or harness changes, closing the loop rather than treating evaluation as a step you finish once and move on from. Neither of these replaces the property-based and behavior-driven testing this chapter has already taught. A property-based test asks whether a specific function behaves correctly; an eval asks whether the agent, across a whole realistic task set, is still behaving the way it did last week, a question no single unit test can answer on its own.

The "model-based judges" Wolfe's framework mentions in passing deserve a real name and a real amount of skepticism, because you'll reach for this technique constantly once you know it exists, and it's genuinely useful right up until you trust it more than it's earned. Asking a model to grade its own output, or asking a second, separate model call to grade the first one's, is a documented technique called LLM-as-a-judge, and Zheng, Chiang, Sheng et al. (2023), introducing it formally alongside the MT-Bench and Chatbot Arena benchmarks, found something worth taking seriously before you lean on it: a strong model's judgments agree with human preference roughly as often as two different human judges agree with each other, which sounds reassuring until you read the rest of the paper, because the same judges carry specific, named biases. Position bias favors whichever answer appears first in the prompt. Verbosity bias favors the longer answer even when it isn't the better one. Self-enhancement bias means a model rates its own output, or output from a model in its own family, more favorably than an equally good answer from somewhere else, which is exactly the failure mode you'd hit asking Claude to grade Claude's own homework with no second opinion involved. A later, considerably larger study, Norman, Rivera, and Hughes (2026), evaluated twenty-one judge models from nine different providers against roughly 541,000 individual judgments and reached a blunter conclusion the paper's own title states directly: reliability without validity, meaning a judge model can be highly consistent, giving the same score to the same answer run after run, while still being wrong about which answer is actually better, and consistency is not the same property as correctness no matter how stable the score looks. The practical rule that falls out of both papers is the same one Appendix A's SCRIPT framework already builds in as its Test step: use a model to check a model's work, because it catches real mistakes a human reviewing quickly would also miss, but never let an AI grading its own output, or a same-family sibling grading it, be the last check before something ships. A second, independent verification, a different model, a property-based test, a human who actually reads the diff, is what a judge model's own documented blind spots make necessary, not optional.

None of this disappears once the code ships and everyone's attention moves to the next feature. That's the chapter's actual title, restated directly rather than left as a clever reference: what you do, or fail to do, in the test suite echoes forward, as a production bug six months from now, as a security incident a year from now, as technical debt someone else inherits without ever knowing you made the choice that produced it. The arena is now, while the code is new and the context is still fresh in your head, not later, when it's considerably more expensive to find out.

---

## DRILL

**Objective:** Write a property-based test for a function an AI agent generates, and use it to find an edge case a hand-written example test would have missed.

**Manual Drive:** Ask an AI agent to write a small, non-trivial function (a date parser, a discount calculator with several rules, anything with real edge cases). Write a hand-written unit test covering the obvious cases, confirm it passes. Then write a property-based test expressing an invariant the function should always satisfy, and run it against the same implementation.

**Verification:** If the property-based test finds a failing case, document exactly what input broke the function and why the hand-written test missed it. If it doesn't find one on the first try, deliberately narrow or sharpen the property until it does, since a property-based test that never fails on AI-generated code is worth being suspicious of.

**Auto Cruise:** Ask the same AI agent to fix the function based on the property-based test's failing case, then rerun both tests to confirm the fix actually holds.

**Stretch:** Rewrite the same function's specification as a behavior-driven scenario in plain language, and show it to someone with no programming background to confirm they can actually understand what the function is supposed to guarantee.

---

## NOTES

1. Gao, Tahir, Liang (2025), "A Survey of Bugs in AI-Generated Code," arXiv:2512.05239.
2. Wolfe, C. R. (2026), "Agent Evaluation: A Detailed Guide," Deep (Learning) Focus, cameronrwolfe.substack.com (accessed 2026-08-07 15:20).
3. Griciunas, A. (2025), "Evaluation Driven Development for Agentic Systems," SwirlAI, newsletter.swirlai.com (accessed 2026-08-07 15:20).
4. Zheng, L., Chiang, W.-L., Sheng, Y. et al. (2023), "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena," *NeurIPS 2023*, arXiv:2306.05685.
5. Norman, J. D., Rivera, M. U., Hughes, D. A. (2026), "Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias," arXiv:2606.19544.
6. *Gladiator* (2000), directed by Ridley Scott, DreamWorks Pictures and Universal Pictures. The line is Maximus's, addressed to his cavalry before the opening battle.
7. Sagan, C. (1980). *Cosmos*, episode 12, "Encyclopaedia Galactica." The formulation restates a principle earlier expressed by Laplace and by Marcello Truzzi, and is now generally known in Sagan's wording.
