# Chapter 7: Prompt Engineering for Code

<!-- PART II: AI Meets Software Engineering -->
<!-- TARGET: ~5,000 words (~12 pages) -->
<!-- STATUS: Draft Template -->

## Abstract

Teaches systematic prompt engineering techniques specifically for code generation, moving beyond "just ask the AI" to structured, reproducible prompting strategies that yield secure, high-quality output. Introduces the CIPFE framework (Context, Instruction, Persona, Format, Examples) and covers advanced techniques like chain-of-thought prompting and constraint-based prompting.

## 7.1 The Five Pillars: The CIPFE Framework

<!-- Context: project information, language, framework, existing code patterns -->
<!-- Instruction: clear, specific task description -->
<!-- Persona: expert role assignment ("Act as a senior security engineer...") -->
<!-- Format: desired output structure (code, explanation, diff, tests) -->
<!-- Examples: input/output pairs that demonstrate desired behavior (few-shot) -->

## 7.2 Persona-Driven Prompting

<!-- Assigning the AI a specific expert role -->
<!-- Examples: "Act as a senior security engineer reviewing for OWASP Top 10" -->
<!-- How personas constrain and focus output quality -->
<!-- Multiple personas for different review passes (security, performance, style) -->

## 7.3 Context Engineering

<!-- The right amount of context: too little yields generic, too much overwhelms -->
<!-- The CONTEXT.md pattern: project-level context files -->
<!-- Using rule files: .windsurfrules, .cursorrules, .github/copilot-instructions.md -->
<!-- File-level context: importing relevant code into the prompt -->
<!-- The attention budget: managing context within token limits -->

## 7.4 Few-Shot Prompting

<!-- Providing examples of desired input/output pairs -->
<!-- Teaching the AI your project's coding style -->
<!-- Error handling patterns, naming conventions, architectural patterns -->
<!-- When few-shot helps vs. when zero-shot is sufficient -->

## 7.5 Chain-of-Thought and Multi-Step Prompting

<!-- Breaking complex tasks into sequential prompts -->
<!-- Prompt chaining: architecture → implementation → testing → review -->
<!-- "Think step by step" for complex reasoning tasks -->
<!-- Self-correcting code generation with multi-step agents -->
<!-- When to use single prompts vs. chained workflows -->

## 7.6 Constraint-Based Prompting

<!-- Specifying what the AI must NOT do -->
<!-- Security constraints: "Do not use eval(), do not hardcode credentials" -->
<!-- Style constraints: "Follow PEP 8, use type hints, no global state" -->
<!-- Architecture constraints: "Follow the Repository pattern, use dependency injection" -->
<!-- Negative examples: "Do NOT generate code like this: ..." -->

## 7.7 Prompt Templates and Libraries

<!-- Building reusable prompt templates for common tasks -->
<!-- CRUD generation, test writing, refactoring, security review templates -->
<!-- Versioning prompts alongside code in the repository -->
<!-- Team-shared prompt libraries for consistency -->

## 7.8 Anti-Patterns in Prompting

<!-- Vague instructions: "Make a website" -->
<!-- Missing constraints: no security or style guidance -->
<!-- Over-prompting: too much context overwhelming the attention window -->
<!-- Prompt injection risks in application-level prompts -->
<!-- The "do everything at once" anti-pattern -->

## Chapter Summary

<!-- Key takeaways -->

<!-- FIGURES:
- Fig 7.1: The CIPFE framework diagram
  Location: figures/chapter-07/fig-7.1-cipfe-framework.png
  Description: Visual showing the five pillars (Context, Instruction, Persona, Format, Examples) with example text for each

- Fig 7.2: Prompt chaining workflow
  Location: figures/chapter-07/fig-7.2-prompt-chaining.png
  Description: Flowchart showing a multi-step prompt chain: Requirements → Architecture prompt → Code generation prompt → Test generation prompt → Review prompt

- Fig 7.3: Good prompt vs. bad prompt comparison
  Location: figures/chapter-07/fig-7.3-prompt-comparison.png
  Description: Side-by-side showing a vague prompt (left) and a CIPFE-structured prompt (right) with their respective outputs analyzed
-->

<!-- REFERENCES:
[1] GitHub Docs. "Prompt Engineering for GitHub Copilot Chat."
[2] DAIR.AI. "Prompt Engineering Guide." promptingguide.ai.
[3] Backslash Security. "Harnessing Prompt Rules for Secure Code Generation."
[4] Medium/MAdAiLab. "Prompting for Multi-Step Processes: Stepwise vs. Prompt Chaining."
[5] deepsense.ai. "Self-correcting Code Generation Using Multi-Step Agent."
[6] Microsoft Learn. "Introduction to Prompt Engineering with GitHub Copilot."
[7] DZone. "Maximizing Productivity: GitHub Copilot With Custom Instructions."
-->
