# Project Bank: Freelance-Scale Practice Projects

A bank of project ideas, organized by difficulty, for readers who want more DRILL-scale practice beyond what fits inside a single chapter's DRILL box. These mirror the kind of AI-integration brief that shows up on freelance platforms like Upwork rather than toy tutorial exercises, in keeping with the same standard the book's own DRILL boxes are written to.

Upwork's own "In-Demand Skills 2026" report notes AI Integration and AI Chatbot Development among its fastest-growing requested skills, and that recent postings increasingly combine a single model call with retrieval, tool use, and workflow automation rather than asking for a standalone chatbot. That framing is the reason the projects below escalate from a single LLM call toward multi-agent, production-grade systems rather than staying flat at "build a chatbot."

Source: Upwork Inc., "Upwork's In-Demand Skills 2026," investors.upwork.com, 2026.

## Suggested progression

Rather than organizing by AI concept, work through increasing project complexity:

1. Your first LLM app
2. Chat interfaces
3. Prompt engineering
4. Function calling
5. Structured outputs
6. RAG fundamentals
7. Production-grade RAG
8. Agentic workflows
9. Multi-agent systems
10. AI automation
11. Voice AI
12. Computer vision
13. AI coding tools
14. Enterprise integrations
15. Deployment and observability
16. Evaluation, testing, security, and cost optimization

## Beginner: single LLM

| Project | Core skills | Natural extension |
|---|---|---|
| AI chatbot | API calls, streaming responses, chat history, prompt engineering | Memory, personas, conversation export |
| Document chat (basic RAG) | Embeddings, chunking, vector DB, citations | Chroma, FAISS, or pgvector as the store |
| AI email assistant | Summarize inbox, draft replies, classify, extract action items | |
| AI meeting summarizer | Transcript in, summary/decisions/tasks/follow-up email out | |
| AI code reviewer | Accepts a PR diff, checks bugs/readability/security/performance | Pairs directly with Appendix A's code review prompt |
| AI SQL assistant | Natural language to SQL, schema-aware | |
| AI documentation generator | Generates README, API docs, code comments, architecture docs | |

## Intermediate: real business apps

| Project | Core skills | Natural extension |
|---|---|---|
| Full RAG system | PDF upload, OCR, metadata, hybrid search, reranking, citations, evaluation | This alone represents an entire class of real freelance briefs |
| Customer support AI | Integrates Zendesk/Freshdesk/Intercom; retrieves knowledge, drafts replies, escalates, sentiment | |
| AI knowledge-base search | Internal docs across SharePoint, Google Drive, Confluence, Notion | |
| AI resume screener | Extract skills/experience/education, rank candidates | |
| AI invoice processor | OCR to extraction to validation to accounting-system entry | |
| AI contract analyzer | Extract obligations, risks, dates, clauses | |
| AI CRM assistant | Connects HubSpot/Salesforce; summarize accounts, draft emails, suggest next actions | |
| AI data analyst | CSV upload to Q&A to charts to insights to dashboard | |
| AI web scraper | Scrape, clean, summarize, export | |
| AI research assistant | Search, summarize, compare, cite, export report | |
| AI report generator | Automates weekly/monthly/quarterly reports from real business data | |

## Advanced

| Project | Core skills |
|---|---|
| Multi-agent research system | Planner, researcher, verifier, writer, critic agents |
| Autonomous coding agent | Plan, edit code, run tests, debug, commit |
| AI workflow automation | Connects Gmail, Slack, Notion, Calendar, CRM |
| Browser agent | Fills forms, navigates sites, collects information, automates repetitive tasks |
| Voice AI assistant | Speech to LLM to speech, with interruption handling, memory, function calling |
| AI sales agent | Lead to research to personalization to email to CRM to follow-up pipeline |
| AI customer service agent | Memory, tool calling, order lookup, refund requests, escalation |
| AI coding copilot | Works inside an editor: explain, refactor, generate tests, debug |
| AI browser extension | Summarize page, rewrite text, translate, extract data |
| AI Slack bot | Answer company questions, schedule meetings, summarize channels, search docs |
| AI GitHub assistant | Reviews issues, PRs, documentation automatically |
| AI financial analyst | Reads spreadsheets/reports/balance sheets, produces insights/charts/forecasts |

## Production and infrastructure

These are commonly requested in real consulting engagements but skipped in most tutorials: a prompt management platform, an LLM evaluation framework, a prompt versioning system, a semantic cache, a model router across providers, a cost-tracking dashboard, token-usage analytics, LLM guardrails, an AI observability platform, and a hallucination-detection system. Chapter 16's token-economics notebook, `ch16-token-economics.ipynb` under `notebooks/`, is a useful starting point for the cost-tracking and token-analytics entries specifically.

## Enterprise integrations

Real clients frequently ask for AI connected to existing software rather than a greenfield app: Google Workspace, Microsoft 365, Notion, Confluence, Jira, GitHub, Shopify, WooCommerce, Salesforce, and HubSpot are the most commonly requested integration targets.

## Specialized domains

Medical document assistant, legal document reviewer, insurance claims processor, real estate assistant, recruitment assistant, AI tutor, language-learning coach, personal finance advisor, marketing copy generator, SEO optimization assistant, AI image-tagging pipeline, video-transcript search engine, AI podcast summarizer, AI translation platform, AI accessibility assistant.

Domains like medical and legal documents carry the same standing caveat as Appendix E's legal-work case study: this is a starting point for practice, not a substitute for a real domain-expert review pass before anything here is relied on in production.

## General engineering practice bank (Chapter 32)

Everything above is an AI-integration brief. This bank is different: general software-engineering and systems competence, staged beginner through expert and mapped to the specific chapters that teach each skill, originally written for the book's own "Build Your Legend" material before that content was folded into Chapter 32's "The Long Game" section. Each project states a plain, checkable definition of done rather than a vague theme, and "done" means you can actually show the evidence, not describe what you'd do.

**Beginner**

| Project | Done means |
|---|---|
| A verified backup system | Cron-scheduled, off-box via SSH to a second machine (Ch. 7). You deleted real test data and restored it purely from the backup, and can show the log of that restore |
| A home-lab service | A VPS or spare machine running one real service you actually use daily, with a systemd unit file you wrote yourself. You can explain, from memory, what happens if the process crashes and how you'd know |
| A genuinely tedious automation, solved | A shell script (Ch. 4) that removes a real piece of friction from your own life. You've actually used it in place of the manual version for at least a week running |
| A partitioned, dual-formatted USB drive | NTFS and FAT32 partitions on the same physical drive, built by hand (Ch. 2), with a one-paragraph writeup of when you'd actually choose each format |

**Pro**

| Project | Done means |
|---|---|
| A visible refactor | A small, real application with the SOLID and YAGNI discipline from Ch. 9 applied deliberately, a before-and-after commit pair, and a commit message explaining why, not just what |
| A published rule-file setup | A real rule file, MEMORY.md, and CONTEXT.md for an existing project of yours, published so others can see the Ch. 12 pattern in practice |
| A domain-specific CIPFE prompt library | A documented set of full CIPFE prompts (Ch. 15) for one domain you know well, with a short note on what changed in your outputs once you started using them |
| A security-hardening writeup | Run Appendix B's checklists, honestly, against a real project, then publish the audit: what you found, what you fixed, what you decided not to fix and why |

**Expert**

| Project | Done means |
|---|---|
| A full Build Order-driven project | Documented publicly from Situation and Mission through deployment (Ch. 21, 22), including the parts that changed from your original plan and why |
| A justified architecture decision | A project that justifies, in writing, a genuine microservices split or a genuine monolith choice, citing the specific criteria from Ch. 20 rather than defaulting either direction out of habit |
| A real CI/CD pipeline | Lint and test on every PR, build and tag on merge, a documented rollback procedure you've actually tested once (Ch. 24) |
| A knowledge-graph or Graphiti-based codebase map | Turn a real codebase into a navigable knowledge graph (Ch. 20), with a short writeup of one real question it let you answer that grepping wouldn't have |

Presentation matters as much as the building. Six pinned GitHub repositories, each with a clean root README (what it solves, why you built it, the stack, how to run it), and a profile README following the template in Chapter 32's own "The Long Game" section, is the minimum bar before any of the above counts as portfolio-ready.
