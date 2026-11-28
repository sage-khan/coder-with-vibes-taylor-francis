# High-Risk Merges

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix B (The Shield Wall), Chapter 17, Chapter 25. Run this before a pull request touching authentication, payments, or data deletion merges. This is the expanded, standalone version of that appendix's checklist, and it stands on its own with no book in hand. Treat it as a baseline to keep current against your own stack and threat model, not a permanent answer.

Run this in full, not cherry-picked. This is the checklist that most directly guards against OWASP's Software or Data Integrity Failures (A08:2025), a category built specifically around changes and pipelines that didn't get the scrutiny their actual blast radius deserved.

**Review and process**

- [ ] It has been reviewed by a human specifically, regardless of whether it was AI- or human-authored, a policy tied to the risk of what's touched, not to who or what wrote it, per Chapter 30's scenario on this exact gap.
- [ ] The reviewer is someone other than the author, human or agent, enforced by branch protection rules that actually require an approving review before merge, not a convention people are trusted to remember.
- [ ] Any payment-touching change is checked against your actual PCI DSS scope (most teams using a hosted processor like Stripe or Adyen correctly, meaning they never touch raw card data directly, have a much smaller scope than they assume; confirm which side of that line this specific change sits on, don't assume).

**Testing and failure cases**

- [ ] It has test coverage for the failure cases, not just the happy path (Chapter 18's property-based testing discipline is the right tool here): a login attempt with a valid-format but wrong password, a payment that times out mid-transaction, a delete request for a resource the requester doesn't actually own.
- [ ] For anything touching authentication specifically, session invalidation is tested directly, confirming a logout, a password change, or a permission downgrade actually invalidates the old session rather than leaving it valid until it naturally expires.
- [ ] For anything touching data deletion, the actual deletion behavior (hard delete versus soft delete/tombstone) is stated explicitly in the PR and matches what the product and any regulatory requirement (a user's right-to-erasure request, for instance) actually needs.

**Rollback and blast radius**

- [ ] Its rollback plan is stated explicitly in the PR description, not assumed to be obvious: what gets reverted, whether a data migration in the same change is reversible, and who's paged if the rollback itself fails.
- [ ] Where the change is risky enough to warrant it, it ships behind a feature flag or a gradual rollout rather than merged directly to 100% of traffic, so "rollback" can mean "flip the flag" instead of "revert and redeploy."

**Everything upstream already applied**

- [ ] Rate limiting, input validation, and secret management from the checklists above have all already been applied to the specific code being merged, not deferred to a later pass.
- [ ] If an AI coding agent authored or substantially modified this change, the "before any AI agent is given repository or infrastructure access" checklist above was actually followed for the credentials and scope it used to do so, not skipped because the change itself looked small.
