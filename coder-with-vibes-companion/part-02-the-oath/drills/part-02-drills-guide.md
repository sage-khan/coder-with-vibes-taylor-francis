# Part II Drills: The Oath

Part II (Chapters 8-12) is the security part, and its drills already live elsewhere in this repository rather than duplicated here:

- `../../checklists/`: all five checklists from Appendix B, one per chapter's actual review gate (before user input becomes code that ships, before an agent gets repo/infra access, before a secret is created, before a dependency is added, before a high-risk PR merges).
- `../../checklists/worked-examples/upload-handler-before-after.md`: the vulnerable-then-patched file-upload handler pair Chapter 10's DRILL asks you to build and break yourself.
- `../../checklists/worked-examples/hardcoded-secret-remediation.md`: the hardcoded-secret-to-rotated-credential worked example for the same chapter.
- `../../rule-file-templates/`: the CLAUDE.md / .cursorrules / AGENTS.md starters that Chapter 12's four-part harness (identity, memory, context record, repeatable procedure) is built around.
- `the-art-of-the-readme-guide.md`: the depth behind Chapter 11's "exactly one README, at the root" rule, drawn from Make a README, The Art of README, and the standard-readme spec.

Run the checklists against a real project you have access to, not a hypothetical one; that's the same discipline Chapter 31's own audit DRILL asks for later in the book.
