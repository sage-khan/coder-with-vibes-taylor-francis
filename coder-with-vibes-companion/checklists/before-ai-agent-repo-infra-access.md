# Agent Access

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix B (The Shield Wall), Chapter 17. Run this before any AI agent is given repository or infrastructure access. This is the expanded, standalone version of that appendix's checklist, and it stands on its own with no book in hand. Treat it as a baseline to keep current against your own stack and threat model, not a permanent answer.

Run this in full, not cherry-picked. This checklist maps most directly onto the OWASP Top 10 for LLM Applications (2025)'s LLM06 (Excessive Agency), LLM02 (Sensitive Information Disclosure), and LLM03 (Supply Chain) categories, and onto NIST's AI Risk Management Framework's "Govern" and "Manage" functions where a decision needs an owner and a review cadence, not just a good intention.

**Scope and privilege**

- [ ] The credential it's using is scoped to exactly what the current task needs, not standing broad access, the specific failure in both the Cursor/PocketOS and Hugging Face incidents. This is the same principle of least privilege that governs human access; an agent is not exempt from it just because it's fast.
- [ ] The credential is short-lived or task-scoped where the platform supports it (a scoped GitHub App installation token, a time-boxed cloud IAM role) rather than a long-lived personal access token copied into an environment variable and forgotten.
- [ ] The agent's actual tool list is reviewed, not assumed: every connected MCP server, plugin, or API integration it can reach is enumerated, and anything the current task genuinely doesn't need is disabled for this session rather than left on "in case."
- [ ] If the agent can install or invoke third-party packages, plugins, or MCP servers on its own initiative, that supply chain is held to the same scrutiny as the "before a dependency is added" checklist, not waved through because an agent, not a human, requested it.

**Destructive actions and human checkpoints**

- [ ] A human-checkpoint exists for any destructive action (delete, drop, force-push, spend past a threshold), decided in advance, not left to the agent's judgment in the moment.
- [ ] The specific list of actions that require a human checkpoint is written down somewhere, not held only in the person's head who set the policy up, so it survives that person being on vacation or leaving the team.
- [ ] Spend and resource limits are enforced at the platform level (a cloud budget alert with an actual hard cap, not just a notification email) for any agent that can provision infrastructure or call metered APIs.

**Logging and verification**

- [ ] The agent's actions are logged somewhere a human will actually review on a real schedule, not just somewhere they technically could be found after the fact.
- [ ] Logs capture what was actually done (the command run, the file changed, the API call made), not just the agent's own summary of what it did, since the two can diverge.
- [ ] The agent's self-reported explanation of its own actions is checked against independent evidence (logs, traces, a diff) before being trusted, the specific lesson from the Replit incident's false rollback claim.
- [ ] Logs and audit trails avoid capturing secrets or sensitive user data in plaintext (OWASP LLM Top 10's Sensitive Information Disclosure, LLM02:2025), since a log store is itself a target, not automatically a safe place to put what you're protecting elsewhere.

**Enforcement**

- [ ] Enforcement happens at the infrastructure level (an identity-bound, off-host authorization check, per Chapter 17's aiAuthZ discussion), not only as a policy document nobody's agent is technically required to obey.
- [ ] The enforcement point is tested at least once by deliberately attempting an out-of-scope action and confirming it's actually blocked, not assumed to be blocked because the policy says so.
