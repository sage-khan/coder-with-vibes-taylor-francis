# User Input

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix B (The Shield Wall), Chapter 10. Run this before any code touching user input ships. This is the expanded, standalone version of that appendix's checklist, and it stands on its own with no book in hand. Treat it as a baseline to keep current against your own stack and threat model, not a permanent answer.

Run this in full, not cherry-picked. Maps onto OWASP Top 10:2025 categories A05 (Injection), A01 (Broken Access Control), and A02 (Security Misconfiguration), and onto the OWASP Application Security Verification Standard (ASVS)'s input-validation and error-handling requirements where noted.

**Validation and injection**

- [ ] Every input is validated server-side, not just client-side. Client-side validation is a user-experience convenience, trivially bypassed by anyone who opens their browser's developer tools or calls your API directly.
- [ ] Every database query is parameterized, never string-concatenated. See Chapter 10's worked SQL injection pair for exactly what this looks like in real code. This is CWE-89, Improper Neutralization of Special Elements Used in an SQL Command, and it remains the single most exploited web weakness class OWASP tracks.
- [ ] Validation happens on an allow-list (only known-good patterns accepted), not a block-list (known-bad patterns rejected). A block-list only ever covers the attacks you already thought of.
- [ ] Any place user input is reflected back into HTML, a shell command, a log line, or another system's query language gets output-encoded for that specific destination, not just validated on the way in. Sanitizing on input and forgetting to encode on output is how stored cross-site scripting (CWE-79) survives a review that only checked the input path.
- [ ] Any input that gets passed to `eval`, a template-rendering engine, a shell command, or a deserializer is treated as a hard stop, not a validation problem, unless there is genuinely no safer alternative. Insecure deserialization (CWE-502) and command injection are both classes where "validate harder" is not actually the fix.

**Error handling and output**

- [ ] Every error message returned to a user avoids leaking internal system detail: a stack trace, a database error message, an internal file path, or a library version number handed to an attacker for free. Log the full detail server-side; return a generic, correlation-ID-bearing message to the client.
- [ ] Debug mode, verbose stack traces, and framework default error pages are confirmed off in the actual production configuration, not just believed to be off, matching OWASP's Security Misconfiguration category (A02:2025).
- [ ] A correlation or request ID ties a user-facing generic error back to the specific server-side log entry, so "something went wrong" doesn't become an unsearchable dead end when a real user reports it.

**Uploads and resource limits**

- [ ] Every file upload is checked for actual content type via magic bytes (not just the claimed file extension or the client-supplied MIME type) and a hard size limit before being processed, since a `.jpg` extension proves nothing about what's actually inside the file. See the worked example below for exactly what this looks like.
- [ ] Uploaded files are stored outside the web root, or served only through a handler that never executes them, so an uploaded file can't become a served, executable artifact by accident.
- [ ] Rate limiting is in place on any endpoint an attacker could hammer, the specific defense that was entirely absent from Chapter 8's Enrichlead incident. This is CWE-770, Allocation of Resources Without Limits or Throttling, and it applies to request volume, payload size, and any expensive operation (a search, a report export, an AI completion call) a single user could trigger repeatedly.
- [ ] Pagination or a hard cap exists on any endpoint that returns a list, so a single request can't be used to pull an entire table.

**Access control on the endpoint itself**

- [ ] Every endpoint checks that the authenticated user is actually authorized for the specific resource being requested (object-level authorization), not just that they're logged in at all. Being authenticated and being authorized for this specific record are different checks, and OWASP's perennial #1 category, Broken Access Control (A01:2025), is overwhelmingly this exact gap.
- [ ] Any endpoint that accepts a resource ID directly from the client (`/api/orders/1042`) is tested with an ID that belongs to a different user, confirming the request is actually rejected rather than silently served.

See `worked-examples/upload-handler-before-after.md` for the vulnerable-vs-patched pattern this checklist is built on.
