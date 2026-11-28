# Pipeline Stages (template)

Four stages, each a separate, inspectable step rather than one opaque "generate the deck" call. Wire each one to whatever tooling actually fits your platform (python-pptx, a headless LibreOffice conversion, a custom HTML/CSS-to-PDF renderer, whatever your template format actually needs).

1. **Read**: parse the raw markdown source in `content/` into a plain, structured representation (a list of slides, each with a type and its content). No template knowledge belongs in this stage.
2. **Normalize**: turn that structured representation into a concrete plan: which placeholder in the template gets which piece of content, validated against this project's `CLAUDE.md` non-negotiables (bullet counts, etc.) before anything gets rendered.
3. **Render**: clone the real template from `template/` and fill in the plan's placeholders. This stage never invents new slide layouts and never touches anything the plan didn't explicitly address.
4. **Check**: render the result to an image or PDF, and either have a human look at it or run an automated check for the known failure modes listed in `CLAUDE.md` (overflow, broken links, wrong theme) before the run is logged as a success in `CHANGELOG.md`.
