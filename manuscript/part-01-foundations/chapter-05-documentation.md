# Chapter 5: Documentation as a First-Class Citizen

<!-- PART I: Foundations of Solid Software Engineering -->
<!-- TARGET: ~5,000 words (~12 pages) -->
<!-- STATUS: Draft Template -->

## Abstract

Treats documentation not as an afterthought but as a critical engineering artifact. Covers code-level documentation, API specs, architectural decision records, and how AI can assist, and mislead, in documentation generation. Establishes the principle that outdated documentation is a defect, and introduces the CONTEXT.md pattern for managing AI context windows.

## 5.1 The Documentation Spectrum

<!-- Code comments → Docstrings → README → API docs → ADRs → Runbooks → User guides -->
<!-- Each level serves a different audience and purpose -->
<!-- Documentation as a living artifact that evolves with the code -->

## 5.2 Code-Level Documentation

<!-- When and how to write meaningful comments -->
<!-- Comments explain "why," code explains "what" -->
<!-- Docstring standards: Python docstrings (Google/NumPy/Sphinx style), JSDoc, Javadoc, GoDoc -->
<!-- Auto-generation tools: Sphinx, TypeDoc, GoDoc, rustdoc -->

## 5.3 API Documentation

<!-- OpenAPI/Swagger specification -->
<!-- Designing API-first: spec before implementation -->
<!-- Keeping docs and code in sync: code-generated specs vs. spec-first approaches -->
<!-- Versioning API documentation alongside the API itself -->

## 5.4 Architecture Decision Records (ADRs)

<!-- The ADR format: Title, Status, Context, Decision, Consequences -->
<!-- When to write an ADR: any decision with significant trade-offs -->
<!-- Maintaining a decision log: the adr-tools workflow -->
<!-- AWS and Google best practices for ADRs -->
<!-- AI-assisted ADR generation: prompting AI to draft ADRs from discussion notes -->

## 5.5 README-Driven Development

<!-- Writing the README before the code -->
<!-- Defining intent, installation, usage, and contribution guidelines upfront -->
<!-- The README as a contract with users and contributors -->
<!-- CONTRIBUTING.md, CODE_OF_CONDUCT.md, CHANGELOG.md -->

## 5.6 AI-Assisted Documentation

<!-- Using LLMs to generate docstrings from code -->
<!-- Using AI to explain complex code for knowledge transfer -->
<!-- Drafting READMEs and wikis with AI assistance -->
<!-- The risks: AI-generated docs can be plausible but wrong -->
<!-- Human review is mandatory: AI can hallucinate API parameters, misstate behavior -->

## 5.7 Documentation Quality Assurance

<!-- Checklists for documentation review -->
<!-- Treating outdated docs as defects in the issue tracker -->
<!-- CI integration: doc generation, link checking, spell checking -->
<!-- Documentation coverage as a quality metric -->

## 5.8 The CONTEXT.md and INDEX.md Pattern

<!-- Managing AI context windows through structured project documentation -->
<!-- CONTEXT.md: high-level project purpose, architecture, conventions -->
<!-- INDEX.md: file map for directing AI to relevant code -->
<!-- vibe.sh: scripting context management for LLM sessions -->
<!-- How structured docs make AI more effective at understanding your codebase -->

## Chapter Summary

<!-- Key takeaways -->

<!-- FIGURES:
- Fig 5.1: Documentation spectrum
  Location: figures/chapter-05/fig-5.1-documentation-spectrum.png
  Description: Horizontal spectrum from code comments (low-level) to user guides (high-level) with audience and purpose annotations

- Fig 5.2: ADR template and example
  Location: figures/chapter-05/fig-5.2-adr-template.png
  Description: ADR template with a filled example showing a database technology decision

- Fig 5.3: AI-assisted documentation workflow
  Location: figures/chapter-05/fig-5.3-ai-doc-workflow.png
  Description: Flowchart showing AI generates draft → human reviews → human edits → CI validates → published
-->

<!-- REFERENCES:
[1] Google. "Documentation Best Practices." google.github.io/styleguide.
[2] AWS. "Master Architecture Decision Records (ADRs)."
[3] Oracle. "How to Write Doc Comments for the Javadoc Tool."
[4] Swagger. "Swagger Documentation."
[5] OpenAPI. "Best Practices." learn.openapis.org.
[6] Scout. "Top 5 LLM Prompts for Re-Writing Technical Documentation."
[7] Whisperit. "8-Step Documentation Review Checklist."
-->
