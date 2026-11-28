# Chapter 29: With Great Power

**Gist:**
- *AI-code copyright, the nuanced real answer: meaningful human authorship on top of AI output can be protected, pure AI output generally can't.*
- *Permissive versus copyleft licensing, known before you build a business on a dependency, not discovered as an unpleasant surprise.*
- *The open-source commons that trained the models this book teaches you to use was built by real people; a commons nobody maintains stops being a commons.*
- *A question upstream of "who owns the output": was training the model on your code lawful in the first place. That question is still, genuinely, unresolved in active litigation as this book goes to print.*
- *RAIL, a newer license family built specifically for AI models rather than plain code, adds usage restrictions on top of open access, and it isn't "open source" by the traditional definition even though it looks like it at a glance.*

> "We shape our tools, and thereafter our tools shape us." - John M. Culkin

Uncle Ben's line gets quoted so often it's easy to forget it's actually a precise engineering statement, not just a moral one: capability without responsibility isn't a lesser version of power, it's a liability waiting for the moment it matters. AI-assisted development has handed an enormous number of people real capability very quickly, and the responsibility side of that equation, copyright, licensing, and the health of the communities whose code trained these models in the first place, has lagged well behind the capability, which is exactly the gap this chapter is about.

### The Ethical Question

Copyright over AI-generated code is genuinely more nuanced than either the "it's all fine" or "none of it's protectable" camps usually claim, and the honest, current answer sits between them, and it isn't this book's own interpretation, it's the US Copyright Office's own stated position. Portions of a work that reflect real human authorship, meaningful selection, arrangement, and modification of what an AI agent produced, can generally still be protected, the human's creative contribution is what's actually being protected, not the underlying generation process. Output that is purely, mechanically AI-generated with no meaningful human authorship contributed on top of it generally cannot be, under the reasoning that copyright protects human creative expression specifically, not the mechanical output of a tool acting alone. The Office's own March 2023 policy statement drew exactly this line, and its handling of the graphic novel *Zarya of the Dawn* is the clearest real test case: the Office upheld the human author's copyright over the work's text and her own selection and arrangement of its panels, while specifically declining to extend that protection to the individual images Midjourney had generated, on the grounds that those images lacked sufficient human authorship on their own. This has real practical consequences for anyone building a product on AI-generated code: knowing which parts of your codebase reflect genuine human decision-making, as opposed to unreviewed AI output accepted wholesale, isn't just good engineering discipline, per Part II, it may also be the actual line determining what you can meaningfully claim ownership over at all.

Everything in the previous paragraph assumes a question even further upstream has already been settled, and it hasn't been. Before you can ask who owns AI-generated output, there's a harder, still-open question: was training the model on the underlying copyrighted material lawful in the first place. That question is not resolved, and this book won't pretend otherwise by picking a side its own author can't actually back with a final ruling. *Doe v. GitHub*, a consolidated class action against GitHub, Microsoft, and OpenAI, alleges that Copilot was trained on millions of public repositories and can output code substantially similar to specific licensed work, stripped of the license notices and attribution those licenses actually required, and as of this writing the case has reached the Ninth Circuit on a narrower procedural question, whether reproducing a work in a functionally identical but not byte-identical form still triggers liability under the DMCA's copyright-management-information provisions, with the broader fair-use question still unresolved beneath it. *The New York Times v. Microsoft and OpenAI*, filed in December 2023 and still in active discovery as this book goes to print, is the most closely watched version of the same underlying question applied to text rather than code: the Times alleges ChatGPT can reproduce its own reporting closely enough to substitute for a subscription, and whether training a model on copyrighted journalism at all counts as fair use is the single question the case exists to answer, for an entire industry, not just for the Times. Neither case has a final answer yet. The honest position this book can actually take is the one it's taken from Chapter 1 onward: know that the question is open, don't treat either side's confident public messaging as settled law, and build with the awareness that the ground you're standing on here is still, genuinely, moving.

> "To make peace with an enemy, one must work with that enemy, and that enemy becomes your partner." - Nelson Mandela, Long Walk to Freedom

Open-source licensing deserves the same concrete treatment this book has given everything else, rather than a vague gesture at "check the license."

**TABLE 29.1: License Families**

| License family | Requirement |
|---|---|
| Permissive | Preserve attribution; otherwise use, modify, and redistribute freely, including inside a closed, proprietary product (MIT, Apache 2.0, BSD) |
| Weak copyleft | Modifications to the licensed library itself stay open, but code that merely links against it can stay closed (LGPL) |
| Strong copyleft | Any derivative work, including one that links against the licensed code, must itself be distributed under the same license (GPL) |
| Network copyleft | Extends strong copyleft to cover software offered as a network service, closing the loophole where a modified copyleft program never gets "distributed" at all because users only ever reach it over the network (AGPL) |
| Responsible AI License (RAIL) | Open access to a model's weights, plus binding usage restrictions (no use for specific harmful purposes) layered on top; not "open source" under the traditional Open Source Initiative definition despite the resemblance (the licenses behind BLOOM, Stable Diffusion, and Whisper) |

Permissive and copyleft solve the problem plain code licensing has solved for decades: can this code end up inside a closed product without a fight. RAIL is worth knowing specifically because it's newer, increasingly common for the AI models themselves rather than the code around them, and easy to mistake for a normal open license at a glance, since it's usually free, usually redistributable, and usually sits right next to a model's weights on a hub like Hugging Face; the restriction only becomes visible once you actually read what you clicked "accept" on before the download started. Knowing which category a dependency, or a model, falls under, before you build a business on top of it, is not a legal formality to skip past. It's the difference between a real strategic choice and an unpleasant surprise months into a project.

> **PIT STOP:** list the three dependencies your current project relies on most heavily and look up the actual license of each one. Not what you assume it is. What the LICENSE file says. Most developers discover at least one surprise doing this.

Community health is the piece of this chapter easiest to treat as somebody else's problem, and it shouldn't be. The open-source ecosystem that trained the models this entire book teaches you to use didn't appear from nothing; it was built and maintained by real people, often unpaid, often for years, on projects an enormous amount of modern software quietly depends on. I made the same argument, aimed at businesses rather than individual developers, in an earlier book of mine on adopting open source at the corporate level: "open-source promotes ongoing development and innovation through transparency and collaborative efforts," and a company using that ecosystem "can give back by contributing to projects, sharing code, or even sponsoring development." The scale is different here, one developer instead of one company, but the obligation is identical. Contributing back, filing a genuinely useful bug report, submitting a real fix rather than only ever consuming, sponsoring a maintainer whose project your own work depends on, is not charity bolted onto this book's argument as an afterthought. It's the same ownership-and-independence logic from Part I, applied to the commons that made your own independence possible in the first place, and a commons that nobody maintains eventually stops being a commons at all.

---

## DRILL

**Objective:** Audit a real project's dependencies for licensing compatibility, and identify at least one place where AI-generated code raises a genuine authorship question worth thinking through deliberately.

**Manual Drive:** List every open-source dependency in a real project you maintain, and classify each as permissive or copyleft. Flag any combination that would actually create a licensing conflict if you tried to distribute the project commercially under a closed license.

**Verification:** For any dependency you weren't sure about, confirm your classification against its actual license file rather than its reputation or what a package registry's summary page implies.

**Auto Cruise:** Ask an AI agent to audit the same dependency list for licensing conflicts, and compare its findings against your own manual audit.

**Stretch:** Pick one open-source project your own work genuinely depends on, and make one real, small contribution back to it, a documentation fix, a bug report with a clear reproduction case, or an actual patch, and note what you learned about that project's maintenance health in the process.

**Second stretch, reading the fine print:** find one AI model you've actually used (a Hugging Face download, a locally-run open-weight model) and read its actual license in full, not a summary of it, and state plainly whether it's a traditional open-source license or a RAIL-style license with usage restrictions attached, and what, specifically, those restrictions actually forbid.

---

## NOTES

1. US Copyright Office, "Copyright Registration Guidance: Works Containing Material Generated by Artificial Intelligence," policy statement, March 15, 2023, copyright.gov (accessed 2026-08-07 15:20).
2. US Copyright Office, letter re: *Zarya of the Dawn* registration (Kristina Kashtanova), February 21, 2023, copyright.gov/docs/zarya-of-the-dawn.pdf (accessed 2026-08-07 15:20).
3. *Doe v. GitHub, Inc.*, consolidated class action, N.D. Cal., No. 4:22-cv-06823-JST, filed November 2022; Ninth Circuit oral arguments on the DMCA Section 1202(b) question held February 11, 2026.
4. *The New York Times Company v. Microsoft Corporation and OpenAI*, S.D.N.Y., filed December 27, 2023; motion to dismiss largely denied April 4, 2025; case in active discovery as of July 2026.
5. Responsible AI Licenses (RAIL), licenses.ai; OECD.AI, "RAILs: a practical tool for implementing the OECD Principles for Trustworthy AI." (accessed 2026-08-07 15:20).
6. Ali, R., & Khan, M. D., *Open for Business: Harnessing the Power of Open Source in the Corporate World*, Routledge/Taylor & Francis, ISBN 9781032881270.
7. Culkin, J. M. (1967). "A Schoolman's Guide to Marshall McLuhan." *Saturday Review*, 18 March 1967. The line is Culkin's own formulation of an idea belonging to McLuhan, and is very widely misattributed to McLuhan directly; it appears in none of McLuhan's own published work.
8. Mandela, N. (1994). *Long Walk to Freedom*. Little, Brown and Company.
