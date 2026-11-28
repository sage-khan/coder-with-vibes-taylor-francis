# Chapter 3: Security First — Always

<!-- PART I: Foundations of Solid Software Engineering -->
<!-- TARGET: ~5,000 words (~12 pages) -->
<!-- STATUS: Draft Template -->

## Abstract

Establishes a security-first mindset by covering the most critical web application vulnerabilities, secure coding practices, and the specific risks introduced by AI-generated code. Bridges the OWASP Top 10 for web applications with the OWASP Top 10 for LLM Applications, providing a unified security framework for AI-augmented development.

## 3.1 The Security Mindset

<!-- Security is proactive (built-in), not reactive (bolted-on) -->
<!-- The cost of breaches vs. the cost of prevention -->
<!-- Security as a non-negotiable engineering requirement -->
<!-- Tie to ISO 27001, NIST CSF frameworks -->

## 3.2 OWASP Top 10 (2025)

### Injection
<!-- SQL injection, NoSQL injection, OS command injection -->
<!-- Code examples showing vulnerable vs. secure patterns -->

### Broken Authentication
<!-- Session management, credential stuffing, MFA importance -->

### Sensitive Data Exposure
<!-- Encryption at rest and in transit, data classification -->

### XML External Entities (XXE)
<!-- Parser configuration, disabling external entities -->

### Broken Access Control
<!-- RBAC, ABAC, principle of least privilege -->

### Security Misconfiguration
<!-- Default credentials, unnecessary features, hardened configurations -->

### Cross-Site Scripting (XSS)
<!-- Reflected, stored, DOM-based; output encoding -->

### Insecure Deserialization
<!-- Untrusted data deserialization risks -->

### Using Components with Known Vulnerabilities
<!-- Dependency scanning, SBOMs, supply chain security -->

### Insufficient Logging and Monitoring
<!-- Detection, response, audit trails -->

## 3.3 OWASP Top 10 for LLM Applications (2025)

<!-- Prompt Injection (direct and indirect) -->
<!-- Insecure Output Handling -->
<!-- Training Data Poisoning -->
<!-- Model Denial of Service -->
<!-- Supply Chain Vulnerabilities -->
<!-- Sensitive Information Disclosure -->
<!-- Insecure Plugin Design -->
<!-- Excessive Agency -->
<!-- Overreliance -->
<!-- Model Theft -->

## 3.4 AI-Specific Security Risks

<!-- AI generates code with SQL injection flaws -->
<!-- Missing input validation in AI output -->
<!-- Hardcoded secrets (API keys, passwords) -->
<!-- Insecure defaults (debug mode, permissive CORS) -->
<!-- Improper error handling exposing stack traces -->
<!-- Evidence: Stanford study, Veracode report, Apiiro findings -->

## 3.5 Defensive Programming

<!-- Input validation: whitelist over blacklist -->
<!-- Parameterized queries: never concatenate SQL -->
<!-- Output encoding: context-aware escaping -->
<!-- Principle of least privilege: minimize permissions -->
<!-- Fail securely: errors should not expose system internals -->

## 3.6 SAST and DAST Integration

<!-- Static Application Security Testing: Semgrep, Bandit, CodeQL -->
<!-- Dynamic Application Security Testing: OWASP ZAP, Burp Suite -->
<!-- Software Composition Analysis (SCA): Snyk, Trivy, Dependabot -->
<!-- Integrating all three into CI/CD pipelines -->
<!-- Automated gates: block merge on critical findings -->

### Case Study: The Log4Shell Vulnerability

<!-- Anatomy of CVE-2021-44228 -->
<!-- How a single dependency devastated the internet -->
<!-- Supply chain security lessons -->
<!-- Why dependency management is a security imperative -->

## 3.7 Threat Modeling for AI-Augmented Systems

<!-- STRIDE methodology: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege -->
<!-- MAESTRO framework (Cloud Security Alliance) for agentic AI -->
<!-- Threat modeling as a design activity, not an afterthought -->
<!-- AI-assisted threat modeling: using LLMs to identify attack vectors -->

## Chapter Summary

<!-- Key takeaways -->

<!-- FIGURES:
- Fig 3.1: OWASP Top 10 (2025) visual overview
  Location: figures/chapter-03/fig-3.1-owasp-top-10.png
  Description: Visual card layout of the OWASP Top 10 with severity indicators

- Fig 3.2: SAST/DAST integration in CI/CD pipeline
  Location: figures/chapter-03/fig-3.2-sast-dast-pipeline.png
  Description: Pipeline diagram showing where SAST, DAST, and SCA fit in the CI/CD flow

- Fig 3.3: STRIDE threat model applied to AI-augmented application
  Location: figures/chapter-03/fig-3.3-stride-threat-model.png
  Description: Threat model diagram using STRIDE categories for an application using AI code generation
-->

<!-- REFERENCES:
[1] OWASP Foundation (2025). OWASP Top 10 for Web Applications.
[2] OWASP Foundation (2025). OWASP Top 10 for LLM Applications.
[3] Cloud Security Alliance (2025). MAESTRO: Agentic AI Threat Modeling Framework.
[4] Shostack, A. (2014). Threat Modeling: Designing for Security. Wiley.
[5] Schneier, B. (2024). "Code Written with AI Assistants Is Less Secure."
[6] Backslash Security. "Harnessing Prompt Rules for Secure Code Generation."
[7] OWASP. Secure Coding Practices Checklist.
[8] SecOps Solution. "Integrating SAST and DAST into Your DevOps Workflow."
[9] Bugcrowd. "Security Flash: Technical Deep Dive on Log4Shell."
-->
