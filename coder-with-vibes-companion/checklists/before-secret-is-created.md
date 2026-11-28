# Secrets

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix B (The Shield Wall), Chapter 10, Chapter 12. Run this before any secret is created. This is the expanded, standalone version of that appendix's checklist, and it stands on its own with no book in hand. Treat it as a baseline to keep current against your own stack and threat model, not a permanent answer.

Run this in full, not cherry-picked. A hardcoded secret is CWE-798, Use of Hard-coded Credentials, and it's consistently one of the most common findings in real code audits precisely because each individual instance feels harmless in the moment it's written.

**Lifecycle**

- [ ] It has an expiration or rotation schedule, not an indefinite lifetime. A credential that never expires is a credential that, once leaked, stays exploitable forever, or until someone happens to notice.
- [ ] The rotation schedule is actually automated or calendared somewhere a human will see it, not left as a mental note. "We should rotate that sometime" is how a two-year-old API key survives three team departures.
- [ ] Every secret has a named owner, a specific person or team accountable for it, so "whose key is this and can we rotate it safely" has an answer that doesn't require archaeology.

**Storage**

- [ ] It is never written into a code file, comment, or example document, even "temporarily," and never passed as a Dockerfile `RUN` argument (recoverable from image history forever, per Chapter 6). Pass secrets to a build as a mounted secret or a runtime environment variable, never as a build argument that gets baked into an image layer.
- [ ] It is stored in a secrets manager (Passbolt for a small team, HashiCorp Vault or a cloud-native equivalent like AWS Secrets Manager or Google Secret Manager for infrastructure-heavy teams) or GitHub Secrets at minimum, never a config file committed to git.
- [ ] A `.env` file (or equivalent) holding real secrets is listed in `.gitignore` before it's ever created, not added after the first commit already includes it, since the commit already happened by the time anyone remembers.
- [ ] Secrets injected into a running container or process are not visible in that process's environment to every other process on the same host with equivalent privilege; where that matters, use your platform's secret-mounting mechanism (a tmpfs-backed file, a secrets-manager SDK call at runtime) rather than a broadly-readable environment variable.

**Detection**

- [ ] A secret-scanning pre-commit hook (`gitleaks`, `trufflehog`, or `detect-secrets` are the common real choices) and a CI check are both in place, not just a human's memory of the rule. GitHub's own push protection and secret scanning, where the repository is on GitHub, is a second, independent layer worth enabling in addition to a local pre-commit hook, not instead of one.
- [ ] The secret-scanning tool's ruleset actually covers the specific credential formats your project uses (a cloud provider's key format, a payment processor's key prefix), confirmed by deliberately testing it against a known-format dummy value, not assumed to cover everything out of the box.

See `worked-examples/hardcoded-secret-remediation.md` for the correct remediation order once a secret has leaked.
