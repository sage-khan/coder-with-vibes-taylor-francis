# Chapter 4: Project Structure & Environment Mastery

<!-- PART I: Foundations of Solid Software Engineering -->
<!-- TARGET: ~5,000 words (~12 pages) -->
<!-- STATUS: Draft Template -->

## Abstract

Covers the essential skills of organizing codebases, managing dependencies, and configuring development environments, with a deep foundation in Linux fundamentals that underpin all modern software development and cloud deployment. Demonstrates that understanding Linux is understanding how software actually works, from filesystems and processes to networking and package management.

## 4.1 Why Linux Matters for Every Developer

<!-- The Linux kernel as the foundation of the modern internet -->
<!-- Cloud computing: AWS, GCP, Azure all run Linux -->
<!-- Android runs Linux, containers (Docker) run on Linux, embedded systems run Linux -->
<!-- Understanding Linux is understanding how software actually executes -->
<!-- Co-author Rahim Ali's 20+ years of kernel development experience -->

## 4.2 Linux Fundamentals for Developers

### The Filesystem Hierarchy

<!-- /, /home, /etc, /var, /usr, /tmp, /opt -->
<!-- Why this matters for project layout, configuration, logging -->
<!-- How Docker and Kubernetes inherit this structure -->
<!-- The Filesystem Hierarchy Standard (FHS) -->

### File Permissions and Security

<!-- rwx model: read, write, execute -->
<!-- chmod, chown, umask -->
<!-- The security model that Docker and Kubernetes inherit -->
<!-- setuid, setgid, sticky bits -->
<!-- Why running as root is dangerous (containers context) -->

### Process Management

<!-- ps, top, htop, kill, systemd, journalctl -->
<!-- Understanding what your code does when it runs -->
<!-- PID namespaces (foundation of containers) -->
<!-- Background processes, daemons, service management -->

### Shell Scripting Basics

<!-- Bash scripting fundamentals -->
<!-- Variables, conditionals, loops, functions -->
<!-- Automating repetitive tasks: build, test, deploy -->
<!-- Making scripts idempotent and safe -->
<!-- shellcheck for script quality -->

### Networking Fundamentals

<!-- ip, ss, curl, dig, DNS, ports, firewalls (iptables/nftables) -->
<!-- Essential for API development and debugging -->
<!-- How network namespaces enable container networking -->
<!-- TCP/IP basics every developer must know -->

### Package Management

<!-- System level: apt, dnf, pacman -->
<!-- Language level: pip, npm, cargo, go modules -->
<!-- How dependencies work at the OS and language level -->
<!-- The relationship between system packages and language packages -->

### Environment Variables and Configuration

<!-- The 12-Factor App methodology -->
<!-- Environment variables for configuration -->
<!-- .env files, dotenv libraries -->
<!-- Configuration hierarchy: defaults → config files → env vars → CLI flags -->

## 4.3 Language-Specific Project Layouts

### Python
<!-- src layout, pyproject.toml, virtual environments (venv, poetry, uv) -->
<!-- __init__.py, __main__.py conventions -->
<!-- tests/, docs/, scripts/ directories -->

### Node.js
<!-- package.json, src/tests structure, nvm for version management -->
<!-- ESM vs CommonJS modules -->
<!-- monorepo tooling (Nx, Turborepo) -->

### Go
<!-- Go modules, standard project layout (golang-standards/project-layout) -->
<!-- cmd/, internal/, pkg/ conventions -->

### Rust
<!-- Cargo workspace, src/lib.rs vs src/main.rs -->
<!-- Cargo.toml, build.rs -->

## 4.4 Monorepo vs. Polyrepo

<!-- Trade-offs: shared code vs. independent deployment -->
<!-- Tooling: Nx, Turborepo, Bazel -->
<!-- When to use each: team size, deployment cadence, code sharing needs -->

## 4.5 Dependency Management

<!-- Lock files: why they matter (reproducibility, security) -->
<!-- Semantic versioning: major.minor.patch -->
<!-- Vulnerability scanning: Dependabot, Snyk, Trivy -->
<!-- Pinning versions: exact vs. range constraints -->
<!-- SBOM (Software Bill of Materials) generation -->

## 4.6 Version Control with Git

<!-- Branching strategies: trunk-based development vs. GitFlow -->
<!-- Commit conventions: conventional commits (feat:, fix:, docs:) -->
<!-- Pull request best practices: small, focused, reviewable -->
<!-- Reverting broken AI code: git revert, git bisect -->
<!-- .gitignore for AI-generated artifacts -->
<!-- Pre-commit hooks for quality enforcement -->

## 4.7 AI-Assisted Project Scaffolding

<!-- Using AI to generate project structure prompts -->
<!-- Cookiecutter, Yeoman, cargo-generate templates -->
<!-- Validating AI-proposed layouts against best practices -->
<!-- The CONTEXT.md and INDEX.md pattern for AI context management -->

## Chapter Summary

<!-- Key takeaways -->

<!-- FIGURES:
- Fig 4.1: Linux filesystem hierarchy diagram
  Location: figures/chapter-04/fig-4.1-linux-filesystem.png
  Description: Tree diagram of the Linux FHS with annotations on what each directory contains and why it matters for developers

- Fig 4.2: Language-specific project layouts (side-by-side)
  Location: figures/chapter-04/fig-4.2-project-layouts.png
  Description: Side-by-side comparison of standard Python, Node.js, Go, and Rust project structures

- Fig 4.3: Git branching strategy comparison
  Location: figures/chapter-04/fig-4.3-git-branching.png
  Description: Visual comparison of trunk-based development vs. GitFlow showing branch lifecycles and merge patterns
-->

<!-- REFERENCES:
[1] Shotts, W. (2019). The Linux Command Line (2nd ed.). No Starch Press.
[2] Ward, B. (2021). How Linux Works (3rd ed.). No Starch Press.
[3] 12factor.net. The Twelve-Factor App.
[4] Dagster. "Best Practices in Structuring Python Projects."
[5] Real Python. "Python Application Layouts."
[6] GeeksforGeeks. "Folder Structure for a Node JS Project."
[7] Go. "Organizing a Go Module."
[8] GitHub. "golang-standards/project-layout."
[9] Aviator. "Monorepo vs Polyrepo."
[10] Atlassian. "Trunk-based Development."
-->
