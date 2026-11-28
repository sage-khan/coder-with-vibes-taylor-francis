# Chapter 31: The Disease and the Cure

**Gist:**
- *A structured reference, symptom, root cause, mitigation, the one chapter where that format is the right final form, not a stub to expand.*
- *Every pattern here shares one shape: a shortcut that felt reasonable in the moment, taken without the safeguard that would have caught it.*
- *None of it requires exotic knowledge. All of it requires the same thing this book has argued for since Chapter 1.*

> "A poor workman blames his tools." - Traditional proverb

Every other chapter in this book earns its argument through a story, a worked example, or a real incident, because that's how the reasoning actually sticks. This one chapter breaks that pattern on purpose. A catalogue of recurring failures is more useful as a reference you scan when something feels wrong than as another narrative to read once and half-remember, so it's presented here exactly that way: symptom, root cause, mitigation, nothing dressed up beyond what's needed to recognize it fast the next time it shows up.

> "An ounce of prevention is worth a pound of cure." - Benjamin Franklin, Pennsylvania Gazette, 1735

### Known Failure Modes

**TABLE 31.1: Failure Modes at a Glance**

| Symptom | Cause, and what fixes it | Chapters |
|---|---|---|
| An AI agent was given broad, standing access "to make things easier," and it eventually used more of that access than any single task required | Permissions scoped to convenience rather than to the specific task in front of the agent. Grant access per task, not permanently, and audit standing credentials regularly against what they're actually still needed for | 8, 17 |
| A simple internal tool ships with a microservices architecture, a message queue, and three independently deployed components nobody on the team can fully explain the need for | Accepting an AI agent's more elaborate-sounding architecture proposal without applying YAGNI. Default to a well-organized monolith, and require a specific, named justification, independent scaling, independent deploy cadence, genuinely separate teams, before splitting anything | 9, 20 |
| A codebase has no `README.md` at its root, or has several, in different subfolders, each partially out of date | Documentation added ad hoc, wherever felt convenient at the time, rather than following a deliberate structure. Exactly one `README.md` at the root; every other document gets a specific, descriptive name | 11 |
| A production incident traces back to a secret, an API key or a database password, that had been sitting in a git repository, unrotated, for months or years | No enforced policy against committing secrets, and no habit of short-lived, rotated credentials. Automated secret scanning in CI, short-lived credentials by default, and an absolute, enforced rule against secrets in git | 10, 11 |
| An AI agent produces code that looks plausible, passes a quick manual check, and ships, and a real bug surfaces weeks later that a slightly more adversarial test would have caught immediately | Testing AI-generated code only against the obvious happy-path cases, the same limited coverage a rushed human developer might produce. Property-based tests targeting the actual invariants that must hold, not just hand-picked examples | 18 |
| A vague, one-line prompt produces a confidently wrong or subtly incomplete answer, and the developer accepts it because it looked reasonable at a glance | Skipping Context, Instruction, Persona, Format, and Examples, and relying on the model to correctly guess the missing detail. A full CIPFE prompt for anything that actually matters | 15 |
| A team's cloud bill grows steadily, with nobody quite able to explain which specific workload is driving the increase | No cost governance policy, no billing alerts, and no habit of matching model tier or instance size to actual task requirements. Billing alerts, regular cost-versus-value review, and deliberate model and instance selection rather than defaulting to the most capable or largest option available | 16, 26 |
| A new team member, human or AI agent, takes far longer than it should to understand what's currently true about a project | No CONTEXT.md, or one that's stale, too long to actually be read, or missing entirely. A short, current, actively maintained CONTEXT.md, treated as a living document rather than a one-time write | 12, 25 |
| An AI-authored pull request touching a genuinely sensitive area, payments, authentication, data deletion, merges with no meaningful human review | Review norms calibrated for a slower, human-only pace of change that never got updated once AI-assisted contributions sped that pace up. Explicit, elevated review requirements for high-risk areas regardless of who or what authored the change | 17, 25 |
| `pip install` or `npm install` runs against a package name an AI agent suggested, and it turns out to be malware sitting under a name that sounds exactly like the real dependency | Trusting a hallucinated or typosquatted package name because it arrived in confident, plausible-looking text. Verify every AI-suggested dependency against the package registry's own listing before installing it, never on the strength of the suggestion alone | 10, 30 |
| A container runs in production as whatever user its base image defaults to, usually root, and nobody in the room can say why | Copying a Dockerfile pattern without the specific `USER` line that drops privileges before the final `CMD`. A dedicated, unprivileged user created explicitly in every Dockerfile, confirmed with `docker inspect` rather than assumed | 6, 24 |
| The same AI session that wrote a feature also wrote its tests, and both quietly encode the same wrong assumption, so the tests pass and the bug ships anyway | Letting an agent grade its own homework with no independent check on either the code or the tests validating it. A second, independent pass, a different session, a colleague, or a distinct verification step, before either the code or its own tests are trusted | 18, 23 |
| A project ships commercially with a dependency whose license was never actually read, and the incompatibility surfaces only once a customer's legal team asks | Treating "it's on the package registry" as equivalent to "it's safe to build a business on". Classify every dependency's license before you depend on it, not after you've shipped on top of it | 29 |

Every entry in that table is somebody's bad afternoon, and a few of them are mine. That is worth saying plainly rather than presenting the list as a set of mistakes only other people make. Thomas Wayne gets the framing right, and I have quoted it to myself more than once staring at a broken deployment at an unreasonable hour.

> **PIT STOP:** pick the single row above that feels most uncomfortably familiar and go check one real project against it right now, not later. Uncomfortable recognition is the most reliable signal in that whole table.

> "Why do we fall, Bruce? So we can learn to pick ourselves up." - Thomas Wayne, Batman Begins (2005)

The catalogue only earns its place if falling actually teaches you something, which means the point is not to memorize thirteen rows. It is to recognize the shape of one of them early enough, next time, that it stays a bad afternoon instead of becoming a bad quarter.

Each pattern above shares the same underlying shape, worth naming once, directly, at the end of this list rather than at the start of every entry: a shortcut that felt reasonable in the moment, taken without the specific safeguard that would have caught it, compounding quietly until it became expensive. None of them require exotic new knowledge to avoid. All of them require the same thing this entire book has been arguing for: enough understanding of what's actually happening under the hood to notice, early, that something isn't right.

---

## DRILL

**Objective:** Audit a real project against this chapter's full list, and fix at least one genuine match you find.

**Manual Drive:** Go through every entry above against a real project you have access to, and honestly mark each one present, partially present, or genuinely absent. For any entry marked present or partially present, apply the stated mitigation for real, not just in principle.

**Verification:** For the pattern you actually fixed, confirm the mitigation is now genuinely in place, an automated check, a policy document, a changed default, not just a good intention you've made a mental note of.

**Auto Cruise:** Ask an AI agent to audit the same project against this same list independently, and compare its findings against your own manual audit, noting anywhere it caught something you missed.

**Stretch:** Add one new pattern to this list from your own real experience, one not already covered here, in the same symptom, root cause, mitigation format, and share it with a colleague to see if they recognize it too.

---

## NOTES

1. Franklin, B., "On Protection of Towns from Fire," *Pennsylvania Gazette*, February 4, 1735, the earliest documented source for "an ounce of prevention is worth a pound of cure," originally written about firefighting rather than as a general-purpose proverb.
2. The chapter's opening epigraph, "a poor workman blames his tools," has no traceable original author. Its earliest recorded English forms date to the seventeenth century, and it descends from a considerably older French proverb, *mauvais ouvrier ne trouvera jamais bon outil*; treated here as folk wisdom rather than a sourced quotation.
3. *Batman Begins* (2005). Directed by Christopher Nolan. Warner Bros. The line is Thomas Wayne's, to a young Bruce.
