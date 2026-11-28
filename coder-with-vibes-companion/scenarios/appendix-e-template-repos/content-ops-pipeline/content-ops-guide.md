# Content Ops Pipeline (template)

Matches Appendix E's "An honest, unfinished thing." The point of this template isn't a finished product, it's a pattern for reasoning honestly about a staged architecture before any of it is actually running, and tracking that status without letting "planned" quietly blur into "built."

## How to use this template

1. `ARCHITECTURE.md` describes the planned services and how they connect, written as a real design document, not vague notes.
2. `STATUS.md` states, plainly and per-component, what's actually running versus designed-but-not-built versus not-yet-started. Update it honestly every time a component's real status changes; this file is the whole point of the template.
3. Each planned service gets its own stub folder under `services/`, even before it's built, so the architecture's shape is visible in the repository structure itself.

## Files

- `ARCHITECTURE.md`: the design: what each service does, what it depends on, what data flows where.
- `STATUS.md`: per-component honest status (running / designed / not started), updated on every real change.
- `services/`: one folder per planned service, populated as each one actually gets built.

The lesson this template is trying to encode: you can reason well about a project's shape long before a single piece of it runs, and saying clearly which stage you're honestly at is worth more than a description that quietly implies more progress than exists.
