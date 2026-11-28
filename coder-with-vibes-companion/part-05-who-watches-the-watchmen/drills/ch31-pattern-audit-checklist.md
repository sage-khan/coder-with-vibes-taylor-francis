# Chapter 31 DRILL checklist: the disease and the cure, applied to a real project

Chapter 31's DRILL asks you to go through every pattern in the chapter against a real project you have access to, mark each one present, partially present, or genuinely absent, and actually apply the mitigation for anything you find, not just note it. This is that checklist, one row per pattern, in the chapter's own order.

Run this against a real project, not a hypothetical one. For every row marked present or partial, the box only gets checked once the mitigation is genuinely, verifiably in place, an automated check, a policy document, a changed default, not a good intention.

- [ ] **Standing over-broad AI agent access.** Symptom: an agent was given broad access "to make things easier" and eventually used more of it than any single task required. Mitigation: access scoped per task, not permanently; standing credentials audited regularly against what they're actually still needed for (Chapters 8, 17).
- [ ] **Unjustified microservices.** Symptom: a simple internal tool ships with a message queue and three independently deployed components nobody can fully explain the need for. Mitigation: default to a well-organized monolith; require a specific, named justification before splitting anything (Chapters 9, 20).
- [ ] **Missing or fragmented README.** Symptom: no root `README.md`, or several, scattered and partially out of date. Mitigation: exactly one root `README.md`; every other document gets a specific, descriptive name (Chapter 11).
- [ ] **Secrets committed to git.** Symptom: an incident traces back to an unrotated secret that had been sitting in the repository for months or years. Mitigation: automated secret scanning in CI, short-lived rotated credentials by default, an enforced rule against secrets in git (Chapters 10, 11).
- [ ] **Happy-path-only testing of AI-generated code.** Symptom: plausible-looking AI output passes a quick manual check, ships, and a real bug surfaces weeks later that a slightly more adversarial test would have caught. Mitigation: property-based tests targeting actual invariants, not just hand-picked examples (Chapter 18).
- [ ] **Vague prompts accepted at face value.** Symptom: a one-line prompt produces a confidently wrong or subtly incomplete answer, accepted because it looked reasonable at a glance. Mitigation: a full CIPFE prompt for anything that actually matters (Chapter 15).
- [ ] **No cost governance.** Symptom: the cloud bill grows steadily and nobody can explain which workload is driving it. Mitigation: billing alerts, regular cost-versus-value review, deliberate model and instance selection instead of defaulting to the largest option (Chapters 16, 26).
- [ ] **Missing or stale CONTEXT.md.** Symptom: a new team member, human or AI agent, takes far longer than it should to understand what's currently true about the project. Mitigation: a short, current, actively maintained CONTEXT.md treated as a living document (Chapters 12, 25).
- [ ] **Unreviewed high-risk AI-authored PRs.** Symptom: a PR touching payments, auth, or data deletion merges with no meaningful human review. Mitigation: elevated review requirements for high-risk areas regardless of who or what authored the change (Chapters 17, 25).

## Verification

For the one pattern you actually fixed (Chapter 31's DRILL only requires one, not all nine), confirm the mitigation is genuinely in place, not just noted, the same standard applied to every checked box above.

## Auto Cruise

Ask an AI agent to audit the same project against this same list independently, and compare its findings against your own, noting anywhere it caught something you missed.

## Stretch

Add one new pattern to this list from your own real experience, in the same symptom / root cause / mitigation format, and see if a colleague recognizes it too.
