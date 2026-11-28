# Tutorials

Sixty-five full, start-to-finish build walkthroughs, one for every project idea in `scenarios/project-bank.md`, organized into the same six tiers that file uses. Each one gives you nothing to start from but a blank directory and an AI coding agent, the same way Chapter 21 and Chapter 22's projects began, and each follows the same shape: a first-person opening on why the project's worth building and who'd actually pay for it, a **Requirements** section stating concrete testable capabilities, a **Stack** section naming the real technology chosen and why it beat a real alternative, an **Architecture** section on how the pieces connect, the staged build itself using either the CIPFE or the heavier SCRIPT prompt structure from Appendix A depending on how much real repository or tool access the stage hands the agent, and a closing "what verified actually looks like" section with concrete, checkable evidence the thing actually works.

Work through them in whatever order matches what you're trying to learn. Within a tier they don't depend on each other, though several intentionally reuse an earlier tutorial's pattern rather than reinventing it, for instance the video transcript search engine reuses the document-chat tutorial's retrieval pipeline with timestamps standing in for page numbers, and that reuse is called out explicitly wherever it happens.

Each tutorial assumes the environment setup from `getting-started-guide.md` is already done: Python installed, a virtual environment workflow you're comfortable with, and an API key for whichever model provider you're using sitting in your shell environment, never hardcoded into a file that gets committed. A handful of tutorials touch regulated or safety-sensitive ground, medicine, law, insurance, personal finance, and each of those carries its own explicit caveat that the output is a starting point for a licensed human expert, not something to ship unreviewed; that caveat is part of the tutorial, not a disclaimer bolted on afterward.

## Beginner: your first single-LLM app

| File | What you're building |
|---|---|
| `tutorial-ai-chatbot.md` | A terminal chatbot with real conversation memory, backed by the Anthropic API. The shortest one here, and the right place to start if you've never directed an agent through a build from an empty directory before. |
| `tutorial-document-chat-rag.md` | A command-line tool that answers questions about your own PDFs and text files, grounded in real retrieval rather than the model's memory. Introduces chunking, embeddings, and a local vector store. |
| `tutorial-ai-email-assistant.md` | Inbox summarization, draft replies, classification, and action-item extraction over a real mailbox. |
| `tutorial-ai-meeting-summarizer.md` | A transcript in, a structured summary, decisions, tasks, and a follow-up email out, in a single typed extraction call rather than four separate ones. |
| `tutorial-ai-code-reviewer.md` | A script that reviews a git diff the way a careful senior engineer would, pairing directly with the code-review prompt in Appendix A. Has a real failure mode, silently approving something it shouldn't, worth testing for on purpose. |
| `tutorial-ai-sql-assistant.md` | Natural language to SQL over a real schema, with a hard SELECT-only execution rail unless you explicitly opt into writes. |
| `tutorial-ai-documentation-generator.md` | README, docstrings, and an architecture doc, generated through three independent passes rather than one pass trying to do everything at once. |

## Intermediate: real business apps

| File | What you're building |
|---|---|
| `tutorial-full-rag-system.md` | Production-grade RAG: PDF upload, OCR, hybrid search, reranking, citations, and an actual evaluation step, not just a demo that returns plausible-looking answers. |
| `tutorial-customer-support-ai.md` | A helpdesk integration (Zendesk-shaped) that retrieves the right knowledge, drafts a reply, escalates when it should, and flags sentiment. |
| `tutorial-ai-knowledge-base-search.md` | Search across a company's actual scattered internal documents, SharePoint, Drive, Confluence, Notion, as one unified index. |
| `tutorial-ai-resume-screener.md` | Resume parsing and job-matching with a mandatory bias-audit stage, grounded in NYC Local Law 144's real automated-hiring-tool audit requirement. |
| `tutorial-ai-invoice-processor.md` | OCR through extraction through validation through posting to QuickBooks Online, with a hard human-approval gate before anything touches real accounting data. |
| `tutorial-ai-contract-analyzer.md` | Clause-risk flagging (auto-renewal, unlimited liability, unilateral termination) that quotes the contract verbatim rather than paraphrasing it. Domain-expert-review caveat included. |
| `tutorial-ai-crm-assistant.md` | Account summaries and drafted next-action emails against a real CRM (HubSpot/Salesforce-shaped). |
| `tutorial-ai-data-analyst.md` | Upload a CSV, ask questions in plain English, get charts and a dashboard back. |
| `tutorial-ai-web-scraper.md` | Scrape, clean, summarize, export, as a real repeatable pipeline rather than a one-off script. |
| `tutorial-ai-research-assistant.md` | Given a topic: grounded web search, per-source summarization, cross-source contradiction detection, and a report that refuses to state anything it can't cite. |
| `tutorial-ai-report-generator.md` | Recurring weekly/monthly/quarterly business reports where every number is computed deterministically by code and the model is restricted to narrating numbers it's actually been handed. |

## Advanced: agentic and multi-step systems

| File | What you're building |
|---|---|
| `tutorial-multi-agent-research-system.md` | A planner, researcher, verifier, writer, and critic working as distinct agents on the same research task. |
| `tutorial-autonomous-coding-agent.md` | An agent that plans, edits code, runs tests, debugs, and commits, with the guardrails that make that survivable. |
| `tutorial-ai-workflow-automation.md` | One real event fanning out across Notion, Slack, and Calendar, with the model used only for the one genuine judgment call in the pipeline. |
| `tutorial-browser-agent.md` | A Playwright-driven agent that fills forms and navigates real websites, with an explicit hardcoded-selector-versus-LLM-fallback tradeoff and a hard confirm-before-submit gate. |
| `tutorial-voice-ai-assistant.md` | A cascaded speech-to-text, LLM, text-to-speech pipeline built deliberately (rather than a realtime black-box API) so you actually see the mechanics, including interruption handling. |
| `tutorial-ai-sales-agent.md` | Lead through research through personalization through email through CRM through follow-up, with an explicit rule against hallucinating a researched fact. |
| `tutorial-ai-customer-service-agent.md` | Memory, tool calling, order lookup, refund requests, and escalation, for an agent actually allowed to touch a customer's real order. |
| `tutorial-ai-coding-copilot.md` | An in-editor assistant (VS Code-shaped) that explains, refactors, generates tests, and debugs inside your actual working file. |
| `tutorial-ai-browser-extension.md` | A Chrome extension (Manifest V3) that summarizes a page, rewrites text, translates, and extracts data, with all API calls kept in the background worker. |
| `tutorial-ai-slack-bot.md` | A Slack bot answering company questions against a real knowledge index, plus `/summarize` and `/schedule` commands. |
| `tutorial-ai-github-assistant.md` | A GitHub Action giving first-pass triage on new issues and PRs inside a single repository: labeling, a review checklist, docs-staleness flagging. Different surface from the enterprise-tier GitHub assistant below, this one is CI-triggered and single-repo. |
| `tutorial-ai-financial-analyst.md` | Spreadsheet and balance-sheet analysis where every number is computed in code and the model narrates, never calculates. |

## Production & Infrastructure: the parts tutorials usually skip

| File | What you're building |
|---|---|
| `tutorial-prompt-management-platform.md` | Versioned prompts served to your application at runtime, decoupled from a deploy, with rollback that keeps history instead of deleting it. |
| `tutorial-llm-evaluation-framework.md` | A real evaluation harness for scoring model output against a test set, not a vibe check. |
| `tutorial-prompt-regression-gate.md` | A CI gate that blocks a prompt change from merging if it regresses on your existing eval set, distinct from the runtime storage/rollback job the prompt management platform already does. |
| `tutorial-semantic-cache.md` | Caching LLM responses by meaning rather than exact string match, to cut cost on repetitive queries. |
| `tutorial-model-router.md` | Routing a request to the right model, GPT, Claude, Gemini, by actual task difficulty instead of always reaching for the most expensive one. |
| `tutorial-cost-tracking-dashboard.md` | Real-time visibility into what your AI spend is actually going to, by team, by feature, by model. |
| `tutorial-token-usage-analytics.md` | Usage-pattern and attribution analysis, a different angle from the cost dashboard's spend focus, sharing its underlying logging table. |
| `tutorial-llm-guardrails.md` | Input and output guardrails that actually block bad behavior, not just log it after the fact. |
| `tutorial-ai-observability-platform.md` | Tracing and visibility into what an LLM pipeline actually did, the diagnostic complement to guardrails' blocking job. |
| `tutorial-hallucination-detection-system.md` | A self-verifying judge pipeline that checks a model's output against its actual source material, using the SCRIPT framework's Test stage as the core mechanism. |

## Enterprise Integrations: AI wired into what a client already runs

| File | What you're building |
|---|---|
| `tutorial-google-workspace-ai-assistant.md` | An assistant working across Gmail, Docs, and Calendar through the real Google Workspace APIs. |
| `tutorial-microsoft-365-ai-assistant.md` | The same shape against Microsoft Graph: Outlook, OneDrive, Teams, with delta-sync and draft-only replies. |
| `tutorial-notion-ai-assistant.md` | Wiki Q&A over a real Notion workspace with block-level citations back to the source page. |
| `tutorial-confluence-ai-search.md` | CQL-prefiltered semantic search across Confluence, with a pass that flags where two pages actually contradict each other. |
| `tutorial-jira-ai-assistant.md` | Natural language translated into real structured JQL rather than a vector-search guess, plus fenced issue drafting. |
| `tutorial-github-ai-assistant.md` | An org-level GitHub App watching every repository for issue triage, duplicate detection, and a weekly stale-PR digest. Different surface from the advanced-tier GitHub assistant above, this one runs unattended across an org via webhooks, not CI-triggered on one repo. |
| `tutorial-shopify-ai-assistant.md` | Direct GraphQL Admin API order and stock lookups, plus an honest stockout-velocity flag. |
| `tutorial-woocommerce-ai-assistant.md` | The same job as the Shopify assistant, for a self-hosted store, with its own real gotcha: the REST API getting silently blocked by a security plugin or firewall. |
| `tutorial-salesforce-ai-integration.md` | A JWT-bearer-flow natural-language-to-SOQL translator plus multi-object call-prep drafting. |
| `tutorial-hubspot-ai-integration.md` | Private-app CRM lookups plus a fact-checked, personalized outreach-draft generator. |

## Specialized: regulated and domain-specific work

| File | What you're building |
|---|---|
| `tutorial-medical-document-assistant.md` | Structured extraction from clinical documents. Domain-expert-review caveat included. |
| `tutorial-legal-document-reviewer.md` | Clause extraction and risk-flagging for contracts, every claim traceable to a specific source line. Domain-expert-review caveat included. |
| `tutorial-insurance-claims-processor.md` | Cross-referencing a claim packet against policy terms via separate structured extractions; deliberately never emits a coverage verdict. Domain-expert-review caveat included. |
| `tutorial-real-estate-assistant.md` | A function-calling listing-inquiry bot grounded in real tool calls, with a hard escalation rule the moment a conversation turns to negotiation. |
| `tutorial-recruitment-assistant.md` | Qualification matching (never a numeric score), deterministic interval-math scheduling, and a human-approval gate before any candidate communication sends. |
| `tutorial-ai-tutor.md` | A Socratic-style practice tool that withholds the direct answer for the first two attempts and tracks a learner's actual weak areas. |
| `tutorial-language-learning-coach.md` | Real SM-2 spaced-repetition scheduling in plain code, with the model used only for generation and evaluation, never for deciding when you review a card again. |
| `tutorial-personal-finance-advisor.md` | Recurring-charge and spending-anomaly detection over real transaction data. Domain-expert-review caveat included; explicitly not investment advice. |
| `tutorial-marketing-copy-generator.md` | On-brand marketing copy generation grounded in a real style guide rather than generic AI voice. |
| `tutorial-seo-optimization-assistant.md` | Real page scraping plus a real keyword-volume API feeding a model that only reasons over verified numbers, never invents them. |
| `tutorial-ai-image-tagging-pipeline.md` | CLIP embeddings for similarity search and a separate multimodal pass for captions and tags, kept as two distinct jobs on purpose. |
| `tutorial-video-transcript-search-engine.md` | Whisper-transcribed video feeding the same RAG pipeline as the document-chat tutorial, with timestamps standing in for page numbers. |
| `tutorial-ai-podcast-summarizer.md` | Speaker diarization and auto-chapters feeding a summary, chapter-title, and verbatim-quote extraction pass. |
| `tutorial-ai-translation-platform.md` | LLM-based translation chosen specifically for placeholder and glossary preservation, gated by a deterministic, non-LLM validation pass. |
| `tutorial-ai-accessibility-assistant.md` | Real WCAG rule-checking done entirely by a proper accessibility engine, never by the model's judgment; the model's job is only alt-text and plain-language remediation writing. |
