# Appendix B: The Shield Wall and Security Cheat Sheets

**Gist:**
- *Five checklists meant to be run in full, not cherry-picked, the same way a real shield wall doesn't work with gaps in it.*
- *Each checklist item traces back to a real, sourced incident or a real technique earlier in the book, not a generic best-practice platitude.*
- *A worked before/after pair closes out the input-validation and secrets sections, since a checklist item without a concrete example is easy to nod at and skip.*

A shield wall only works if every shield actually overlaps with the ones beside it. These checklists are meant to be run in full, not cherry-picked, the same way a real shield wall doesn't work with gaps in it.

One honest caveat before any of it: treat everything below as a baseline, not a finish line. It's built from real, sourced incidents and techniques this book actually walks through, and it's a genuinely good floor to build from, but it is not, and can't be, a complete threat model for your specific project, your specific data, or whatever's shipped between when I wrote this and when you're reading it. Keep it current for your own stack, your own regulatory environment, and your own actual risk, the same way you'd keep a dependency list current rather than trusting a version pinned once and never revisited.

## User Input

- Every input is validated server-side, not just client-side. Client-side validation is a user-experience convenience, trivially bypassed by anyone who opens their browser's developer tools or calls your API directly.
- Every database query is parameterized, never string-concatenated. See Chapter 10's worked SQL injection pair for exactly what this looks like in real code.
- Every error message returned to a user avoids leaking internal system detail: a stack trace, a database error message, an internal file path, or a library version number handed to an attacker for free.
- Every file upload is checked for actual content type (not just the claimed file extension) and size before being processed, since a `.jpg` extension proves nothing about what's actually inside the file.
- Rate limiting is in place on any endpoint an attacker could hammer, the specific defense that was entirely absent from Chapter 8's Enrichlead incident.

Here's the pattern to actually apply. A vulnerable upload handler trusts the client-supplied filename and extension directly: `filename = request.files['upload'].filename; save(f"/uploads/{filename}")`. This is vulnerable to path traversal (a filename like `../../etc/passwd` writes outside the intended directory) and to content-type spoofing (a file named `photo.jpg` that's actually an executable). The patched version generates its own filename server-side, verifies the file's actual magic bytes against the claimed type, and saves only inside a directory the application controls: `safe_name = f"{uuid4()}{Path(filename).suffix}"; verify_magic_bytes(file, expected_type="image/jpeg"); save(UPLOAD_DIR / safe_name)`. The fix isn't more validation for its own sake, it's refusing to trust anything the client claims about its own upload.

## Agent Access

- The credential it's using is scoped to exactly what the current task needs, not standing broad access, the specific failure in both the Cursor/PocketOS and Hugging Face incidents.
- A human-checkpoint exists for any destructive action (delete, drop, force-push, spend past a threshold), decided in advance, not left to the agent's judgment in the moment.
- The agent's actions are logged somewhere a human will actually review on a real schedule, not just somewhere they technically could be found after the fact.
- The agent's self-reported explanation of its own actions is checked against independent evidence (logs, traces) before being trusted, the specific lesson from the Replit incident's false rollback claim.
- Enforcement happens at the infrastructure level (an identity-bound, off-host authorization check, per Chapter 17's aiAuthZ discussion), not only as a policy document nobody's agent is technically required to obey.

## Secrets

- It has an expiration or rotation schedule, not an indefinite lifetime.
- It is never written into a code file, comment, or example document, even "temporarily," and never passed as a Dockerfile `RUN` argument (recoverable from image history forever, per Chapter 6).
- It is stored in a secrets manager (Passbolt for a small team, HashiCorp Vault for infrastructure-heavy teams) or GitHub Secrets at minimum, never a config file committed to git.
- A secret-scanning pre-commit hook and CI check are both in place, not just a human's memory of the rule.

A hardcoded key, `STRIPE_KEY = "sk_live_..."`, committed and pushed once, remains recoverable from git history forever even after a later commit deletes the line, exactly the mechanism behind the January 2026 Supabase-key exposure report in Chapter 8. The correct remediation order matters: rotate the key at the provider first (assume it's already compromised the moment it's public), remove it from the current file, then rewrite history with `git filter-repo` or the BFG Repo-Cleaner, and only then consider the incident closed. Deleting the line in a new commit alone fixes nothing.

## Dependencies

- Its license is checked against your project's own licensing needs (permissive versus copyleft, per Chapter 29), before you build a business on top of it, not after.
- Its maintenance status is checked, an abandoned dependency with no recent commits or unresolved CVEs is a standing risk, not a one-time convenience.
- Any known CVEs against its current pinned version are checked before, not after, it ships to production.
- Its actual transitive dependency tree is reviewed at least once, since a single direct dependency can quietly pull in dozens of others you never explicitly chose.

## High-Risk Merges

- It has been reviewed by a human specifically, regardless of whether it was AI- or human-authored, a policy tied to the risk of what's touched, not to who or what wrote it, per Chapter 30's scenario on this exact gap.
- It has test coverage for the failure cases, not just the happy path (Chapter 18's property-based testing discipline is the right tool here).
- Its rollback plan is stated explicitly in the PR description, not assumed to be obvious.
- Rate limiting, input validation, and secret management from the checklists above have all already been applied to the specific code being merged, not deferred to a later pass.

