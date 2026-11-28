# Dependencies

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix B (The Shield Wall), Chapter 29. Run this before a dependency is added to a project. This is the expanded, standalone version of that appendix's checklist, and it stands on its own with no book in hand. Treat it as a baseline to keep current against your own stack and threat model, not a permanent answer.

Run this in full, not cherry-picked. A dependency you didn't write is CWE-829, Inclusion of Functionality from Untrusted Control Sphere, whether or not the code itself has an obvious bug in it, because you're extending trust to code you haven't reviewed line by line.

**Naming and provenance**

- [ ] The package name is confirmed to be the actual, correct package, typed carefully, not a plausible-looking near-miss. Typosquatted and AI-hallucinated package names (an LLM confidently suggesting `pip install requessts` or a plausible-sounding package that was never real) are an active, documented supply-chain attack surface; see Chapter 30's Spracklen et al. citation on this exact risk if an AI agent suggested the package name rather than you.
- [ ] The package's publisher or maintaining organization is who you think it is, checked against the project's own official documentation or repository, not just the first search result with a matching name.

**License and maintenance**

- [ ] Its license is checked against your project's own licensing needs (permissive versus copyleft, per Chapter 29), before you build a business on top of it, not after. A tool like FOSSA or `license-checker` can automate this check across an entire dependency tree at once.
- [ ] Its maintenance status is checked, an abandoned dependency with no recent commits or unresolved CVEs is a standing risk, not a one-time convenience. A repository with no commits in over a year and open, unaddressed security issues is a specific, checkable red flag, not a vague feeling.

**Vulnerability and supply chain**

- [ ] Any known CVEs against its current pinned version are checked before, not after, it ships to production, using a real scanner (`npm audit`, `pip-audit`, Snyk, Trivy, or OWASP Dependency-Check, whichever matches your stack) rather than a manual search.
- [ ] The scanner is checked against a live vulnerability database (the OSV database or the National Vulnerability Database), and the check is re-run on a schedule, not only at the moment the dependency is first added, since a clean dependency today can have a CVE disclosed against it next month.
- [ ] Its actual transitive dependency tree is reviewed at least once, since a single direct dependency can quietly pull in dozens of others you never explicitly chose. `npm ls`, `pip show` combined with `pipdeptree`, or your package manager's equivalent will show you the real tree, not the one-line entry in your manifest file.
- [ ] For a project where this matters (anything shipped to a regulated customer, or maintained at real scale), a software bill of materials (SBOM) is generated and kept current, the artifact CISA and NIST both increasingly expect for exactly this kind of provenance question.
