# The Art of the README

Chapter 11 ("The Room of Requirement") states the rule directly: exactly one `README.md`, at the root of a project, and nowhere else, readable by a stranger in under a minute. This guide is the depth that rule didn't have room for in the chapter itself: what actually goes in that file, in what order, and why, drawn from the small handful of resources that are genuinely worth reading on this rather than a generic listicle.

## Read these directly, not just this summary

Four sources are worth your own time, not just this guide's compression of them:

- **Make a README** (makeareadme.com), maintained by Danny Guo, free and open source. Less a template, more a teaching guide: what each section is for and why, with a plain checklist you can hold your own README against.
- **The Art of README** (github.com/noffle/art-of-readme), written by Stephen Whitmore (noffle), a well-known contributor to the Node.js and Beaker Browser/Dat open-source communities. The single best short read on this topic. Its core idea, cognitive funneling, is worth understanding on its own terms, not just as a section order to copy (see below).
- **Standard README** (github.com/RichardLitt/standard-readme), a formal specification originating from a discussion at the `feross/standard` project, with an actual linter and generator if you want your README checked programmatically rather than by eye.
- **GitHub's own documentation on READMEs** (docs.github.com, "About READMEs"), the primary source for the mechanical rules: where GitHub actually looks for the file, the 500 KiB truncation limit, and why relative links matter more than they seem to.

## The one idea worth keeping if you keep nothing else

The Art of README's real contribution is a specific idea called cognitive funneling: order your sections from broadest to narrowest, so a reader can stop reading the moment they have enough information to make their own decision, rather than being forced through the whole document to find the one fact they actually needed. A reader deciding "is this worth my time" needs the name and the one-line description. A reader who's already decided and wants to try it needs Usage next, before Installation, because seeing what the thing actually does is what earns the five minutes an install step is about to cost them. A reader building on top of your project needs the API details. A reader worried about legal exposure needs the license, and needs it visible without digging. Every section past the point where a given reader has their answer is a section that reader never had to read, and that's the entire design goal, not an accident of formatting.

**TABLE: A README's Natural Order**

| Section | What it's for | Why it sits here |
|---|---|---|
| Name and one-line description | Answer "what is this" in one sentence, in plain language, no jargon a stranger wouldn't already know | The first, and sometimes only, thing a reader sees before deciding whether to keep reading at all |
| Usage / demo | A real, working code example or a screenshot showing the thing actually doing what it claims | A reader deciding "is this worth using" is asking that question in about thirty seconds; showing it working answers it faster than describing it |
| Installation | The exact commands, assuming a genuinely new user, not someone who already knows your stack | Comes after usage on purpose: a reader who isn't sold yet shouldn't have to read setup instructions for something they may not want |
| Configuration / API details | Function signatures, parameters, environment variables, anything a reader integrating the project actually needs | Only the reader who's already committed needs this; burying it before usage costs everyone else time for no reason |
| Contributing | How to file an issue, submit a PR, run the test suite locally | Scoped to the reader who wants to change the project, not just use it |
| License | What you're actually allowed to do with this, stated plainly | Standard-readme's own guidance places it prominently and early rather than buried at the bottom specifically so it's never a surprise |
| Background (optional) | Why this exists, what problem it was actually built to solve, any context a reader needs to understand a non-obvious design choice | Optional because it's the section most readers skip; keep it short and put it last for exactly that reason |

## Common mistakes worth naming directly

No README at all is the most common failure and the most expensive one: it forces a reader to reverse-engineer your intent from source code instead of reading a sentence that would have told them directly, and a project with no README reads as abandoned or unmaintained whether or not that's actually true. A README that's all badges and no working example is nearly as bad, since a shield.io badge tells a reader nothing about whether the project solves their actual problem. Writing installation instructions for yourself instead of a genuinely new user is a subtler version of the same mistake, you already know the prerequisites, so it's easy to silently assume the reader does too. And a README that never gets updated once the project changes underneath it is worse than no README at all, because it actively lies to the next reader, human or AI agent, who trusts what it says over what the code actually does.

That last point connects directly to Chapter 12's own four-part harness: a project's `README.md`, `CLAUDE.md` (or equivalent rule file), `MEMORY.md`, and `CONTEXT.md` are different documents answering different questions, but they share one property that matters more than their individual content. A stale one is actively worse than an absent one, because it gets trusted by default. Treat updating the README as part of the same discipline this whole book has been arguing for around every other kind of documentation: written by hand, kept honest, checked against the actual current state of the project rather than left to describe a version of it that no longer exists.

## A five-minute test, not a checklist to admire

Find a project of yours right now, ideally one you haven't looked at in a few weeks, and time how long it takes a genuine stranger, or an AI agent with no prior context on the project, to answer three questions using only the README: what does this do, how do I run it, and what am I allowed to do with it. If the answer is more than a few minutes, or if any of the three answers required opening the source code, that's this whole guide's argument made concrete, and it's fixable in an afternoon.
