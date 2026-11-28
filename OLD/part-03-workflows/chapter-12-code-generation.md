# Chapter 12: AI-Augmented Code Generation

<!-- PART III: Workflows & Toolchains -->
<!-- TARGET: ~5,000 words (~12 pages) -->
<!-- STATUS: Draft Template -->

## Abstract

The core hands-on chapter. Demonstrates practical workflows for using AI to generate, refactor, and improve code across multiple languages, with strict quality and security review at every step. Covers the generation-review cycle, scaffolding, feature implementation, refactoring, cross-language translation, and working with legacy code.

## 12.1 The Generation-Review Cycle

<!-- AI generates → human reviews → human refines → AI iterates -->
<!-- Never accept first output blindly -->
<!-- The iterative refinement loop: prompting, reviewing, re-prompting -->

## 12.2 Scaffolding Projects with AI

<!-- Generating boilerplate, project structures, configuration files -->
<!-- Validating against best practices from Chapter 4 -->
<!-- Using templates (Cookiecutter, Yeoman) enhanced by AI customization -->

## 12.3 Feature Implementation Workflow

<!-- Requirement → prompt design (CIPFE) → AI generation → code review → testing → integration -->
<!-- Worked example: Python REST API endpoint with authentication -->
<!-- Worked example: JavaScript React component with state management -->
<!-- Worked example: Go CLI tool with error handling -->

## 12.4 Refactoring with AI

<!-- Identifying code smells (from Chapter 2) and using AI to suggest improvements -->
<!-- Extract method: breaking large functions into focused units -->
<!-- Rename variable: improving naming for clarity -->
<!-- Replace conditional with polymorphism: design pattern application -->
<!-- Refactoring safely: tests first, then refactor -->

## 12.5 Cross-Language Translation

<!-- Using AI to port code between languages -->
<!-- Common pitfalls: idiom translation, runtime behavior differences -->
<!-- Python → Go: concurrency patterns, error handling differences -->
<!-- JavaScript → TypeScript: adding type safety incrementally -->

## 12.6 Working with Legacy Code

<!-- AI-assisted code comprehension: "explain this function" -->
<!-- Generating tests for untested legacy code (Feathers' strangler fig pattern) -->
<!-- Incremental modernization: one module at a time -->
<!-- The risk of AI misunderstanding legacy context and conventions -->

## 12.7 Multi-File Editing

<!-- Using agentic features: Windsurf Cascade, Cursor Composer -->
<!-- Changes that span multiple files: renaming, refactoring interfaces -->
<!-- The importance of atomic commits: one logical change per commit -->
<!-- Reviewing multi-file AI edits: the expanded blast radius -->

## 12.8 The AI "Pair Programming" Session

<!-- Structuring a productive session with AI -->
<!-- Setting context at the start of each session -->
<!-- Iterating on feedback: being specific about what to change -->
<!-- Knowing when to abandon a prompt and start fresh -->
<!-- Session management: fresh contexts for fresh tasks -->

## Chapter Summary

<!-- Key takeaways -->

<!-- FIGURES:
- Fig 12.1: AI-augmented code generation workflow
  Location: figures/chapter-12/fig-12.1-generation-workflow.png
  Description: Flowchart showing the full cycle: Requirement → CIPFE Prompt → AI Output → Human Review → Test → Accept/Reject → Iterate

- Fig 12.2: Before/after refactoring examples
  Location: figures/chapter-12/fig-12.2-refactoring-examples.png
  Description: Side-by-side code comparisons showing original (with code smells) and refactored (clean) versions

- Fig 12.3: Multi-file editing session
  Location: figures/chapter-12/fig-12.3-multi-file-edit.png
  Description: Diagram showing an agentic AI editing across 4 files simultaneously with a human review checkpoint
-->

<!-- REFERENCES:
[1] Feathers, M. (2004). Working Effectively with Legacy Code. Prentice Hall.
[2] Fowler, M. (2018). Refactoring (2nd ed.). Addison-Wesley.
[3] Promptingguide.ai. "Generating Code."
[4] YouTube. "Revert broken AI code with Git."
-->
