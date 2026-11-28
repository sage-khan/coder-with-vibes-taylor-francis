# Chapter 2: Pillars of Quality Code

<!-- PART I: Foundations of Solid Software Engineering -->
<!-- TARGET: ~5,000 words (~12 pages) -->
<!-- STATUS: Draft Template -->

## Abstract

Establishes the timeless principles of code quality, readability, maintainability, reliability, and performance, that serve as the foundation for evaluating and improving any code, whether human-written or AI-generated. Covers SOLID principles, Clean Architecture, design patterns, code smells, and the critical mindset of treating every AI suggestion as a junior developer's pull request.

## 2.1 Readability First

<!-- Code is read 10x more than it is written -->
<!-- Naming conventions: descriptive, intent-revealing names -->
<!-- Consistent formatting: indentation, spacing, line width -->
<!-- Meaningful comments: explain "why" not "what" -->
<!-- Language-specific conventions: PEP 8, Airbnb JS style, gofmt -->

## 2.2 SOLID Principles in Practice

### Single Responsibility Principle (SRP)
<!-- One reason to change per class/module -->
<!-- Code examples in Python and JavaScript -->

### Open/Closed Principle (OCP)
<!-- Open for extension, closed for modification -->
<!-- Using interfaces and inheritance effectively -->

### Liskov Substitution Principle (LSP)
<!-- Subtypes substitutable for base types -->
<!-- Common violations in AI-generated code -->

### Interface Segregation Principle (ISP)
<!-- Smaller, specific interfaces over large, general ones -->

### Dependency Inversion Principle (DIP)
<!-- High-level modules depend on abstractions, not implementations -->
<!-- The pillar of Clean Architecture -->

## 2.3 Clean Architecture

<!-- Robert C. Martin's concentric circles -->
<!-- The Dependency Rule: all dependencies point inward -->
<!-- Layers: Domain (Entities) → Application (Use Cases) → Infrastructure (Frameworks, DB, UI) -->
<!-- Separating domain logic from infrastructure concerns -->
<!-- Why this makes code testable, maintainable, and resilient to tech shifts -->
<!-- How a clean architecture gives AI better context for code generation -->

## 2.4 Design Patterns That Matter

<!-- Factory: creating objects without specifying exact class -->
<!-- Strategy: encapsulating interchangeable algorithms -->
<!-- Observer: event-driven communication between objects -->
<!-- Repository: abstracting data access -->
<!-- When to use them and when AI suggests them unnecessarily -->

## 2.5 Code Smells and Anti-Patterns

<!-- God classes: classes that do too much -->
<!-- Long methods: functions exceeding reasonable length -->
<!-- Feature envy: methods using another class's data excessively -->
<!-- Shotgun surgery: changes requiring edits across many classes -->
<!-- How to detect these in AI-generated code -->
<!-- AI's tendency to produce code smells when prompted without constraints -->

## 2.6 Maintainability Metrics

<!-- Cyclomatic complexity: measuring decision paths -->
<!-- Cognitive complexity: measuring human readability difficulty -->
<!-- Coupling and cohesion: measuring module interdependence -->
<!-- Tools: SonarQube, ESLint, Pylint, Ruff, golangci-lint -->
<!-- Enforcing quality gates in CI/CD pipelines -->

## 2.7 The "AI Review" Mindset

<!-- Treat every AI suggestion as a junior developer's pull request -->
<!-- Review it: read and understand every line -->
<!-- Improve it: refactor for project conventions and quality -->
<!-- Reject it: know when to say no and write it yourself -->
<!-- The reviewer's checklist for AI-generated code -->

## Chapter Summary

<!-- Key takeaways -->

<!-- FIGURES:
- Fig 2.1: Clean Architecture concentric layers diagram
  Location: figures/chapter-02/fig-2.1-clean-architecture.png
  Description: Concentric circles showing Domain (inner), Application, Infrastructure (outer) with dependency arrows pointing inward

- Fig 2.2: SOLID principles visual summary
  Location: figures/chapter-02/fig-2.2-solid-principles.png
  Description: Visual card for each SOLID principle with a short code example

- Fig 2.3: Code quality metrics dashboard example
  Location: figures/chapter-02/fig-2.3-quality-dashboard.png
  Description: Screenshot or mockup of a SonarQube-style dashboard showing complexity, coverage, duplication, and security metrics
-->

<!-- REFERENCES:
[1] Martin, R.C. (2017). Clean Architecture. Prentice Hall.
[2] Martin, R.C. (2008). Clean Code. Prentice Hall.
[3] Fowler, M. (2018). Refactoring (2nd ed.). Addison-Wesley.
[4] Gamma, E. et al. (1994). Design Patterns. Addison-Wesley.
[5] DZone. "SOLID Principle Simplified."
[6] DigitalOcean. "SOLID Design Principles Explained."
[7] Martin Fowler. "Software Architecture Guide."
-->
