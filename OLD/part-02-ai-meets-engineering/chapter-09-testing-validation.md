# Chapter 9: Testing & Validation of AI-Generated Code

<!-- PART II: AI Meets Software Engineering -->
<!-- TARGET: ~5,000 words (~12 pages) -->
<!-- STATUS: Draft Template -->

## Abstract

Covers the complete testing strategy required to validate AI-generated code, from unit tests to property-based testing, fuzz testing, and integration with TDD/BDD workflows. Establishes that testing AI-generated code is even more critical than testing human-written code, because AI produces "happy path" code that fails on edge cases.

## 9.1 The Testing Imperative

<!-- Why testing AI-generated code is even more critical than testing human-written code -->
<!-- AI's tendency to generate "happy path" code that fails on edge cases -->
<!-- The false confidence problem: AI code that passes basic tests but fails under stress -->

## 9.2 Unit Testing Fundamentals

<!-- The AAA pattern: Arrange, Act, Assert -->
<!-- Testing frameworks: pytest (Python), Jest (JavaScript), Go testing, Rust #[test] -->
<!-- Code coverage: what it measures and its limitations -->
<!-- Test isolation: mocks, stubs, fakes -->

## 9.3 AI-Assisted Test Generation

<!-- Using AI to generate test cases from code -->
<!-- The "write the test first" workflow: test → prompt AI to make it pass -->
<!-- Validating AI-generated tests: do they actually test the right things? -->
<!-- The danger of AI-generated tests that always pass (tautological tests) -->

## 9.4 Test-Driven Development (TDD) with AI

<!-- Red-Green-Refactor cycle augmented by AI -->
<!-- Write failing test (Red) → Use AI to implement (Green) → Refactor together -->
<!-- The discipline of not accepting untested AI output -->
<!-- TDD as a specification language for AI: tests define behavior precisely -->

## 9.5 Behavior-Driven Development (BDD)

<!-- Gherkin syntax: Given-When-Then -->
<!-- Using AI to translate business requirements into BDD scenarios -->
<!-- Tools: Cucumber, Behave, Playwright integration -->
<!-- BDD as a communication bridge between stakeholders and developers -->

## 9.6 Property-Based Testing

<!-- Hypothesis (Python), fast-check (JavaScript) -->
<!-- Defining invariants that must always hold -->
<!-- Catching edge cases that AI-generated code misses -->
<!-- Example: testing a sort function with arbitrary inputs, not just specific examples -->

## 9.7 Fuzz Testing

<!-- AFL, libFuzzer, go-fuzz -->
<!-- Feeding random/malformed inputs to find crashes and security vulnerabilities -->
<!-- Particularly effective for validating AI-generated parsers and input handlers -->
<!-- The security implications of insufficient fuzz testing -->

## 9.8 Mutation Testing

<!-- Testing the quality of your tests -->
<!-- Tools: Stryker (JS), mutmut (Python), go-mutesting -->
<!-- Verifying that tests actually catch bugs, not just achieve coverage -->
<!-- Mutation score as a test quality metric -->

## 9.9 Integration and End-to-End Testing

<!-- Testing AI-generated components in the context of the full system -->
<!-- Playwright for E2E browser testing -->
<!-- Contract testing for microservices (Pact) -->
<!-- Smoke tests for deployment verification -->

## 9.10 Benchmarking AI Code Quality

<!-- SWE-bench: measuring LLM ability to solve real GitHub issues -->
<!-- HumanEval: functional correctness benchmarks -->
<!-- MBPP: mostly basic Python problems benchmark -->
<!-- What these benchmarks do and don't measure -->
<!-- Using benchmarks to select the right model for your use case -->

## Chapter Summary

<!-- Key takeaways -->

<!-- FIGURES:
- Fig 9.1: TDD with AI workflow diagram
  Location: figures/chapter-09/fig-9.1-tdd-with-ai.png
  Description: Circular diagram showing Red (write failing test) → Green (AI generates passing code) → Refactor (human + AI improve) with review gates

- Fig 9.2: Testing pyramid for AI-generated code
  Location: figures/chapter-09/fig-9.2-testing-pyramid.png
  Description: Pyramid showing unit tests (base) → integration tests → E2E tests → manual review (top) with AI assistance annotations at each level

- Fig 9.3: Property-based vs. example-based testing
  Location: figures/chapter-09/fig-9.3-property-vs-example.png
  Description: Side-by-side comparison showing example-based (3 specific test cases) vs. property-based (1000 generated test cases from invariant definition)
-->

<!-- REFERENCES:
[1] Beck, K. (2002). Test-Driven Development: By Example. Addison-Wesley.
[2] Percival, H.J.W. (2017). Test-Driven Development with Python (2nd ed.). O'Reilly.
[3] Freeman, S. & Pryce, N. (2009). Growing Object-Oriented Software, Guided by Tests. Addison-Wesley.
[4] Hypothesis. hypothesis.readthedocs.io.
[5] Stryker. stryker-mutator.io.
[6] OpenAI. "HumanEval benchmark."
[7] Princeton. "SWE-bench."
-->
