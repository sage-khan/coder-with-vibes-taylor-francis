# Chapter 1: Why "Vibe Coding" Isn't Enough

<!-- PART I: Foundations of Solid Software Engineering -->
<!-- TARGET: ~5,000 words (~12 pages) -->
<!-- STATUS: Draft Template -->

## Abstract

<!-- 100-200 words summarizing the chapter -->
Defines "vibe coding" as the practice of generating code through AI prompts without understanding, reviewing, or properly integrating the output. Examines why this approach, while initially fast, leads to catastrophic failures in production. Presents research evidence showing that AI-assisted developers produce less secure code while feeling more confident, and contrasts this with the rigorous, process-driven quality culture of the Linux kernel community. Introduces the "Coder with Vibes" philosophy as the disciplined alternative.

## 1.1 The Rise of Vibe Coding

<!-- How AI assistants created a new category of developer behavior -->
<!-- The temptation of velocity over quality -->
<!-- Define the term precisely: generating code via AI without understanding or reviewing it -->

## 1.2 The Illusion of Productivity

<!-- Why AI-generated code *looks* correct but may harbor flaws -->
<!-- Security vulnerabilities hidden in plausible-looking code -->
<!-- Performance anti-patterns that AI generates confidently -->
<!-- Architectural drift from piecemeal AI generation -->

## 1.3 The Technical Debt Trap

<!-- How uncritical AI use accelerates technical debt at unprecedented rates -->
<!-- The compounding effect: AI-generated code that references other AI-generated code -->
<!-- Cost of remediation vs. cost of prevention -->

### Case Study: The SwiftShip Post-Mortem

<!-- Fictionalized case study from concept draft -->
<!-- 18 months from founding to failure -->
<!-- Python backend, React frontend, three founders -->
<!-- Built MVP in 3 months with heavy AI use -->
<!-- Collapse: no architecture, pervasive insecurity, inconsistent code -->
<!-- Root causes: no architecture (big ball of mud), SQL injection, hardcoded API keys, N+1 queries -->
<!-- Lesson: AI helps you build your own coffin faster if not used with discipline -->

## 1.4 The Evidence: What Research Tells Us

<!-- Stanford study: AI-assisted developers produce less secure code while feeling *more* confident (Perry et al., 2023) -->
<!-- Schneier analysis: "Code Written with AI Assistants Is Less Secure" (2024) -->
<!-- Apiiro: 322% increase in privilege escalation flaws in AI-heavy repositories (2025) -->
<!-- Veracode: 70%+ failure rate for secure code generation in Java; 45% of tasks introduced critical flaws (2025) -->
<!-- Georgia Tech SSLab: Vibe Security Radar findings -->

## 1.5 The Linux Kernel Contrast

<!-- The world's most successful open-source project -->
<!-- Quality through process, not talent alone -->
<!-- Every patch reviewed publicly, every contributor accountable by name -->
<!-- Greg Kroah-Hartman on the release model and review process -->
<!-- The culture of trust built on transparency and meritocracy -->
<!-- How this applies directly to AI-generated code: the AI has no accountability, the human does -->

## 1.6 Defining "Coder with Vibes"

<!-- The alternative philosophy -->
<!-- AI as a force multiplier, not a replacement for thinking -->
<!-- Full accountability for every line of code, regardless of origin -->
<!-- Using AI with discipline, understanding, and engineering judgment -->
<!-- The maintainer's standard: "If you submit it, you own it" -->

## 1.7 The Skills That Still Matter

<!-- Data structures and algorithms: Torvalds' quote about good programmers -->
<!-- System design and architectural thinking -->
<!-- Security thinking and threat modeling -->
<!-- The fundamentals that AI amplifies but cannot replace -->
<!-- Why deep understanding makes AI *more* effective, not less necessary -->

## Chapter Summary

<!-- Key takeaways in bullet form -->

<!-- FIGURES:
- Fig 1.1: The Vibe Coding vs. Disciplined AI-Augmented Coding spectrum
  Location: figures/chapter-01/fig-1.1-vibe-coding-spectrum.png
  Description: Visual spectrum showing the range from pure vibe coding (no review, no understanding) to disciplined AI-augmented development (full review, full understanding, AI as accelerator)

- Fig 1.2: Technical debt growth curves
  Location: figures/chapter-01/fig-1.2-technical-debt-curves.png
  Description: Line chart comparing technical debt accumulation: manual development, disciplined AI-augmented development, and unreviewed AI-generated code over 18 months
-->

<!-- REFERENCES:
[1] Perry, N. et al. (2023). "Do Users Write More Insecure Code with AI Assistants?" ACM CCS 2023.
[2] Schneier, B. (2024). "Code Written with AI Assistants Is Less Secure." Schneier on Security.
[3] Apiiro (2025). "AI-Generated Code: Security Risk Analysis."
[4] Veracode (2025). 2025 GenAI Code Security Report.
[5] Linux Foundation. "Trust and the Linux Kernel Development Model."
[6] Kroah-Hartman, G. (2018). "Linux Kernel Release Model." kroah.com.
[7] Torvalds, L. Quote about good programmers and data structures. Software Engineering Stack Exchange.
[8] DevOps.com. "Why AI-based Code Generation Falls Short."
-->
