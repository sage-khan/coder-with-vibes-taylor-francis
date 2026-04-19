# Coder with Vibes: Not a Vibe Coder

**The Modern Developer's Blueprint for AI-Augmented Software Engineering Excellence**

---

## Book Details

| Field | Value |
|---|---|
| **Title** | Coder with Vibes: Not a Vibe Coder |
| **Authors** | Muhammad Danyal (Dan "Sage") Khan, Shazia Raza (a.k.a. Rahim Ali), Syeda Ayesha Zeeshan |
| **Publisher** | Taylor & Francis Group, LLC |
| **ISBN (Hardback)** | 978-1-041-25622-9 |
| **ISBN (eBook)** | 978-1-003-74757-4 |
| **ISBN (Paperback)** | 978-1-041-25627-4 |
| **Due Date** | 31 August 2026 |
| **Manuscript Length** | ~100,000 words |
| **Estimated Pages** | ~260 |
| **Illustrations** | ~50 figures and tables |
| **Structure** | 20 chapters across 4 parts + Appendices |

---

## Overview

This book bridges the gap between the explosive adoption of AI coding assistants and the disciplined software engineering practices that produce reliable, secure, and maintainable software. It directly addresses the "vibe coding" phenomenon — the practice of relying on AI-generated code without understanding, reviewing, or properly integrating it — and offers a structured alternative: becoming a *Coder with Vibes*.

The book is grounded in the philosophy that **AI is a powerful collaborator, not a replacement for engineering discipline**. Inspired by the rigor of Linux kernel development, it teaches developers how to leverage AI tools (GitHub Copilot, Windsurf, Gemini Code Assist, Claude, Tabnine) while maintaining full ownership, understanding, and accountability for every line of code.

### Core Thesis

> "Bad programmers worry about the code. Good programmers worry about data structures and their relationships." — Linus Torvalds

AI can generate code at unprecedented speed, but research shows:
- **30–50% of AI-generated code suggestions** can contain security vulnerabilities (Stanford/Schneier, 2024; Veracode, 2025)
- **322% increase in privilege escalation flaws** in repositories with significant AI-generated code (Apiiro, 2025)
- **70%+ failure rate** for secure code generation in Java projects (Veracode, 2025)
- **45% of development tasks analyzed** by LLMs introduced critical flaws (Veracode GenAI Code Security Report, 2025)

This book equips developers with the foundational knowledge and workflows to use AI effectively without falling into these traps.

### Target Audience

- **Primary**: Professional software developers (2–10 years experience) adopting AI tools
- **Secondary**: Computer science students, technical leads, DevOps/DevSecOps engineers
- **Tertiary**: CTOs, engineering managers evaluating AI tool adoption strategies

### What Makes This Book Different

1. **Linux-first foundation**: Uses Linux as the foundational platform to teach how software, filesystems, processes, and networking actually work — knowledge essential for understanding coding, cloud deployment, and containerization
2. **Security-first throughout**: Not a single "security chapter" but security integrated into every topic, from prompting to deployment
3. **SDLC-integrated AI**: Maps AI assistance to every phase of the Software Development Lifecycle, not just code completion
4. **Practitioner-authored**: Written by working engineers with deep Linux and security backgrounds, not AI researchers or journalists
5. **Tool-agnostic principles**: Covers multiple AI assistants (Copilot, Windsurf, Gemini, Claude, Tabnine) with transferable techniques

---

## Detailed Book Outline

### Front Matter

#### Foreword (In the Spirit of a Linux Kernel Maintainer)
- The culture of code review, public accountability, and trust in the kernel community
- Why AI-generated code demands the same scrutiny as any contributor's patch
- The maintainer's perspective: "If you submit a patch, *you* are the author"

#### Preface
- The authors' journeys from traditional development to AI-augmented workflows
- Personal experiences with both the promise and peril of AI coding tools
- Why this book exists: the gap between AI hype and engineering reality

#### How to Use This Book
- Reader personas: The Newcomer, The Skeptic, The Enthusiast, The Leader
- Chapter dependency map and suggested reading paths
- Icon legend: Security Alert, AI Prompt Example, Linux Insight, Best Practice, Anti-Pattern Warning

---

### Part I — Foundations of Solid Software Engineering

> *"You cannot effectively use AI for coding if you don't understand coding itself."*

This part establishes the non-negotiable engineering foundations that every developer must master before — and while — using AI tools.

---

#### Chapter 1: Why "Vibe Coding" Isn't Enough (~5,000 words)

**Abstract**: Defines "vibe coding" as the practice of generating code through AI prompts without understanding, reviewing, or properly integrating the output. Examines why this approach, while initially fast, leads to catastrophic failures in production.

**Key Pointers**:
- **The Rise of Vibe Coding**: How AI assistants created a new category of developer behavior; the temptation of velocity over quality
- **The Illusion of Productivity**: Why AI-generated code *looks* correct but may harbor security flaws, performance issues, and architectural anti-patterns
- **The Technical Debt Trap**: How uncritical AI use accelerates technical debt accumulation at an unprecedented rate; the "SwiftShip" post-mortem case study
- **Research Evidence**: Stanford study showing developers using AI produce less secure code while feeling *more* confident about security (Schneier, 2024); Apiiro's 322% increase finding
- **The Linux Kernel Contrast**: How the world's most successful open-source project maintains quality through process, not talent alone — every patch reviewed publicly, every contributor accountable
- **Defining "Coder with Vibes"**: The alternative philosophy — using AI with discipline, understanding, and full accountability; AI as a force multiplier, not a replacement for thinking
- **The Skills That Still Matter**: Data structures, algorithms, system design, security thinking — the fundamentals that AI amplifies but cannot replace

**Figures**:
- Fig 1.1: The Vibe Coding vs. Disciplined AI-Augmented Coding spectrum
- Fig 1.2: Technical debt growth curves — manual vs. unreviewed AI-generated code

---

#### Chapter 2: Pillars of Quality Code (~5,000 words)

**Abstract**: Establishes the timeless principles of code quality — readability, maintainability, reliability, and performance — that serve as the foundation for evaluating and improving any code, whether human-written or AI-generated.

**Key Pointers**:
- **Readability First**: Naming conventions (descriptive, intent-revealing names), consistent formatting, meaningful comments that explain "why" not "what"; code is read 10x more than it is written
- **SOLID Principles in Practice**: Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion — with practical code examples in Python and JavaScript
- **Clean Architecture**: Robert C. Martin's concentric circles; the Dependency Rule (all dependencies point inward); separating domain logic from infrastructure
- **Design Patterns That Matter**: Factory, Strategy, Observer, Repository — when to use them and when AI suggests them unnecessarily
- **Code Smells and Anti-Patterns**: God classes, long methods, feature envy, shotgun surgery; how to detect them in AI-generated code
- **Maintainability Metrics**: Cyclomatic complexity, cognitive complexity, coupling/cohesion; using tools (SonarQube, ESLint, Pylint) to enforce quality gates
- **The "AI Review" Mindset**: Treating every AI suggestion as a junior developer's pull request — review it, understand it, improve it, or reject it

**Figures**:
- Fig 2.1: Clean Architecture concentric layers diagram
- Fig 2.2: SOLID principles visual summary with code examples
- Fig 2.3: Code quality metrics dashboard example

---

#### Chapter 3: Security First — Always (~5,000 words)

**Abstract**: Establishes a security-first mindset by covering the most critical web application vulnerabilities, secure coding practices, and the specific risks introduced by AI-generated code.

**Key Pointers**:
- **The Security Mindset**: Why security must be proactive (built-in), not reactive (bolted-on); the cost of breaches vs. the cost of prevention
- **OWASP Top 10 (2025)**: Injection, Broken Authentication, Sensitive Data Exposure, XXE, Broken Access Control, Security Misconfiguration, XSS, Insecure Deserialization, Using Components with Known Vulnerabilities, Insufficient Logging — with code examples of each
- **OWASP Top 10 for LLM Applications (2025)**: Prompt Injection, Insecure Output Handling, Training Data Poisoning, Model Denial of Service, Supply Chain Vulnerabilities, Sensitive Information Disclosure, Insecure Plugin Design, Excessive Agency, Overreliance, Model Theft
- **AI-Specific Security Risks**: How AI generates code with SQL injection flaws, missing input validation, hardcoded secrets, insecure defaults, and improper error handling
- **Defensive Programming**: Input validation (whitelist over blacklist), parameterized queries, output encoding, the principle of least privilege
- **SAST and DAST Integration**: Static Application Security Testing (Semgrep, Bandit, CodeQL) and Dynamic Application Security Testing (OWASP ZAP, Burp Suite) in CI/CD pipelines
- **The Log4Shell Case Study**: Anatomy of a supply chain vulnerability — how a single dependency devastated the internet and what it teaches about dependency management
- **Threat Modeling for AI-Augmented Systems**: Using STRIDE methodology; the MAESTRO framework (Cloud Security Alliance) for agentic AI threat modeling

**Figures**:
- Fig 3.1: OWASP Top 10 (2025) visual overview
- Fig 3.2: SAST/DAST integration in CI/CD pipeline diagram
- Fig 3.3: Threat modeling STRIDE framework applied to an AI-augmented application

---

#### Chapter 4: Project Structure & Environment Mastery (~5,000 words)

**Abstract**: Covers the essential skills of organizing codebases, managing dependencies, and configuring development environments — with a deep foundation in Linux fundamentals that underpin all modern software development and cloud deployment.

**Key Pointers**:
- **Why Linux Matters for Every Developer**: The Linux kernel as the foundation of the modern internet, cloud computing (AWS, GCP, Azure all run Linux), Android, containers (Docker runs on Linux), and embedded systems; understanding Linux is understanding how software actually works
- **Linux Fundamentals for Developers**:
  - The filesystem hierarchy (`/`, `/home`, `/etc`, `/var`, `/usr`, `/tmp`, `/opt`) and why it matters for project layout
  - File permissions (rwx, chmod, chown, umask) — the security model that Docker and Kubernetes inherit
  - Process management (`ps`, `top`, `htop`, `kill`, `systemd`, `journalctl`) — understanding what your code does when it runs
  - Shell scripting basics (bash) — automating repetitive tasks, build scripts, CI/CD steps
  - Networking fundamentals (`ip`, `ss`, `curl`, `dig`, DNS, ports, firewalls) — essential for API development and debugging
  - Package management (apt, dnf, pip, npm, cargo) — how dependencies work at the OS and language level
  - Environment variables and configuration — the 12-Factor App methodology
- **Language-Specific Project Layouts**: Python (src layout, pyproject.toml, virtual environments with venv/poetry), Node.js (package.json, src/tests structure, nvm), Go (modules, standard project layout), Rust (cargo workspace)
- **Monorepo vs. Polyrepo**: Trade-offs, tooling (Nx, Turborepo, Bazel), and when to use each
- **Dependency Management**: Lock files, semantic versioning, vulnerability scanning (Dependabot, Snyk, Trivy), the importance of pinning versions
- **Version Control with Git**: Branching strategies (trunk-based, GitFlow), commit conventions, pull request best practices, reverting broken AI code, `.gitignore` for AI-generated artifacts
- **AI-Assisted Project Scaffolding**: Using AI to generate project structure prompts, Cookiecutter/Yeoman templates, and validating AI-proposed layouts against best practices

**Figures**:
- Fig 4.1: Linux filesystem hierarchy diagram
- Fig 4.2: Python vs. Node.js vs. Go standard project layouts (side-by-side)
- Fig 4.3: Git branching strategy comparison (trunk-based vs. GitFlow)

---

#### Chapter 5: Documentation as a First-Class Citizen (~5,000 words)

**Abstract**: Treats documentation not as an afterthought but as a critical engineering artifact. Covers code-level documentation, API specs, architectural decision records, and how AI can assist — and mislead — in documentation generation.

**Key Pointers**:
- **The Documentation Spectrum**: Code comments → Docstrings → README → API docs → Architecture Decision Records (ADRs) → Runbooks → User guides
- **Code-Level Documentation**: When and how to write meaningful comments; docstring standards (Python docstrings, JSDoc, Javadoc, GoDoc); auto-generation tools (Sphinx, TypeDoc, GoDoc)
- **API Documentation**: OpenAPI/Swagger specification; designing API-first; keeping docs and code in sync; versioning API documentation
- **Architecture Decision Records (ADRs)**: The ADR format (Context, Decision, Consequences); maintaining a decision log; AWS and Google best practices for ADRs
- **README-Driven Development**: Writing the README before the code; defining intent, installation, usage, and contribution guidelines upfront
- **AI-Assisted Documentation**: Using LLMs to generate docstrings, explain complex code, draft READMEs, and update wikis; the risks (AI-generated docs can be plausible but wrong); human review is mandatory
- **Documentation Quality Assurance**: Checklists for documentation review; treating outdated docs as defects; CI integration for doc generation and link checking
- **The CONTEXT.md and INDEX.md Pattern**: Managing AI context windows through structured project documentation files

**Figures**:
- Fig 5.1: Documentation spectrum from code comments to user guides
- Fig 5.2: ADR template and example
- Fig 5.3: AI-assisted documentation workflow with review gates

---

### Part II — AI Meets Software Engineering

> *"The AI is just another contributor. But it has no sense of accountability."*

This part examines AI coding tools in depth — their evolution, how to communicate with them effectively, how to constrain their behavior, and how to rigorously test their output.

---

#### Chapter 6: The Evolution of AI Coding Assistants (~5,000 words)

**Abstract**: Traces the evolution from simple autocomplete to agentic AI coding systems. Provides a thorough comparison of major tools, their architectures, capabilities, and limitations.

**Key Pointers**:
- **From Autocomplete to Agents**: The progression — syntax highlighting → IntelliSense → Copilot (2021) → chat-based assistants → agentic IDEs (2024–2025)
- **How LLMs Work (for Developers)**: Tokens, context windows, attention mechanisms, temperature/top-p; why understanding these matters for effective prompting
- **Tool Landscape Deep Dive**:
  - **GitHub Copilot**: Inline completions, chat, workspace agents, code review; integration with VS Code and JetBrains
  - **Windsurf (Codeium)**: Agentic IDE, Cascade AI, Flows, multi-file editing, deep codebase understanding
  - **Google Gemini Code Assist**: Standard vs. Enterprise; code customization with private codebases; Google Cloud integration
  - **Claude (Anthropic)**: Constitutional AI approach, extended thinking, Artifacts, strong reasoning capabilities
  - **Tabnine**: Privacy-focused, on-premise deployment, IP provenance and attribution, enterprise indemnification
  - **JetBrains AI Assistant**: IDE-native integration, multi-model support
  - **Amazon CodeWhisperer / Q Developer**: AWS integration, security scanning
  - **Cursor**: AI-first editor, multi-model support, Composer for multi-file edits
- **Capabilities Matrix**: Code completion, chat/explanation, multi-file editing, debugging, testing, refactoring, documentation, deployment — rated per tool
- **Limitations of Current AI**: Hallucinations (generating plausible but incorrect code), context window limits, lack of true understanding, inability to reason about runtime behavior, stale training data
- **The Context Rotting Problem**: How LLM attention degrades over long conversations; the "attention budget" concept

**Figures**:
- Fig 6.1: Timeline of AI coding assistant evolution (2018–2025)
- Fig 6.2: AI coding tools comparison matrix
- Fig 6.3: LLM architecture simplified diagram (tokens, attention, generation)

---

#### Chapter 7: Prompt Engineering for Code (~5,000 words)

**Abstract**: Teaches systematic prompt engineering techniques specifically for code generation, moving beyond "just ask the AI" to structured, reproducible prompting strategies that yield secure, high-quality output.

**Key Pointers**:
- **The Five Pillars of Effective Prompts**: Context, Instruction, Persona, Format, Examples (CIPFE framework)
- **Persona-Driven Prompting**: Assigning the AI a specific expert role ("Act as a senior security engineer reviewing this code for OWASP Top 10 vulnerabilities"); how personas constrain and focus output
- **Context Engineering**: Providing the right amount of context — too little yields generic code, too much overwhelms the attention window; the `CONTEXT.md` pattern; using project rules files (.cursorrules, .windsurfrules)
- **Few-Shot Prompting**: Providing examples of desired input/output pairs; teaching the AI your project's coding style, error handling patterns, and naming conventions
- **Chain-of-Thought and Multi-Step Prompting**: Breaking complex tasks into sequential prompts; prompt chaining for architecture → implementation → testing → review
- **Constraint-Based Prompting**: Explicitly specifying what the AI must NOT do ("Do not use `eval()`, do not hardcode credentials, do not use deprecated APIs"); security-focused constraints
- **Prompt Templates and Libraries**: Building reusable prompt templates for common tasks (CRUD generation, test writing, refactoring, security review); versioning prompts alongside code
- **Anti-Patterns in Prompting**: Vague instructions, missing constraints, over-prompting (too much context), prompt injection risks in application-level prompts

**Figures**:
- Fig 7.1: The CIPFE (Context, Instruction, Persona, Format, Examples) framework diagram
- Fig 7.2: Prompt chaining workflow for a feature implementation
- Fig 7.3: Good prompt vs. bad prompt comparison with output analysis

---

#### Chapter 8: Guardrails & Governance for AI Usage (~5,000 words)

**Abstract**: Establishes the organizational and technical guardrails required to use AI coding tools safely at scale — from individual developer practices to enterprise-wide governance policies.

**Key Pointers**:
- **The Need for Guardrails**: Why unconstrained AI use is a security, legal, and quality risk; lessons from enterprise AI adoption failures
- **OWASP Top 10 for LLM Applications (2025) in Practice**: Practical mitigations for each risk — prompt injection defenses, output sanitization, supply chain integrity
- **Enterprise AI Governance Framework**: Policy definition, tool selection and vetting, data classification (what code/data can be sent to AI services), approved model lists, usage monitoring
- **Technical Guardrails**:
  - Pre-commit hooks that scan for AI-generated code quality issues
  - Automated security scanning (SAST) on all AI-generated code before merge
  - Rule files (.windsurfrules, .cursorrules, .github/copilot-instructions.md) to constrain AI behavior project-wide
  - Model output validation and sanitization layers
- **Data Privacy and AI**: What data is sent to AI providers; on-premise vs. cloud models; enterprise agreements (GitHub Copilot Enterprise, Tabnine Enterprise); GDPR and data residency considerations
- **The Human-in-the-Loop Principle**: AI proposes, human disposes; mandatory code review for all AI-generated code; the "author accountability" standard from the Linux kernel
- **Audit Trails and Provenance**: Tracking what code was AI-generated; provenance tagging; Tabnine's attribution system; preparing for regulatory requirements
- **The GlobalBank Case Study**: How a large financial institution rolled out AI safely — policy-first approach, phased rollout, continuous monitoring

**Figures**:
- Fig 8.1: Enterprise AI governance framework diagram
- Fig 8.2: Technical guardrails in the CI/CD pipeline
- Fig 8.3: Data flow diagram showing what information AI tools access

---

#### Chapter 9: Testing & Validation of AI-Generated Code (~5,000 words)

**Abstract**: Covers the complete testing strategy required to validate AI-generated code, from unit tests to property-based testing, fuzz testing, and integration with TDD/BDD workflows.

**Key Pointers**:
- **The Testing Imperative**: Why testing AI-generated code is even more critical than testing human-written code; AI's tendency to generate "happy path" code that fails on edge cases
- **Unit Testing Fundamentals**: Writing effective unit tests; the AAA pattern (Arrange, Act, Assert); testing frameworks (pytest, Jest, Go testing); code coverage as a metric (and its limitations)
- **AI-Assisted Test Generation**: Using AI to generate test cases from code; the "write the test first, then ask AI to write the code" workflow; validating AI-generated tests
- **Test-Driven Development (TDD) with AI**: Red-Green-Refactor cycle augmented by AI; writing failing tests first, then using AI to make them pass; the discipline of not accepting untested AI output
- **Behavior-Driven Development (BDD)**: Gherkin syntax (Given-When-Then); using AI to translate business requirements into BDD scenarios; Cucumber, Behave, Playwright integration
- **Property-Based Testing**: Hypothesis (Python), fast-check (JS); defining invariants that must always hold; catching edge cases AI-generated code misses
- **Fuzz Testing**: AFL, libFuzzer; feeding random/malformed inputs to find crashes and security vulnerabilities; particularly effective for validating AI-generated parsers and input handlers
- **Mutation Testing**: Testing the quality of your tests; tools (Stryker, mutmut); verifying that tests actually catch bugs, not just achieve coverage
- **Integration and End-to-End Testing**: Testing AI-generated components in the context of the full system; Playwright for E2E; contract testing for microservices
- **Benchmarking AI Code Quality**: Using SWE-bench, HumanEval, and similar benchmarks to understand AI model capabilities; what these benchmarks do and don't measure

**Figures**:
- Fig 9.1: TDD with AI workflow diagram
- Fig 9.2: Testing pyramid adapted for AI-generated code
- Fig 9.3: Property-based testing vs. example-based testing comparison

---

### Part III — Workflows & Toolchains

> *"A disciplined workflow is what separates a professional from a hobbyist."*

This part provides hands-on, practical guidance for integrating AI into every phase of the development lifecycle.

---

#### Chapter 10: IDEs, CLIs & The Developer Toolkit (~5,000 words)

**Abstract**: Covers the essential developer environment — from AI-native IDEs to command-line mastery — that forms the daily workspace of a productive, AI-augmented developer.

**Key Pointers**:
- **The Modern IDE Landscape**: VS Code + extensions, JetBrains IDEs, Windsurf, Cursor; configuring for AI-augmented development; workspace settings, keybindings, extension recommendations
- **Terminal Mastery (Linux CLI)**:
  - Essential commands: `grep`, `find`, `sed`, `awk`, `xargs`, `jq`, `curl`, `ssh`
  - Pipeline composition: combining small tools into powerful workflows (`cat access.log | grep 404 | awk '{print $7}' | sort | uniq -c | sort -rn`)
  - Terminal multiplexers: `tmux`, `screen` — managing multiple sessions
  - Modern CLI tools: `ripgrep` (rg), `fd`, `bat`, `exa/eza`, `fzf`, `zoxide`, `delta`
- **AI-Enhanced Terminals**: Warp (AI-integrated terminal), GitHub Copilot CLI, natural language to command translation
- **Shell Scripting for Automation**: Bash scripting fundamentals; automating build, test, and deployment tasks; making scripts idempotent and safe
- **Build Tools and Task Runners**: Make, just, task, npm scripts, Poetry scripts; understanding build systems (CMake, Gradle, cargo)
- **Containerized Development Environments**: Dev Containers, Docker Compose for development, Nix for reproducible environments
- **Linters, Formatters, and Quality Tools**: ESLint, Prettier, Black, isort, Ruff, gofmt, clippy; pre-commit hooks; EditorConfig for cross-IDE consistency

**Figures**:
- Fig 10.1: Modern developer environment architecture diagram
- Fig 10.2: Terminal pipeline composition examples
- Fig 10.3: Pre-commit hook workflow diagram

---

#### Chapter 11: From Idea to Architecture (~5,000 words)

**Abstract**: Demonstrates how AI can assist in the crucial early phases of software development — requirements gathering, system design, and architectural planning — while maintaining the developer's role as the ultimate decision-maker.

**Key Pointers**:
- **Requirements Engineering with AI**: Using AI to brainstorm requirements, identify edge cases, generate user stories; the risk of AI hallucinating requirements that sound plausible
- **System Design Principles**: Separation of concerns, modularity, loose coupling, high cohesion; designing for change and testability
- **Architectural Patterns**: Monolith, microservices, serverless, event-driven; when to use each; AI's tendency to over-architect (suggesting microservices when a monolith is appropriate)
- **Diagramming with AI**: C4 model (Context, Container, Component, Code); UML sequence and class diagrams; using AI to generate Mermaid/PlantUML diagrams from descriptions; draw.io for visual architecture
- **API Design**: REST vs. GraphQL vs. gRPC; API-first design; OpenAPI specification; using AI to generate API schemas from requirements
- **Database Design**: Relational vs. NoSQL selection criteria; schema design principles; data modeling with AI assistance; normalization vs. denormalization trade-offs
- **Architecture Decision Records (ADRs)**: When and how to use them; AI-assisted ADR generation; maintaining a decision log
- **The SDLC in Practice**: Agile, Scrum, Kanban — integrating AI into sprint workflows; AI in backlog grooming, estimation, and planning

**Figures**:
- Fig 11.1: C4 model example for a web application
- Fig 11.2: SDLC phases with AI integration points
- Fig 11.3: Architecture pattern decision tree

---

#### Chapter 12: AI-Augmented Code Generation (~5,000 words)

**Abstract**: The core hands-on chapter — demonstrates practical workflows for using AI to generate, refactor, and improve code across multiple languages, with strict quality and security review at every step.

**Key Pointers**:
- **The Generation-Review Cycle**: AI generates → human reviews → human refines → AI iterates; never accept first output blindly
- **Scaffolding Projects with AI**: Generating boilerplate, project structures, configuration files; validating against best practices from Chapter 4
- **Feature Implementation Workflow**: Requirement → prompt design → AI generation → code review → testing → integration; worked examples in Python, JavaScript, and Go
- **Refactoring with AI**: Identifying code smells (from Chapter 2) and using AI to suggest improvements; extract method, rename variable, replace conditional with polymorphism
- **Cross-Language Translation**: Using AI to port code between languages; common pitfalls (idiom translation, runtime behavior differences)
- **Working with Legacy Code**: AI-assisted code comprehension; generating tests for untested legacy code; incremental modernization
- **Multi-File Editing**: Using agentic features (Windsurf Cascade, Cursor Composer) for changes that span multiple files; the importance of atomic commits
- **The AI "Pair Programming" Session**: Structuring a productive session with AI — setting context, iterating on feedback, knowing when to abandon a prompt and start fresh

**Figures**:
- Fig 12.1: AI-augmented code generation workflow
- Fig 12.2: Before/after refactoring examples
- Fig 12.3: Multi-file editing session architecture

---

#### Chapter 13: Debugging & Observability (~5,000 words)

**Abstract**: Covers the art and science of debugging — both traditional techniques and AI-assisted approaches — along with the observability infrastructure needed to understand system behavior in production.

**Key Pointers**:
- **Systematic Debugging**: The scientific method applied to bugs — observe, hypothesize, test, conclude; avoiding "shotgun debugging"
- **AI-Assisted Debugging**: Pasting error messages and stack traces to AI for analysis; asking AI to explain unfamiliar error patterns; the danger of AI-suggested fixes that mask root causes
- **Debugging Tools**: Language-specific debuggers (pdb, node --inspect, delve), browser DevTools, database query analyzers; remote debugging
- **Structured Logging**: JSON logging, log levels, correlation IDs for distributed systems; structured logging libraries (structlog, winston, zerolog)
- **The Three Pillars of Observability**: Logs, Metrics, Traces; why all three are needed; the difference between monitoring and observability
- **Observability Stack**: OpenTelemetry for instrumentation; Prometheus + Grafana for metrics; Jaeger/Tempo for distributed tracing; ELK/Loki for log aggregation; Sentry for error tracking
- **AI Observability**: Monitoring LLM API calls, token usage, latency, error rates; tools (Helicone, LangSmith, Langfuse); observability for AI-powered features
- **Post-Mortem Culture**: Blameless post-mortems; writing effective incident reports; learning from failures; the SRE approach to reliability

**Figures**:
- Fig 13.1: The three pillars of observability diagram
- Fig 13.2: OpenTelemetry instrumentation architecture
- Fig 13.3: AI-assisted debugging workflow

---

#### Chapter 14: Containerization & Deployment (~5,000 words)

**Abstract**: Provides a comprehensive guide to containerizing applications with Docker, orchestrating with Kubernetes, and building CI/CD pipelines — all with AI assistance and a strong Linux foundation.

**Key Pointers**:
- **Containers Demystified (Linux Foundations)**: What containers actually are — Linux namespaces (PID, network, mount, user), cgroups (resource limits), union filesystems (OverlayFS); why understanding Linux is prerequisite to understanding Docker
- **Docker Fundamentals**:
  - Dockerfile best practices: multi-stage builds, minimal base images (alpine, distroless), layer caching optimization, non-root users, `.dockerignore`
  - Docker Compose for multi-service development environments
  - Image security: scanning with Trivy, no secrets in images, pinning base image digests
- **AI-Generated Dockerfiles**: Using AI to generate Dockerfiles; common mistakes AI makes (bloated images, running as root, exposing unnecessary ports, missing health checks); review checklist
- **Container Orchestration (Kubernetes Essentials)**: Pods, Deployments, Services, ConfigMaps, Secrets, Ingress; when you need K8s and when you don't
- **CI/CD Pipeline Design**:
  - Pipeline stages: lint → test → security scan → build → deploy
  - Tools: GitHub Actions, GitLab CI, Jenkins; choosing the right tool
  - AI-assisted pipeline generation: using AI to write workflow YAML; validating against best practices
  - GitOps: infrastructure as code, declarative deployments, ArgoCD/Flux
- **Deployment Strategies**: Blue-green, canary, rolling updates; feature flags; progressive delivery
- **Cloud Deployment Patterns**: Platform-as-a-Service (Railway, Render, Fly.io), serverless (AWS Lambda, Cloud Functions), managed Kubernetes (EKS, GKE, AKS)
- **Environment Parity**: Dev/staging/production consistency; the 12-Factor App methodology

**Figures**:
- Fig 14.1: Linux container primitives (namespaces, cgroups) diagram
- Fig 14.2: Multi-stage Docker build example
- Fig 14.3: CI/CD pipeline with security gates diagram
- Fig 14.4: Deployment strategies comparison

---

#### Chapter 15: Team Onboarding & AI Integration (~5,000 words)

**Abstract**: Addresses the human side of AI adoption — how to onboard developers onto AI tools, establish team conventions, and create a culture where AI amplifies rather than diminishes engineering quality.

**Key Pointers**:
- **The Onboarding Challenge**: Different skill levels, varying AI familiarity, resistance to change; creating a structured onboarding program
- **Establishing Team AI Conventions**: Shared prompt libraries, coding standards for AI-generated code, mandatory review policies, rule files (.windsurfrules, .cursorrules)
- **Pair Programming with AI**: How to structure AI-augmented pair programming sessions; the navigator-driver model adapted for AI
- **Knowledge Sharing**: Building an internal wiki of effective prompts, AI anti-patterns, and lessons learned; brown bag sessions; code review as a learning tool
- **Code Review in the AI Era**: What to look for in AI-generated code; the expanded review checklist (security, performance, style, tests, architecture fit); automated vs. manual review
- **Skill Development**: Continuous learning paths; the risk of skill atrophy ("use it or lose it"); maintaining fundamentals through deliberate practice
- **Measuring AI Impact**: Metrics that matter (cycle time, defect rate, security vulnerability count, developer satisfaction) vs. vanity metrics (lines of code, number of AI suggestions accepted)
- **Managing the Transition**: From AI-curious to AI-native team; handling resistance; celebrating quality over velocity

**Figures**:
- Fig 15.1: Team AI onboarding program structure
- Fig 15.2: Code review checklist for AI-generated code
- Fig 15.3: AI impact measurement dashboard

---

#### Chapter 16: Performance, Cost & Scalability (~5,000 words)

**Abstract**: Addresses the performance characteristics of AI-generated code and the cost management of AI tool usage — ensuring AI adoption is both technically sound and financially sustainable.

**Key Pointers**:
- **Benchmarking AI-Generated Code**: Profiling tools (cProfile, perf, Chrome DevTools profiler); identifying performance bottlenecks in AI output; common AI performance anti-patterns (N+1 queries, unnecessary allocations, inefficient algorithms)
- **AI Code Quality Benchmarks**: SWE-bench, HumanEval, MBPP; understanding what these measure and their limitations; using benchmarks to select the right model for your use case
- **Optimizing AI Calls: Managing Tokens and Latency**: Prompt optimization (shorter, more efficient prompts); response caching (15–30% cost reduction for repetitive queries); batching prompts; model tiering (routing simple tasks to cheaper models)
- **Cost Governance and Management**: Token budgets per developer/team; model tier selection (when to use GPT-4o vs. smaller models); monitoring tools (Helicone); alert thresholds for spending
- **Performance Optimization Strategies**: Algorithm complexity analysis; database query optimization; caching strategies (Redis, CDN); lazy loading; connection pooling
- **Scalability Considerations**: Horizontal vs. vertical scaling; stateless design; database scaling patterns; message queues for async processing
- **The Total Cost of AI Adoption**: License costs, compute costs, training costs, opportunity costs; building a business case for AI tools

**Figures**:
- Fig 16.1: AI cost optimization strategies diagram
- Fig 16.2: Model tiering architecture (routing requests by complexity)
- Fig 16.3: Performance profiling workflow

---

### Part IV — Beyond the Code

> *"Our professional responsibility extends beyond technical correctness."*

This part addresses the ethical, legal, and future-looking aspects of AI-augmented software development.

---

#### Chapter 17: Ethics, Licensing & Community (~5,000 words)

**Abstract**: Examines the ethical, legal, and community dimensions of AI-augmented development — from copyright and licensing to bias, transparency, and the developer's role in responsible AI use.

**Key Pointers**:
- **Open Source vs. Proprietary Licensing**: Permissive (MIT, Apache 2.0, BSD) vs. copyleft (GPL, AGPL); choosing the right license; the "viral" nature of copyleft
- **AI-Generated Code and Copyright**: The human authorship requirement; "the prompt is not enough" (US Copyright Office ruling); copyright for hybrid works; the infringement risk (AI reproducing copyrighted training data)
- **IP Indemnification**: Tabnine's enterprise indemnification; GitHub Copilot's code reference filtering; understanding your legal exposure
- **Bias in AI-Generated Code**: How training data biases manifest in code suggestions (gendered variable names, culturally specific assumptions, accessibility gaps); mitigation strategies
- **Transparency and Disclosure**: When to disclose AI use; regulatory requirements (EU AI Act); organizational policies on AI-generated code attribution
- **The Developer's Ethical Responsibility**: Building software that is accessible, inclusive, and respectful of user privacy; the social impact of code
- **Building Healthy Open-Source Communities**: CONTRIBUTING.md, Codes of Conduct, the Linux kernel community as a model of rigorous but productive collaboration
- **Regulatory Landscape**: EU AI Act implications for developers; US export controls on AI; global regulatory trends

**Figures**:
- Fig 17.1: Software licensing decision tree
- Fig 17.2: AI-generated code copyright decision flowchart
- Fig 17.3: EU AI Act risk classification levels

---

#### Chapter 18: Case Studies & Interviews (~5,000 words)

**Abstract**: Brings the book's principles to life through detailed case studies and fictionalized interviews that demonstrate both the successes and failures of AI-augmented development.

**Key Pointers**:
- **Interview with a Linux Kernel Maintainer**: The culture of code review, public accountability, and trust; how AI-generated patches should be treated; "bad programmers worry about the code, good programmers worry about data structures"
- **The Startup That "Vibed" Too Hard (SwiftShip Post-Mortem)**: 18 months from founding to failure; no architecture, pervasive insecurity, inconsistent code; the cost of prioritizing velocity over discipline
- **The Enterprise That Adopted AI Safely (GlobalBank)**: Policy-first approach; 6-month governance setup; phased rollout; tool vetting process; measurable outcomes
- **The Solo Developer's Journey**: How an individual developer transitioned from AI skeptic to disciplined AI user; productivity gains, learning curve, mistakes made
- **The Open-Source Project Migration**: Adopting AI tools in a large open-source project; community reactions, contribution quality changes, governance adaptations
- **Lessons Learned Matrix**: Cross-cutting themes from all case studies — what worked, what failed, and why

**Figures**:
- Fig 18.1: SwiftShip technical debt growth timeline
- Fig 18.2: GlobalBank AI adoption rollout phases
- Fig 18.3: Lessons learned comparison matrix

---

#### Chapter 19: Common Pitfalls & Anti-Patterns (~5,000 words)

**Abstract**: A practical reference chapter cataloging the most common mistakes developers make when using AI tools, with concrete mitigations for each.

**Key Pointers**:
- **The "Copy-Paste" Developer**: Accepting AI output without reading or understanding it; mitigation: enforce comprehension before commit
- **The "AI Knows Best" Fallacy**: Trusting AI over one's own engineering judgment; mitigation: treat AI as a junior developer
- **Over-Prompting and Under-Prompting**: Too much context overwhelms; too little produces generic garbage; mitigation: the CIPFE framework
- **Ignoring Security in Prompts**: Not including security constraints in prompts; mitigation: security-first prompt templates
- **The Test Debt Spiral**: Using AI to write code but not tests; mitigation: TDD-first workflow
- **Architecture Erosion**: AI suggestions that incrementally degrade architecture; mitigation: architecture fitness functions and ADRs
- **The "Works on My Machine" Problem**: AI-generated code that works in isolation but fails in integration; mitigation: containerized development environments
- **Vendor Lock-In**: Over-reliance on a single AI tool; mitigation: tool-agnostic practices and transferable skills
- **Skills Atrophy**: Losing fundamental skills by over-relying on AI; mitigation: deliberate practice, code katas, periodic "no-AI" challenges
- **The Context Window Trap**: Hitting token limits and getting degraded output; mitigation: context management strategies, the `CONTEXT.md` pattern

**Figures**:
- Fig 19.1: Anti-pattern identification flowchart
- Fig 19.2: The AI usage maturity model (from novice to expert)

---

#### Chapter 20: The Future of AI-Augmented Development (~5,000 words)

**Abstract**: Looks ahead at the trajectory of AI in software development — from current trends to near-future capabilities — and prepares developers for the evolving landscape.

**Key Pointers**:
- **Current Trajectory**: From code completion to full agentic workflows; multi-model orchestration; AI that can plan, execute, and self-correct
- **The Developer's Evolving Role**: From code writer to code curator, reviewer, and system architect; the increasing importance of system thinking, specification, and verification skills
- **Agentic AI Systems**: Autonomous coding agents (Devin, SWE-Agent); multi-agent architectures; human-in-the-loop requirements; the Model Context Protocol (MCP) and tool interoperability
- **Emerging Technologies**: AI-powered formal verification; automated theorem proving for code correctness; AI-generated security proofs
- **The "Coding for the Agentic World" Paradigm**: Tim O'Reilly's vision; writing code that AI agents can understand, execute, and maintain; API-first design for agent consumption
- **Skills That Will Endure**: System design, security thinking, data structures, communication, ethical reasoning — the human skills that complement AI capabilities
- **The Linux Foundation Perspective**: Trust and the kernel development model in an AI world; the enduring value of process-driven quality
- **Preparing for the Unknown**: Building adaptable skills and mindsets; continuous learning strategies; staying current without chasing every trend

**Figures**:
- Fig 20.1: AI-augmented development evolution timeline (2021–2030)
- Fig 20.2: The developer role evolution diagram
- Fig 20.3: Skills that endure vs. skills that will be automated

---

### Appendices

#### Appendix A: Prompt Library (~3,000 words)

A curated collection of battle-tested prompts organized by task:
- **Code Generation Prompts**: Feature implementation, CRUD operations, API endpoints, data models
- **Security Review Prompts**: OWASP vulnerability scanning, input validation review, authentication audit
- **Testing Prompts**: Unit test generation, BDD scenario writing, edge case identification
- **Refactoring Prompts**: Code smell detection, performance optimization, design pattern application
- **Documentation Prompts**: Docstring generation, README writing, ADR drafting
- **Debugging Prompts**: Error analysis, root cause identification, fix suggestion with explanation
- **Architecture Prompts**: System design brainstorming, API schema generation, database modeling

#### Appendix B: Security Cheatsheets (~3,000 words)

Quick-reference security guides:
- OWASP Top 10 (2025) mitigation checklist
- OWASP Top 10 for LLM Applications (2025) mitigation checklist
- Secure coding checklist (language-specific: Python, JavaScript, Go)
- Docker security hardening checklist
- CI/CD security checklist
- Dependency vulnerability management workflow

#### Appendix C: Recommended Tools (~2,000 words)

Categorized tool recommendations:
- **AI Coding Assistants**: GitHub Copilot, Windsurf, Cursor, Gemini, Claude, Tabnine
- **IDEs and Editors**: VS Code, JetBrains, Neovim (with AI plugins)
- **Security Tools**: Semgrep, Bandit, CodeQL, Snyk, Trivy, OWASP ZAP
- **Testing Tools**: pytest, Jest, Playwright, Hypothesis, Stryker
- **Observability**: OpenTelemetry, Prometheus, Grafana, Sentry, Helicone
- **CI/CD**: GitHub Actions, GitLab CI, ArgoCD
- **Linux Essentials**: tmux, ripgrep, fd, bat, fzf, jq, httpie

#### Appendix D: Further Reading & Resources (~2,000 words)

Annotated bibliography and learning resources organized by topic area.

---

## Comprehensive Reference List

### Foundational Software Engineering

1. **Martin, R.C.** (2017). *Clean Architecture: A Craftsman's Guide to Software Structure and Design*. Prentice Hall. — The definitive guide to software architecture principles (SOLID, Dependency Rule, Clean Architecture layers).
2. **Martin, R.C.** (2008). *Clean Code: A Handbook of Agile Software Craftsmanship*. Prentice Hall. — Foundational text on code readability, naming, functions, error handling, and formatting.
3. **Fowler, M.** (2018). *Refactoring: Improving the Design of Existing Code* (2nd ed.). Addison-Wesley. — Systematic catalog of refactoring techniques; essential for improving AI-generated code.
4. **Gamma, E., Helm, R., Johnson, R., Vlissides, J.** (1994). *Design Patterns: Elements of Reusable Object-Oriented Software*. Addison-Wesley. — The "Gang of Four" patterns referenced throughout software engineering.
5. **Fowler, M.** (2002). *Patterns of Enterprise Application Architecture*. Addison-Wesley. — Enterprise patterns (Repository, Unit of Work, Service Layer) that underpin modern frameworks.
6. **Brooks, F.P.** (1995). *The Mythical Man-Month: Essays on Software Engineering* (Anniversary ed.). Addison-Wesley. — Timeless essays on software project management and the nature of software complexity.
7. **McConnell, S.** (2004). *Code Complete: A Practical Handbook of Software Construction* (2nd ed.). Microsoft Press. — Comprehensive guide to software construction practices.
8. **Feathers, M.** (2004). *Working Effectively with Legacy Code*. Prentice Hall. — Techniques for safely modifying and testing existing code; directly applicable to AI-assisted legacy modernization.

### Linux and Systems

9. **Shotts, W.** (2019). *The Linux Command Line: A Complete Introduction* (2nd ed.). No Starch Press. — Comprehensive introduction to the Linux command line, shell scripting, and system administration.
10. **Ward, B.** (2021). *How Linux Works: What Every Superuser Should Know* (3rd ed.). No Starch Press. — Deep dive into Linux internals: boot process, filesystems, networking, kernel, device management.
11. **Kerrisk, M.** (2010). *The Linux Programming Interface: A Linux and UNIX System Programming Handbook*. No Starch Press. — Definitive reference for Linux system programming; processes, threads, IPC, sockets, filesystems.
12. **Nemeth, E., Snyder, G., Hein, T., Whaley, B., Mackin, D.** (2017). *UNIX and Linux System Administration Handbook* (5th ed.). Addison-Wesley. — Industry-standard sysadmin reference covering networking, security, configuration management, and cloud.
13. **Torvalds, L. & Diamond, D.** (2001). *Just for Fun: The Story of an Accidental Revolutionary*. HarperBusiness. — The philosophy and culture behind Linux development, directly relevant to the book's kernel maintainer perspective.

### Docker, Containers, and DevOps

14. **Bullington-McGuire, R., Dennis, A.K., Schwartz, M.** (2020). *Docker for Developers*. Packt Publishing. — Practical guide to Docker containers, Compose, and CI/CD integration.
15. **Mouat, A.** (2024). *Using Docker: Developing and Deploying Software with Containers* (2nd ed.). O'Reilly Media. — Updated Docker guide covering multi-stage builds, security, and orchestration.
16. **Burns, B., Beda, J., Hightower, K.** (2022). *Kubernetes: Up & Running* (3rd ed.). O'Reilly Media. — Comprehensive Kubernetes guide from the creators of the project.
17. **Kim, G., Humble, J., Debois, P., Willis, J., Forsgren, N.** (2021). *The DevOps Handbook* (2nd ed.). IT Revolution Press. — The foundational DevOps text covering CI/CD, infrastructure as code, and culture.
18. **Humble, J. & Farley, D.** (2010). *Continuous Delivery: Reliable Software Releases through Build, Test, and Deployment Automation*. Addison-Wesley. — The original CI/CD text; pipeline design, deployment strategies, configuration management.

### AI-Assisted Development and LLMs

19. **Huyen, C.** (2025). *AI Engineering: Building Applications with Foundation Models*. O'Reilly Media. — Practical guide to building AI-powered applications; RAG, prompt evaluation, agents, deployment.
20. **Iusztin, P. & Labonne, M.** (2025). *The LLM Engineering Handbook*. O'Reilly Media. — Comprehensive guide to LLM engineering: fine-tuning, deployment, evaluation, production concerns.
21. **Gulli, A.** (2025). *Agentic Design Patterns: A Hands-On Guide to Building Intelligent Systems*. Springer. — 21 agentic design patterns (Prompt Chaining, Tool Use, Multi-Agent, Guardrails, RAG) with practical code examples.
22. **Huyen, C.** (2022). *Designing Machine Learning Systems*. O'Reilly Media. — ML system design: data engineering, model development, deployment, monitoring, maintenance.
23. **Rashid, T.** (2024). *AI-Assisted Programming: Better Planning, Coding, Testing, and Deployment*. O'Reilly Media. — Practical guide to using AI across the entire SDLC.
24. **SAP Press** (2025). *AI-Assisted Coding: The Practical Guide for Software Development*. Rheinwerk Computing. — Enterprise-focused guide to AI coding tools integration.

### Security

25. **OWASP Foundation** (2025). *OWASP Top 10 for Web Applications (2025 Edition)*. https://www.owasptopten.org/ — The industry standard for web application security risks.
26. **OWASP Foundation** (2025). *OWASP Top 10 for LLM Applications (2025 Edition)*. https://genai.owasp.org/ — Security risks specific to LLM-powered applications: prompt injection, insecure output handling, excessive agency.
27. **Schneier, B.** (2024). "Code Written with AI Assistants Is Less Secure." *Schneier on Security*. https://www.schneier.com/blog/archives/2024/01/code-written-with-ai-assistants-is-less-secure.html — Analysis of the Stanford study showing AI-assisted developers produce less secure code.
28. **Cloud Security Alliance** (2025). *MAESTRO: Agentic AI Threat Modeling Framework*. https://cloudsecurityalliance.org/ — Threat modeling framework specifically for agentic AI systems.
29. **Shostack, A.** (2014). *Threat Modeling: Designing for Security*. Wiley. — The foundational text on STRIDE and threat modeling methodologies.

### Testing

30. **Percival, H.J.W.** (2017). *Test-Driven Development with Python* (2nd ed.). O'Reilly Media. — TDD practices in Python using Django; directly applicable to TDD with AI workflows.
31. **Beck, K.** (2002). *Test-Driven Development: By Example*. Addison-Wesley. — The original TDD text defining the Red-Green-Refactor cycle.
32. **Freeman, S. & Pryce, N.** (2009). *Growing Object-Oriented Software, Guided by Tests*. Addison-Wesley. — Advanced TDD and BDD techniques for building well-designed systems.

### Software Development Lifecycle and Methodology

33. **Forsgren, N., Humble, J., Kim, G.** (2018). *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press. — Data-driven research on software delivery performance metrics (DORA metrics).
34. **Newman, S.** (2021). *Building Microservices: Designing Fine-Grained Systems* (2nd ed.). O'Reilly Media. — Microservices architecture, deployment, testing, and security.
35. **Kleppmann, M.** (2017). *Designing Data-Intensive Applications*. O'Reilly Media. — Comprehensive guide to data systems: storage, retrieval, encoding, replication, partitioning, batch/stream processing.

### AI Ethics, Governance, and Policy

36. **Narayanan, A. & Kapoor, S.** (2024). *AI Snake Oil: What Artificial Intelligence Can Do, What It Can't, and How to Tell the Difference*. Princeton University Press. — Critical examination of AI claims vs. reality; essential for understanding AI limitations.
37. **Hao, K.** (2025). *Empire of AI*. Mariner Books. — Investigation into AI industry power dynamics, ethics, and societal impact.
38. **Christian, B.** (2020). *The Alignment Problem: Machine Learning and Human Values*. W.W. Norton. — Deep exploration of AI alignment, bias, and the challenge of building AI systems that reflect human values.
39. **European Parliament** (2024). *EU Artificial Intelligence Act (Regulation 2024/1689)*. Official Journal of the European Union. — The world's first comprehensive AI regulation; risk classification, transparency requirements, compliance obligations.

### Research Papers and Reports

40. **Perry, N. et al.** (2023). "Do Users Write More Insecure Code with AI Assistants?" *ACM CCS 2023*. — Stanford study demonstrating that AI-assisted developers produce less secure code while feeling more confident.
41. **Apiiro** (2025). "AI-Generated Code: Security Risk Analysis." — Analysis showing 322% increase in privilege escalation flaws in AI-heavy repositories.
42. **Veracode** (2025). *2025 GenAI Code Security Report*. — Comprehensive evaluation of 100+ LLMs across 80 coding tasks showing 45% introduced critical flaws.
43. **Georgia Tech SSLab** (2025). "Vibe Security Radar." — Ongoing research tracking security vulnerabilities in AI-generated code across open-source projects.
44. **IEEE Computer Society** (2025). "How AI Agents Are Transforming Software Engineering." *IEEE Computer*, 58(5). — Survey of AI agent impact on software development practices and future directions.
45. **arxiv.org** (2024). "Is Vibe Coding Safe? Benchmarking Vulnerability of Agent-Generated Code." arXiv:2512.03262. — Systematic benchmarking of security vulnerabilities in AI agent-generated code.

### Standards and Frameworks

46. **The Linux Foundation**. "Trust and the Linux Kernel Development Model." https://www.linuxfoundation.org/ — Webinar on trust, accountability, and quality in the kernel development process.
47. **NIST** (2024). *AI Risk Management Framework (AI RMF 1.0)*. National Institute of Standards and Technology. — US government framework for managing AI risks across the lifecycle.
48. **ISO/IEC 42001:2023**. *Artificial Intelligence — Management System*. ISO. — International standard for AI management systems.
49. **OpenAPI Initiative** (2024). *OpenAPI Specification v3.1*. https://spec.openapis.org/ — The standard for API documentation and design.
50. **12factor.net**. *The Twelve-Factor App*. https://12factor.net/ — Methodology for building modern, portable, scalable applications.

### Online Resources and Documentation

51. **GitHub Docs**. "Prompt Engineering for GitHub Copilot Chat." https://docs.github.com/en/copilot/ — Official prompt engineering guide for Copilot.
52. **DAIR.AI**. "Prompt Engineering Guide." https://www.promptingguide.ai/ — Comprehensive community guide to prompt engineering techniques.
53. **Google Documentation Style Guide**. https://google.github.io/styleguide/docguide/ — Best practices for technical documentation.
54. **AWS Prescriptive Guidance**. "Architecture Decision Records." https://docs.aws.amazon.com/prescriptive-guidance/ — ADR process and best practices.
55. **Martin Fowler**. "Software Architecture Guide." https://martinfowler.com/architecture/ — Authoritative guide to software architecture concepts and patterns.
56. **Kaggle x Google** (2024). *AI Agents Course*. — Five-unit course covering agent architectures, quality, context engineering, tools/MCP, and production deployment.

---

## Repository Structure

```
coder-with-vibes-taylor-francis/
│
├── manuscript/
│   ├── front-matter/
│   │   ├── foreword.md
│   │   ├── preface.md
│   │   └── how-to-use.md
│   ├── part-01-foundations/
│   │   ├── chapter-01-why-vibe-coding-isnt-enough.md
│   │   ├── chapter-02-pillars-of-quality-code.md
│   │   ├── chapter-03-security-first.md
│   │   ├── chapter-04-project-structure.md
│   │   └── chapter-05-documentation.md
│   ├── part-02-ai-meets-engineering/
│   │   ├── chapter-06-ai-assistants-evolution.md
│   │   ├── chapter-07-prompt-engineering.md
│   │   ├── chapter-08-guardrails-governance.md
│   │   └── chapter-09-testing-validation.md
│   ├── part-03-workflows/
│   │   ├── chapter-10-ides-clis.md
│   │   ├── chapter-11-idea-to-architecture.md
│   │   ├── chapter-12-code-generation.md
│   │   ├── chapter-13-debugging-observability.md
│   │   ├── chapter-14-containerization.md
│   │   ├── chapter-15-onboarding.md
│   │   └── chapter-16-performance-cost.md
│   ├── part-04-beyond-code/
│   │   ├── chapter-17-ethics-licensing.md
│   │   ├── chapter-18-case-studies.md
│   │   ├── chapter-19-pitfalls.md
│   │   └── chapter-20-future.md
│   ├── appendices/
│   │   ├── appendix-a-prompt-library.md
│   │   ├── appendix-b-security-cheatsheets.md
│   │   ├── appendix-c-recommended-tools.md
│   │   └── appendix-d-further-reading.md
│   └── complete-manuscript/
│
├── references/
│   ├── academic-papers/
│   ├── standards-frameworks/
│   ├── books-manuals/
│   └── notes/
│
├── figures/
│   ├── chapter-01/ through chapter-20/
│   └── shared/
│       ├── diagrams/
│       ├── icons/
│       └── templates/
│
├── Proposals/
├── Contract/
├── Concept drafts/
├── Book cover concepts/
└── tools/
```

---

## Writing Schedule (Target: 31 August 2026)

| Phase | Chapters | Target |
|---|---|---|
| **Phase 1: Foundations** | Chapters 1–5, Front Matter | Months 1–3 |
| **Phase 2: AI Integration** | Chapters 6–9 | Months 3–5 |
| **Phase 3: Workflows** | Chapters 10–16 | Months 5–9 |
| **Phase 4: Beyond Code** | Chapters 17–20, Appendices | Months 9–11 |
| **Phase 5: Review & Polish** | Full manuscript review, figures, index | Months 11–12 |

---

## Competing Books and Differentiation

| Book | Publisher | Our Differentiation |
|---|---|---|
| *AI-Assisted Programming* (Rashid, 2024) | O'Reilly | Lacks Linux foundation, security-first approach, and kernel maintainer perspective |
| *AI-Assisted Coding* (SAP Press, 2025) | Rheinwerk | Enterprise/SAP-focused; our book is language-agnostic and practitioner-first |
| *AI Engineering* (Huyen, 2025) | O'Reilly | Focuses on building AI applications, not on using AI *for* software engineering |
| *Agentic Design Patterns* (Gulli, 2025) | Springer | AI agent architecture patterns; our book covers the full developer workflow with AI as a tool |
| *Coding with AI* (O'Reilly, 2025) | O'Reilly | High-level industry perspective; our book is hands-on, code-heavy, and security-focused |

**Our unique positioning**: No existing book combines Linux-first foundations + security-integrated AI usage + full SDLC coverage + kernel maintainer philosophy + practical prompt engineering + containerized deployment — all in one practitioner-focused volume.

---

## Status

- [x] Book proposal submitted and approved (Taylor & Francis)
- [x] Contract signed
- [x] Concept drafts completed
- [x] Detailed chapter outline finalized
- [x] Reference list compiled
- [x] Repository structure created (manuscript/, figures/, references/, tools/)
- [x] Chapter templates created (20 chapters + 3 front matter + 4 appendices)
- [x] Figure directories created (chapter-01 through chapter-20 + shared/)
- [x] Figure template and style guide established
- [x] Manuscript validation script created (tools/validate-manuscript.sh)
- [ ] Chapter drafting — Part I: Foundations (Chapters 1-5)
- [ ] Chapter drafting — Part II: AI Meets Engineering (Chapters 6-9)
- [ ] Chapter drafting — Part III: Workflows (Chapters 10-16)
- [ ] Chapter drafting — Part IV: Beyond Code (Chapters 17-20)
- [ ] Appendices content written
- [ ] Figures and diagrams created (~50 planned)
- [ ] Manuscript review and polish
- [ ] Final compilation in complete-manuscript/
- [ ] Final submission (due 31 August 2026)

---

*This README serves as the authoritative project plan and book outline. All chapter drafting should follow this structure. Updates require author approval.*
