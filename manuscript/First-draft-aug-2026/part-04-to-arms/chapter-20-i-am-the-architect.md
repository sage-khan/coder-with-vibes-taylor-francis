# Chapter 20: I Am the Architect

**Gist:**
- *THE BUILD ORDER, the book's central reusable framework: Situation and Mission, Execution, Administration and Logistics, Command and Signal.*
- *Monolith versus microservices (with a real Strangler Fig migration worked example), the CAP theorem, Amdahl's Law on parallel work, the database decision table, and file-format literacy are all real decisions here, not defaults to accept from an AI agent.*
- *The rest of the system-design vocabulary an AI agent will use casually and expect you to follow: storage systems, consistent hashing, quorum, bloom filters, API design essentials, and when asynchronous processing (message queues, event brokers, pub/sub) is the right call instead of the over-engineering Chapter 9 warned against.*
- *This chapter's spine line, carried through the rest of the book: AI can be the carpenter, but you have to remain the architect.*

> "I can only show you the door. You're the one that has to walk through it." - Morpheus, The Matrix (1999)

The Architect, in *The Matrix*, is the one entity in that entire system whose job is understanding the whole structure well enough to design it, even while everything running inside it, including increasingly capable agents, executes the details. That division of labor, someone has to actually hold the whole shape in mind, is exactly the argument of this chapter, and it's the argument the rest of Part IV is built on top of. AI can gather requirements with you, suggest a stack, draft a data model, even flag its own uncertainty. It should not be the one deciding, unsupervised, what your system's architecture actually is. That decision stays explicitly, deliberately human.

### Draw It Before You Build It

This chapter's title is worth saying to yourself until it stops sounding like a boast and starts sounding like a job description. Its spine is a framework I relied on across real projects long before this book existed, and it's built, on purpose, on the shape of a military five-paragraph order, because that format exists for exactly this reason: forcing a decision-maker to actually think through a mission before executing it, in a fixed sequence that's hard to skip steps in accidentally. I've named it THE BUILD ORDER, with a second, lighter resonance for anyone who'll also recognize the phrase from strategy games, and the two full project walkthroughs in Chapters 21 and 22 explicitly use it as their actual planning document before a line of code gets written, so the framework gets practiced on a real project rather than read once and set aside.

**Situation and Mission** comes first, and it is treated here as load-bearing, not a formality to rush past on the way to the actually interesting work. What problem, specifically, are you solving, for whom, and why now. What does "done" actually mean, stated concretely enough that you'd recognize it the moment you reached it. This is the requirements document, written down properly before any code exists, and skipping it is the single most common reason a technically well-built system ends up solving the wrong problem extremely well.

**Execution** is where the actual technical decisions live: the stack, language, framework, database, chosen for reasons specific to this project rather than because an AI agent suggested it first (Appendix C's landscape survey exists precisely so you have grounds to evaluate that suggestion rather than accept it by default); the monolith-versus-microservices decision, treated below as its own real question rather than just Chapter 9's cautionary example; the data model; what work can genuinely run in parallel versus what has a real, unavoidable dependency and must happen serially, a distinction that matters enormously once you're coordinating multiple people or multiple AI agents on the same project at once; and a rough, honest estimate of how long this actually takes, stated as a range and a confidence level rather than a single confident-sounding number. A single-point estimate you were never actually sure of is worse than a range that admits what you don't yet know, and asking yourself "what would have to be true for this to take twice as long" is a better estimation habit than asking an AI agent for a number and writing it down uncritically, since the agent's estimate carries exactly the same false confidence its code does until you've checked it.

**Administration and Logistics** covers everything that has to be decided for a project to actually ship rather than just exist as working code on someone's laptop: open source or closed, decided against the actual requirement rather than by default reflex either direction; repository creation and setup, applying Chapter 11's structure for real this time rather than as an exercise; permissions and collaborator access, applying Chapter 17's governance thinking to your own team rather than a hypothetical one; and where this actually deploys, applying Chapter 7's infrastructure literacy to a genuine decision instead of a drill.

**Command and Signal** closes the framework: who owns which decisions, with architecture staying explicitly the human's call, per this chapter's spine line below; how progress and problems actually get communicated, which is Chapter 12's documentation discipline in practice; and how the system reports its own health once it's live, logging and monitoring, the actual "signal" a running system needs to send back to the humans responsible for it.

> **PIT STOP:** take one real feature request you've received or invented, and write its Situation and Mission section in under five sentences, ending with a concrete, checkable definition of "done." If you can't state "done" concretely, that's the actual gap, not a formality you can skip.

Translating a stakeholder's plain-English requirement into something concrete enough to build from is a skill in its own right, worth seeing worked rather than just asserted. A stakeholder says, "we need a way to know which customers are at risk of leaving." That sentence alone is not a specification. Turning it into one means asking, and answering: what data actually indicates risk (support ticket volume, usage decline, contract renewal date approaching), what data model captures that (a customer table, a time-series of usage events, a computed risk score updated on some schedule), what service boundary this lives in (a standalone risk-scoring service, or a module inside an existing customer-data application), and what API contract exposes it to whatever will actually consume the answer (a dashboard, an alert, a sales team's CRM). The plain-English requirement and the technical specification are not the same document, and the translation between them is exactly the kind of judgment call this book keeps insisting an AI agent should assist with, not make unsupervised.

Monolith versus microservices deserves its own real decision here, not just a repeat of Chapter 9's cautionary tale about an AI agent over-architecting a simple notes app. Splitting a service into microservices is genuinely justified by independent scaling needs, one component under dramatically heavier load than the rest, independent deploy cadence, one team needs to ship daily while another ships monthly, and genuinely separate teams with genuinely separate ownership boundaries. It is not justified by aesthetics, by "that's what big companies do," or by wanting your resume to say you've worked with microservices. A monolith, well-organized internally so a future split remains possible if it's ever genuinely warranted, is the correct default for nearly everything a reader of this book will actually build, and the structural pattern from Chapter 11 you choose inside that monolith should follow the same deliberate logic: feature-based organization when teams own independent features, a layered or domain-driven design approach when the business logic itself is genuinely complex and benefits from explicit isolation, and a monorepo specifically when several applications must ship in lockstep with each other and the coordination cost of separate repositories would outweigh the benefit.

When a monolith genuinely has outgrown itself, the Strangler Fig pattern is the right way to split it, worth seeing as a real worked example rather than an abstract name. Picture an airline booking system that started, correctly, as one monolith and has now genuinely earned a split: Flight, BookingManagement, PassengerNotification, and LoyaltyProgram are each real, independent bounded contexts with different scaling needs (notification volume has nothing to do with booking volume) and different teams. The pattern's actual mechanism, and the reason it's named after a fig vine that grows around a host tree until the host is no longer structurally needed, is that you never do a big-bang rewrite. You stand up the new BookingManagement service alongside the existing monolith, route only booking-related requests to it through a thin façade (an API gateway or a reverse-proxy rule), and let the monolith keep handling everything else, unchanged, while you migrate one bounded context at a time. Each extracted service gets its own deployment pipeline and, critically, contract tests (tools like Pact are built for exactly this) that verify the new service and the still-shrinking monolith agree on the shape of the data crossing between them, so a schema change on one side can't silently break the other. The monolith only gets decommissioned once every bounded context has been strangled out of it, not before, which is precisely what makes this safer than a rewrite: the system stays fully working, in production, at every single point in the migration. Plutarch raised the same question about a literal ship two thousand years before anyone wrote a line of code: if the Athenians replaced every single plank of Theseus's ship, one at a time, over years, as each one rotted, is it still the same ship by the time the last original plank is gone. The Strangler Fig migration is that paradox made operational rather than philosophical, and it resolves the same way a working engineer actually needs it to resolve: the system's identity was never in any single plank, or any single bounded context, it was in the contract the whole vessel keeps honoring with the people depending on it, staying afloat, staying itself, the entire time the replacement happens underneath.

![](../figures/chapter-20/monolith-vs-microservices.drawio.png)

**Figure 20-1: The Strangler Fig Pattern**

Two more concepts belong in this chapter's toolkit, because "system design" without them is missing real, foundational vocabulary. The CAP theorem, proven formally by Gilbert and Lynch (2002) from a conjecture Eric Brewer first stated in 2000, says a distributed data store can guarantee at most two of three properties at once: Consistency (every read sees the most recent write, everywhere), Availability (every request gets a response, even during a failure), and Partition tolerance (the system keeps working even when network communication between its own nodes breaks). Since a real distributed system has to tolerate network partitions, the actual choice CAP forces on you is between consistency and availability when a partition occurs, not a free choice among all three. A banking ledger typically chooses consistency, an inconsistent balance is worse than a temporarily unavailable one; a shopping cart typically chooses availability, letting you keep adding items during a partition and reconciling afterward is worse for the business than refusing the request outright. Knowing which side of that tradeoff your specific system needs, before an AI agent picks a database and a replication strategy for you, is exactly the kind of architectural decision this chapter insists stays human.

![](../figures/chapter-20/cap-theorem-triangle.drawio.png)

**Figure 20-2: The CAP Theorem**

CAP only describes what happens during an actual network partition, and partitions are rare, most of the time your system is running normally, and there's still a real consistency-versus-latency tradeoff to make even then. Abadi (2012) named this gap and proposed PACELC as the fuller picture: if a Partition happens, choose between Availability and Consistency, exactly CAP's own tradeoff, Else, when the system is running normally with no partition, choose between Latency and Consistency instead, since returning the fastest available answer and returning the most up-to-date answer are still in tension even when every node can talk to every other node. A system that replicates writes synchronously to every replica before acknowledging one is choosing consistency over latency on the "else" side; a system that acknowledges a write after the first replica and lets the rest catch up asynchronously is choosing latency over consistency. Most real distributed databases make this second choice too, quietly, in their default configuration, and knowing to ask about it is the difference between discovering your database's actual consistency guarantees in the documentation and discovering them in an incident review.

Parallel versus serial work, planted earlier in this chapter's Execution section, has a real, named limit worth knowing rather than assuming more parallel workers always means proportionally more speed. Amdahl's Law, formalized by Gene Amdahl in 1967, states that a task's maximum possible speedup from parallelizing it is bounded by the fraction of that task that's genuinely parallelizable, no matter how many workers, cores, or agents you throw at the parallel portion. If twenty percent of a task is inherently serial (one step has to finish before the next can start, a database migration before the code that depends on its new schema, for instance), then even infinite parallel capacity on the remaining eighty percent caps your total speedup at five times, not the "just add more agents" intuition an AI agent will sometimes reach for when planning a multi-step task. This is the same discipline Chapter 26 applies to scaling infrastructure, applied here one level up, to planning the work itself: identify the genuinely serial dependency first, and don't expect parallelizing everything around it to fix the bottleneck that dependency actually is.

CAP, PACELC, and Amdahl's Law are all about how a system behaves once its major shape is already decided, a distributed store's consistency tradeoff, a parallel workload's real ceiling. Choosing what kind of database that shape is actually built on is its own decision, one level upstream of all three, and it deserves the same deliberate treatment, because "just use whatever the AI suggested" is exactly the kind of default this book keeps warning against. Choosing among database types is a decision table, not a popularity contest, and the right question is never "which database is best" but "which one matches what this specific data actually needs to do."

**TABLE 20.1: Database Types**

| Database type | Use case |
|---|---|
| Relational (Postgres, MySQL) | Data is genuinely structured and related across tables, and transactions (all-or-nothing operations across multiple changes) actually matter |
| Document (MongoDB) | Schema is flexible or evolving, and structure is naturally nested; forcing it into rigid tables would cost more than it gains |
| Key-value (Redis) | Relationships between records genuinely don't matter and pure speed does; caching and session storage are the classic cases |
| Columnar (Snowflake, ClickHouse) | Analytics at genuinely large scale; less likely to be this book's typical reader's first need, but worth knowing exists before discovering it after building something that should have used one |
| Graph (Neo4j) | The relationships between your data are themselves the actual product, not an incidental detail; fraud detection networks and recommendation engines are common real examples |
| Vector (Pinecone, Chroma, Weaviate) | You need embeddings and similarity search, "things like this" rather than "things that exactly match this"; the storage layer underneath most retrieval-augmented generation systems |
| Time-series (InfluxDB, TimescaleDB) | Data arrives stamped with time and the questions you'll ask are almost always about a range or a trend, sensor readings, metrics, prices, not a single record |
| Search (Elasticsearch, OpenSearch) | The core access pattern is full-text or fuzzy search across large volumes of text, not exact-match lookups a relational index already handles well |

![](../figures/chapter-20/database-decision-tree.drawio.png)

**Figure 20-3: The Database Decision Tree**

> "If I have seen further, it is by standing on the shoulders of Giants." - Isaac Newton, letter to Robert Hooke, 1675

Once you know which database type you actually need, two more decisions sit directly on top of it and get skipped just as often. The first is caching: whether, and how, to keep a copy of frequently-needed data somewhere faster than the database itself.

**TABLE 20.2: Caching Patterns**

| Caching pattern | Function |
|---|---|
| Cache-aside | The application checks the cache first; on a miss, it reads the database itself and writes the result back to the cache. Choose it when you want full, explicit control over what gets cached and when; the default, simplest pattern for most applications |
| Read-through | The cache sits in front of the database and handles the miss itself, fetching and storing before returning. Choose it when multiple services share the same caching logic and shouldn't each reimplement it |
| Write-through | Writes go to the cache first, which immediately writes through to the database before acknowledging. Choose it when strong consistency between cache and database matters more than write latency |
| Write-back | Writes go to the cache first and reach the database asynchronously afterward. Choose it when writes are frequent enough that the database can't keep up synchronously, and briefly stale data on failure is an acceptable tradeoff |
| Cache stampede protection | Only one request is allowed to actually reload an expired key; the rest wait or serve stale data briefly. Choose it when a single hot key expiring under high concurrent traffic could otherwise send a flood of identical requests straight to the database at once |

The second is indexing: telling the database in advance which lookups deserve to be fast, since an index speeds up exactly the queries it was built for and slows down every write that now has to keep it current.

**TABLE 20.3: Database Index Types**

| Index type | Tradeoffs |
|---|---|
| B-tree (the default in most relational databases) | Equality and range queries, sorted lookups. Larger and slower to write than a more specialized index built for one narrow query shape |
| Hash | Exact-match lookups only. No range queries, no sorting, no partial-key search at all |
| Composite | Filtering on multiple columns together in a fixed, known order. Column order matters; a query that skips the first indexed column gets no benefit from the rest |
| Full-text | Keyword and search-as-you-type queries over text columns. Heavier to build and maintain than a plain index, and language-specific tokenization adds real complexity |
| Partial | Queries that only ever touch a small, known subset of rows (an `is_active = true` filter, for instance). Only helps the specific condition it was built around, nothing else |

Picking the wrong index type doesn't just fail to help, a composite index built in the wrong column order, or a full index built where a partial one would do, adds real write overhead for a query pattern that will never actually use it, which is why this decision belongs in the same deliberate category as the database-type table above, not an afterthought added once a query is already slow in production.

Database type, caching, and indexing all govern how data behaves once it's inside your system. What shape it takes on its way in or out, the actual file format, deserves the same discipline, and the test worth internalizing is simple to state and easy to forget under deadline pressure: don't ask what format a file is, ask who or what reads it next, and what they actually need from it. A `.csv` file destined for a spreadsheet or a quick pandas load wants simple, flat, tabular structure. A `.json` file moving data between two services wants nested structure that survives serialization cleanly. A `.parquet` file serving large-scale analytics wants columnar storage optimized for exactly the kind of aggregation queries analytics workloads run. A `.pdf` wants to be read by a human and to look identical everywhere it's opened. Source files, `.py`, `.md`, and the like, want to be read and changed by a person or an agent, not merely rendered. The same underlying information looks different depending on this one question, and getting the answer wrong produces files that technically hold the right data and are nonetheless the wrong shape for what actually needs to happen to them next.

That same "who reads this next" question scales up to the storage layer itself, not just the file format sitting on top of it, and the vocabulary is worth having before an AI agent picks a storage backend for you without your ever noticing there was a decision to make.

**TABLE 20.4: Storage Systems**

| Storage type | What it's actually for |
|---|---|
| Block storage (an EBS volume, a VPS's own disk) | Raw, fixed-size chunks a server's operating system formats and manages itself, exactly what a database's own files sit on; fast, low-level, tied to one server at a time |
| File storage (NFS, a shared network drive) | A familiar folder-and-file hierarchy, shared and accessed by multiple machines at once, the right choice when several services genuinely need to read and write the same files concurrently |
| Object storage (Amazon S3, Cloudflare R2) | Whole, immutable objects addressed by a key rather than a file path, no folder hierarchy to manage, built for durability and near-infinite scale, the default home for user uploads, backups, and static assets |
| Distributed file system (HDFS, Ceph) | File storage's own semantics, stretched across many machines so no single disk failure loses data and no single machine's capacity caps the whole system; the layer underneath large-scale data processing before object storage largely replaced it for new systems |
| Data lake (built on object storage, catalogued with a tool like AWS Glue or Apache Iceberg) | Raw data of every shape, structured, semi-structured, unstructured, kept in its original form rather than forced into a schema up front, queried and structured later by whatever actually needs to read it, the opposite instinct from a relational database's schema-first discipline |

The pattern across all five rows is the same one this chapter keeps returning to: the right storage layer is the one that matches what actually needs to happen to the data next, not the one that sounds most impressive in a system-design interview.

> **PIT STOP:** pick one project, real or planned, and fill out this chapter's database decision table honestly against its actual data, then write one sentence ruling out the alternative you're most tempted to default to out of habit.

Every decision so far in this chapter has been about where data lives and what shape it takes. Sometimes what your data actually needs goes a level deeper still: not just the right storage engine, but an explicit, shared vocabulary for what things mean and how they relate to each other, not merely where they physically live. This is the territory of ontologies and knowledge graphs, and I've built exactly this kind of system directly, in my own work on veritas-aidb, an ontology-aware, polyglot dataops architecture built around the recognition that different data genuinely needs different storage, and that data's meaning and relationships are frequently as important a design concern as its storage format. When your data's actual value lies in what it means and how it connects, not just where it's parked, an ontology-aware approach answers a question a decision table of database types alone can't.

There's a practical, buildable bridge from that idea to something you can run against your own codebase today, and it's worth naming directly rather than leaving it abstract: turning the codebase itself into a navigable knowledge graph, using a tool like Graphiti, tracking entities, their relationships, and how those relationships changed over time. Once that graph exists, an agent, or a person, can ask "what actually touches this module, and why," and get a real, structured answer, instead of grepping and guessing, which is the concrete, working answer to the shallow-search problem Chapter 12 raised and didn't fully resolve on its own.

Ontology is only one piece of a much wider data stack an AI system actually depends on, and it's worth naming the whole stack once so the individual pieces stop sounding interchangeable:

**TABLE 20.5: The Data Stack**

| Concept | Function |
|---|---|
| Ontology | Shared vocabulary for what things mean and how they relate (Neo4j) |
| Processing layer | Distributed processing across a dataset too large for one machine (Spark) |
| Data pipeline | Scheduled movement and transformation of data between systems (Airflow) |
| Entity | The canonical record for a real-world thing, a customer, a product (Salesforce) |
| Semantic layer | A consistent business-meaning layer over raw tables, what "revenue" actually means, everywhere (Looker) |
| Orchestration | Coordinating multi-step workflows and their dependencies (Prefect) |
| Metadata | Data about the data itself, structure, lineage, ownership (Apache Atlas) |
| Schema | The enforced structure a record must conform to (Avro) |
| Observability | Detecting when data quietly stops looking like it should (Monte Carlo) |
| Storage layer | Large-scale storage and query execution (Snowflake) |
| Data modeling | Designing how entities and relationships are actually represented (ER/Studio) |
| Data lineage | Tracing exactly where a given piece of data came from and what touched it (OpenLineage) |

None of these named tools are an endorsement over their competitors, they're one concrete example apiece so the concept isn't left abstract. The point worth carrying forward is narrower: an AI system that looks like "just a model" is usually sitting on top of most of this stack, and knowing the stack exists is what lets you diagnose a bad answer as a data problem instead of assuming the model itself is at fault. Taken together, that table is what a team means when it says DataOps: treating the reliability, lineage, and quality of the data flowing through all of it with the same operational discipline Chapter 24 teaches for shipping code, monitored, versioned, and owned, rather than left as an unmanaged pile of pipelines nobody's watching until a report quietly comes out wrong.

Zoom back out from that data stack to the system built on top of it, and a handful of further system-design terms are worth knowing by name even at this book's introductory depth, since an AI agent will use them casually and you should be able to tell whether it's using them correctly. Idempotency means an operation produces the same result no matter how many times it's repeated, the exact property Chapter 22's feed-polling task was deliberately designed around, essential for anything that might be retried after a network failure. A circuit breaker stops calling a failing downstream service after enough consecutive failures, instead of hammering it and making the failure worse, tripping back to normal only after a cooldown confirms the service has recovered. Backpressure is a system's way of signaling upstream that it's overwhelmed and needs incoming work slowed down, rather than silently dropping requests or crashing. Sharding splits a large dataset across multiple database instances by some key (a user ID range, a region), distinct from replication, which copies the same data to multiple instances for redundancy rather than splitting it. Consensus and leader election are the mechanisms distributed systems use to agree on a single source of truth (which node is currently in charge) even when individual nodes can fail or disagree, the actual machinery underneath a database cluster's failover behavior. And a service mesh (with a sidecar proxy attached to each service) handles cross-cutting concerns, retries, encryption, observability, uniformly across every service in a microservices architecture, rather than reimplementing them inside each one. Four more terms round out this same vocabulary. Consistent hashing solves a narrower but common problem inside that sharded world: when the number of nodes in a cluster changes, adding or removing a server, it remaps only a small fraction of existing keys to a new node instead of reshuffling almost everything, the specific property that makes horizontal scaling of a cache or a database cluster survivable rather than a full re-migration every time capacity changes. Quorum is the vote count a distributed system requires before it accepts a read or a write as valid, commonly more than half the nodes in a cluster, and it's the actual mechanism underneath a claim like "this system tolerates one node failing without losing data," not a vague promise. A bloom filter is a small, deliberately lossy structure that can say "this key is definitely not in the set" with certainty and "this key is probably in the set" with a tunable false-positive rate, trading a little accuracy for a large reduction in expensive lookups, the trick a database uses internally to avoid checking disk for a key that was never written in the first place. And a service registry is what makes any of this possible without hardcoding IP addresses everywhere: services register their own location on startup and deregister on shutdown, so the rest of the system can always ask "where is the current PassengerNotification instance right now" and get a correct answer, even after an auto-scaling event has replaced half the fleet. None of these need to be mastered here. All of them are worth recognizing on sight, the same driver-level competence this book has argued for since Chapter 1.

Idempotency belongs to a broader family of API decisions worth naming together, since an AI agent will pick a default for each one the moment it scaffolds an endpoint, whether or not its default is what your system actually needs. Versioning, a `/v1/orders` path or a version header, decides how you change an API's shape later without breaking every client already integrated against the old one; skip it and your first breaking change becomes a coordinated outage instead of a routine deploy. Pagination, cursor-based or offset-based, decides whether a request for "all orders" returns ten records or ten million; skip it and a client's first real production dataset is the moment your endpoint times out. And structured error handling, a real error code and a message a caller can act on, rather than a bare 500, decides whether a client, human or AI agent, can actually tell what went wrong and correct it, versus getting an opaque failure it can only retry blindly, the same fluent-but-wrong failure mode Chapter 8 already warned against, now on the server's side of the conversation.

Chapter 9 used a message queue as the textbook example of an AI agent over-architecting a simple notes app, and that framing was correct for three users and one shared feature. It's worth being equally precise about the other side of that same coin: once a real event needs to reach multiple independent consumers, or a slow task genuinely shouldn't block the request that triggered it, asynchronous processing stops being a YAGNI violation and becomes the actual right answer, and it's worth knowing the specific shapes that pattern takes rather than treating "add a queue" as one undifferentiated fix.

**TABLE 20.6: Asynchronous Processing Patterns**

| Pattern | When it's the right call |
|---|---|
| Message queue (RabbitMQ, Amazon SQS) | One producer, one consumer, work that must happen but doesn't need to happen synchronously, an order confirmation email after checkout, a report generated after a user requests it |
| Event broker / event bus (Kafka, Amazon EventBridge) | One event needs to reach several independent consumers who don't know about each other, an order-placed event that a shipping service, an analytics pipeline, and a loyalty-points service all need to react to separately |
| Pub/sub | The general pattern underneath both rows above: publishers emit events without knowing who, if anyone, is listening, and subscribers register interest in a topic without knowing who published it, the decoupling that lets a new consumer get added later without touching the producer's code at all |
| Background job / task scheduler (Celery Beat, cron) | Work that has to run, but on your system's own schedule rather than in response to a live request, Chapter 22's feed-polling task is exactly this pattern, worked in full |
| Stream processing (Kafka Streams, Apache Flink) | The data itself is a continuous, unbounded flow rather than discrete jobs, and you need to compute something over it, a running total, a rolling average, an anomaly flag, as it arrives, not in a nightly batch |

Reach for any of these only once profiling or a genuine multi-consumer requirement has actually shown you need one, the same discipline Chapter 26 applies to caching. Reaching for one by default, the way the AI agent in Chapter 9's cautionary example did, adds a broker to operate, a new failure mode (a consumer falling behind or dying silently), and a debugging story that's considerably harder to reason about than a function call, for a problem you may not actually have yet.

If what you're actually architecting has a language model somewhere inside it, the same decision-table discipline applies to a specific set of components a plain web application doesn't need, and skipping any one of them is exactly how a working demo turns into an unreliable, unaffordable, or unsafe production system.

**TABLE 20.7: Production LLM Architecture**

| Component | Function |
|---|---|
| API gateway | Single entry point that authenticates requests and rate-limits before they ever reach a model. Skip it and any client can hammer your most expensive resource directly, with no throttle |
| Load balancing | Spreads inference requests across multiple model-serving instances. Skip it and one overloaded instance times out while others sit idle |
| Caching layer | Stores responses to repeated or near-identical prompts. Skip it and you pay full inference cost for the same question every single time it's asked |
| Model serving | Routes each request to the right-sized model for its actual complexity. Skip it and every query, trivial or not, runs on your most expensive model by default |
| Vector database | Stores embeddings for retrieval-augmented generation, Chapter 22's retrieval layer at production scale. Skip it and RAG has nothing to actually retrieve from, and the model falls back on what it was trained on, not your data |
| Queue and async processing | Lets long-running generation happen off the request-response cycle. Skip it and a slow generation blocks the client connection until it times out |
| Observability and monitoring | Tracks latency, token usage, and failure rate per request. Skip it and a quality regression or a cost spike goes unnoticed until someone complains or the bill arrives |
| Security and guardrails | Validates input and filters output for unsafe content, per Chapter 10 and Chapter 17. Skip it and the system trusts a prompt the same way it would trust a form field, exactly the mistake Chapter 10 warns against |
| Reliability and resilience | Retries, circuit breakers, and a fallback model when the primary one fails. Skip it and one upstream provider outage takes your entire product down with it |
| Cost optimization | Deliberately matches model size and context to what the task actually needs, Chapter 16's own discipline applied at the architecture level. Skip it and the Chapter 16 and Chapter 30 pattern repeats: nobody chose the spend, it just accumulated |

Build-versus-buy is worth a first pass here, with the deeper scaling question deliberately held for Chapter 26: does this specific problem genuinely require custom-built software, or does an existing tool already solve it well enough that building your own version would be reinventing something, badly, at real opportunity cost. Plant that question now; Chapter 26 answers the scaling half of it once you've actually built and run something real enough to reason about honestly.

Which leaves this chapter's actual spine line, the one worth carrying through the rest of the book: AI can be the carpenter, but you have to remain the architect. A carpenter, however skilled, builds what the plans specify. The plans, the actual shape of the thing, what it's for, how its pieces relate, what happens when it's put under real load, stay a human responsibility, and that responsibility is precisely what THE BUILD ORDER exists to help you exercise deliberately, on every project from here forward.

![](../figures/chapter-20/the-build-order-flowchart.drawio.png)

**Figure 20-4: The Build Order**

---

## DRILL

**Objective:** Run a real problem through the full Build Order, from a vague stakeholder request to a concrete technical specification, before writing any code.

**Manual Drive:** Take a genuinely vague request, real or invented ("we need better visibility into X," "customers keep asking for Y") and work it through all four sections of THE BUILD ORDER by hand: Situation and Mission (a real requirements note), Execution (stack, monolith-or-not, data model, parallel-versus-serial work), Administration and Logistics (open source or closed, repo setup, deployment target), and Command and Signal (who owns what, how health gets reported).

**Verification:** Show your completed Build Order to someone unfamiliar with the request and confirm they can explain back to you, correctly, what's being built and why, using only your document.

**Auto Cruise:** Ask an AI agent to draft its own Build Order for the same vague request, before it does any implementation work, and compare its Situation and Mission section against yours specifically, since that's the section most likely to reveal whether it actually understood the problem or jumped straight to a plausible-sounding solution.

**Stretch:** For the same project, fill out the database decision table from this chapter honestly, and write two sentences justifying your choice against at least one alternative you deliberately ruled out.

---

## NOTES

1. Brewer, E. (2000), keynote conjecture presented at PODC (Symposium on Principles of Distributed Computing), formally proven by Gilbert, S. and Lynch, N. (2002), "Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services," *ACM SIGACT News*, 33(2), 51-59, DOI: 10.1145/564585.564601.
2. Amdahl, G. (1967), "Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities," AFIPS Conference Proceedings.
3. The Strangler Fig migration example here is drawn from my own monolith-to-microservices modernization work with Docker and Kubernetes, not from a published case study. The pattern itself is Martin Fowler's; see Fowler, M. (2004), "StranglerFigApplication," martinfowler.com (accessed 2026-08-07 15:20).
4. Plutarch, *Life of Theseus*, 23.1, the earliest surviving statement of the Ship of Theseus paradox.
5. Kleppmann, M. (2017), *Designing Data-Intensive Applications*, O'Reilly Media, the standard reference covering idempotency, circuit breakers, backpressure, sharding, and consensus in real depth, for any reader who wants to go past this chapter's introductory definitions.
6. Abadi, D. (2012), "Consistency Tradeoffs in Modern Distributed Database System Design: CAP is Only Part of the Story," *IEEE Computer*, 45(2), 37-42, DOI: 10.1109/MC.2012.33.
7. *The Matrix* (1999), written and directed by the Wachowskis, Warner Bros. The line is Morpheus's.
8. Newton, I. (1675). Letter to Robert Hooke, 5 February 1675. The image is older than Newton, traced to Bernard of Chartres via John of Salisbury's *Metalogicon* (1159).
