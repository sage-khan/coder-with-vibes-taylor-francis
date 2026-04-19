# Chapter 19: Common Pitfalls & Anti-Patterns

<!-- PART IV: Beyond the Code -->
<!-- TARGET: ~5,000 words (~12 pages) -->
<!-- STATUS: Draft Template -->

## Abstract

A practical reference chapter cataloging the most common mistakes developers make when using AI tools, with concrete mitigations for each. Serves as both a preventive guide and a diagnostic tool for teams experiencing AI adoption problems.

## 19.1 The "Copy-Paste" Developer

<!-- Anti-pattern: accepting AI output without reading or understanding it -->
<!-- Symptoms: unexplainable code in the codebase, bugs that nobody understands -->
<!-- Mitigation: enforce comprehension before commit, verbal explanation requirement in code review -->

## 19.2 The "AI Knows Best" Fallacy

<!-- Anti-pattern: trusting AI over one's own engineering judgment -->
<!-- Symptoms: architectural decisions driven by AI suggestions, not requirements -->
<!-- Mitigation: treat AI as a junior developer, always apply your own judgment -->

## 19.3 Over-Prompting and Under-Prompting

<!-- Anti-pattern: too much context overwhelms, too little produces generic output -->
<!-- Symptoms: degraded AI quality in long sessions, generic boilerplate responses -->
<!-- Mitigation: the CIPFE framework from Chapter 7, context management strategies -->

## 19.4 Ignoring Security in Prompts

<!-- Anti-pattern: not including security constraints in prompts -->
<!-- Symptoms: AI generates code with OWASP vulnerabilities, missing input validation -->
<!-- Mitigation: security-first prompt templates, mandatory security persona review pass -->

## 19.5 The Test Debt Spiral

<!-- Anti-pattern: using AI to write code but not tests -->
<!-- Symptoms: growing codebase with low or no test coverage -->
<!-- Mitigation: TDD-first workflow (Chapter 9), block merge without tests -->

## 19.6 Architecture Erosion

<!-- Anti-pattern: AI suggestions that incrementally degrade architecture -->
<!-- Symptoms: increasing coupling, violated boundaries, mixed concerns -->
<!-- Mitigation: architecture fitness functions, ADRs, periodic architecture reviews -->

## 19.7 The "Works on My Machine" Problem

<!-- Anti-pattern: AI code that works in isolation but fails in integration -->
<!-- Symptoms: green tests locally, failures in CI/CD or production -->
<!-- Mitigation: containerized development environments (Chapter 14), integration tests -->

## 19.8 Vendor Lock-In

<!-- Anti-pattern: over-reliance on a single AI tool's proprietary features -->
<!-- Symptoms: workflows that break when switching tools, undocumented AI dependencies -->
<!-- Mitigation: tool-agnostic practices, transferable prompting skills, portable conventions -->

## 19.9 Skills Atrophy

<!-- Anti-pattern: losing fundamental skills by over-relying on AI -->
<!-- Symptoms: inability to debug without AI, declining algorithm/data structure knowledge -->
<!-- Mitigation: deliberate practice, code katas, periodic "no-AI" challenges, learning from AI explanations -->

## 19.10 The Context Window Trap

<!-- Anti-pattern: hitting token limits and getting degraded output without realizing it -->
<!-- Symptoms: AI output quality declining within a session, repetitive or contradictory suggestions -->
<!-- Mitigation: context management strategies, CONTEXT.md pattern, fresh sessions for fresh tasks -->

## Chapter Summary

<!-- Key takeaways -->

<!-- FIGURES:
- Fig 19.1: Anti-pattern identification flowchart
  Location: figures/chapter-19/fig-19.1-antipattern-flowchart.png
  Description: Decision tree helping diagnose which anti-pattern a team is experiencing based on symptoms

- Fig 19.2: The AI usage maturity model
  Location: figures/chapter-19/fig-19.2-maturity-model.png
  Description: Five-stage maturity model from Novice (copy-paste) → Aware → Disciplined → Proficient → Expert (Coder with Vibes)
-->

<!-- REFERENCES:
[1] Martin, R.C. (2008). Clean Code. Prentice Hall.
[2] Feathers, M. (2004). Working Effectively with Legacy Code. Prentice Hall.
[3] Webasha. "Top 7 Real-Life AI Failures."
-->
