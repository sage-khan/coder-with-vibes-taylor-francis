# Appendix B: Security Cheatsheets

<!-- TARGET: ~3,000 words -->
<!-- STATUS: Draft Template -->

Quick-reference security guides for AI-augmented developers.

## B.1 OWASP Top 10 (2025) Mitigation Checklist

<!-- One-line mitigation for each OWASP Top 10 vulnerability -->
<!-- Code snippets showing secure vs. insecure patterns -->

## B.2 OWASP Top 10 for LLM Applications (2025) Mitigation Checklist

<!-- One-line mitigation for each LLM-specific risk -->
<!-- Practical implementation guidance -->

## B.3 Secure Coding Checklist — Python

<!-- Input validation patterns -->
<!-- Parameterized queries with SQLAlchemy -->
<!-- Secret management with environment variables -->
<!-- Secure HTTP headers with Flask/Django -->
<!-- Dependency scanning with Safety/pip-audit -->

## B.4 Secure Coding Checklist — JavaScript/TypeScript

<!-- Input validation patterns (Zod, Joi) -->
<!-- Parameterized queries with Prisma/Knex -->
<!-- XSS prevention in React/Vue -->
<!-- CORS configuration -->
<!-- npm audit and Snyk integration -->

## B.5 Secure Coding Checklist — Go

<!-- Input validation patterns -->
<!-- SQL injection prevention with database/sql -->
<!-- Secure HTTP configuration -->
<!-- Memory safety considerations -->

## B.6 Docker Security Hardening Checklist

<!-- Non-root user -->
<!-- Minimal base image (distroless/alpine) -->
<!-- No secrets in images -->
<!-- Image scanning (Trivy) -->
<!-- Read-only filesystem where possible -->
<!-- Resource limits (CPU, memory) -->

## B.7 CI/CD Security Checklist

<!-- SAST integration -->
<!-- SCA (dependency scanning) -->
<!-- Secret scanning -->
<!-- Image scanning -->
<!-- Signed commits -->
<!-- Protected branches -->

## B.8 Dependency Vulnerability Management Workflow

<!-- Step-by-step process for handling CVEs -->
<!-- Triage, assess, patch, verify, deploy -->
