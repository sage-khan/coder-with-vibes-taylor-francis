# Worked Example: Hardcoded Secret Remediation Order

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix B (The Shield Wall), Chapter 10, Chapter 12. Referenced by `before-secret-is-created.md`.

A hardcoded key, `STRIPE_KEY = "sk_live_..."`, committed and pushed once, remains recoverable from git history forever even after a later commit deletes the line, exactly the mechanism behind the January 2026 Supabase-key exposure report in Chapter 8. This is CWE-798, Use of Hard-coded Credentials, and the git history problem is what makes it categorically worse than a secret that only ever lived in a runtime environment variable: a runtime secret disappears when the process restarts, a committed one is permanent until someone actively removes it from every clone, fork, and CI cache that ever pulled that history.

The correct remediation order matters, and it's easy to get backward under pressure:

1. **Rotate the key at the provider first.** Assume it's already compromised the moment it's public, whether or not you have any evidence yet that someone actually used it. If the repository is on GitHub, its secret-scanning system will often notify the provider directly and the provider may auto-revoke the key before you even see the alert; don't wait to find out which happened.
2. **Remove it from the current file** so it stops appearing in every future clone going forward.
3. **Rewrite history with `git filter-repo`** (the tool GitHub itself now recommends over the older BFG Repo-Cleaner, though BFG remains a reasonable fallback) to strip the secret from every historical commit, not just the most recent one.
4. **Force-push the rewritten history and notify every collaborator** to re-clone rather than pull, since a stale local clone or an old CI cache can silently reintroduce the leaked commit later.
5. **Only then consider the incident closed**, and confirm closure concretely: attempt an API call with the old key and verify it returns an authentication failure, not just an assumption that rotation worked.

Deleting the line in a new commit alone fixes nothing. Step 1 is the one people skip under pressure, reaching straight for history rewriting because it feels like the "real" fix, while the actual live credential sits valid and exploitable the entire time the history rewrite is in progress.
