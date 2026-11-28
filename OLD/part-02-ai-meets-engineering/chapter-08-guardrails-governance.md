# Chapter 8: Guardrails & Governance for AI Usage

<!-- PART II: AI Meets Software Engineering -->
<!-- TARGET: ~5,000 words (~12 pages) -->
<!-- STATUS: Draft Template -->

## Abstract

Establishes the organizational and technical guardrails required to use AI coding tools safely at scale, from individual developer practices to enterprise-wide governance policies. Covers the OWASP Top 10 for LLM Applications in practice, data privacy considerations, the human-in-the-loop principle, and audit trail requirements for regulatory compliance.

## 8.1 The Need for Guardrails

<!-- Why unconstrained AI use is a security, legal, and quality risk -->
<!-- Lessons from enterprise AI adoption failures -->
<!-- The spectrum: no guardrails → rigid prohibition → disciplined integration -->

## 8.2 OWASP Top 10 for LLM Applications in Practice

<!-- Practical mitigations for each risk -->
<!-- Prompt injection defenses: input validation, output sanitization, sandboxing -->
<!-- Insecure output handling: never trust AI output directly -->
<!-- Supply chain integrity: verifying model provenance and dependencies -->

## 8.3 Enterprise AI Governance Framework

<!-- Policy definition: acceptable use, data classification, approved tools -->
<!-- Tool selection and vetting process -->
<!-- Data classification: what code/data can be sent to AI services -->
<!-- Approved model lists and provider agreements -->
<!-- Usage monitoring and compliance reporting -->

## 8.4 Technical Guardrails

### Pre-Commit Hooks
<!-- Scanning for AI-generated code quality issues -->
<!-- Enforcing coding standards on all code regardless of origin -->

### Automated Security Scanning
<!-- SAST on all AI-generated code before merge -->
<!-- Mandatory security review for AI-generated security-sensitive code -->

### Rule Files
<!-- .windsurfrules, .cursorrules, .github/copilot-instructions.md -->
<!-- Project-wide constraints that shape AI behavior -->
<!-- Version controlling rule files alongside code -->

### Model Output Validation
<!-- Sanitization layers for AI output in production applications -->
<!-- Input/output guardrails for LLM-powered features -->

## 8.5 Data Privacy and AI

<!-- What data is sent to AI providers: code, comments, file paths, project structure -->
<!-- On-premise vs. cloud models: privacy trade-offs -->
<!-- Enterprise agreements: GitHub Copilot Enterprise, Tabnine Enterprise -->
<!-- GDPR and data residency considerations -->
<!-- Data processing agreements (DPAs) with AI providers -->

## 8.6 The Human-in-the-Loop Principle

<!-- AI proposes, human disposes -->
<!-- Mandatory code review for all AI-generated code -->
<!-- The "author accountability" standard from the Linux kernel -->
<!-- When AI autonomy is appropriate vs. when human review is mandatory -->

## 8.7 Audit Trails and Provenance

<!-- Tracking what code was AI-generated vs. human-written -->
<!-- Provenance tagging: metadata on code origin -->
<!-- Tabnine's attribution system: IP-safe code verification -->
<!-- Preparing for regulatory requirements (EU AI Act, NIST AI RMF) -->
<!-- Immutable audit trails for compliance -->

### Case Study: The GlobalBank AI Adoption

<!-- Large, regulated financial institution -->
<!-- Policy-first approach: governance before tooling -->
<!-- 6-month governance setup phase -->
<!-- Phased rollout: pilot → team → department → organization -->
<!-- Measurable outcomes: velocity gains without security regression -->

## Chapter Summary

<!-- Key takeaways -->

<!-- FIGURES:
- Fig 8.1: Enterprise AI governance framework diagram
  Location: figures/chapter-08/fig-8.1-governance-framework.png
  Description: Layered diagram showing Policy → Process → Technical Controls → Monitoring

- Fig 8.2: Technical guardrails in the CI/CD pipeline
  Location: figures/chapter-08/fig-8.2-guardrails-pipeline.png
  Description: Pipeline diagram showing pre-commit hooks, SAST, code review gates, and deployment gates

- Fig 8.3: Data flow diagram for AI tools
  Location: figures/chapter-08/fig-8.3-ai-data-flow.png
  Description: Diagram showing what data flows from developer → AI provider → back to developer, with privacy boundaries marked
-->

<!-- REFERENCES:
[1] OWASP Foundation (2025). OWASP Top 10 for LLM Applications.
[2] OWASP. "Prompt Injection." genai.owasp.org.
[3] Tabnine Docs. "Provenance and Attribution."
[4] Microsoft. "Enterprise AI Services Code of Conduct."
[5] VerifyWise. "AI Governance Lifecycle."
[6] European Parliament (2024). EU Artificial Intelligence Act.
[7] NIST (2024). AI Risk Management Framework.
[8] Pangea.cloud. "Logging: Ensuring Robustness and Transparency in AI Apps."
-->
