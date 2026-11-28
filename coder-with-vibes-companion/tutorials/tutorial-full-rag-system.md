# Tutorial: Build a Production-Grade RAG System

I built a basic document-chat tool earlier in this directory, and if you worked through it you already know its limits. It answers questions against a handful of clean PDFs reasonably well, and falls apart the moment you point it at what a real client actually hands you: five hundred scanned contracts, half of them photographed at an angle, mixed with spreadsheets and a folder of old emails, and a demand that the answers come back with a citation a human can actually check. That gap, between "a RAG demo" and "a RAG system a business will actually trust," is almost entirely about the parts a basic implementation skips: real OCR, real metadata, a retrieval step that does more than one similarity search, and an evaluation harness that tells you when you've made it worse instead of better. This tutorial builds that version.

## Requirements

- Ingests PDFs, scanned images, and `.docx` files, not just clean text PDFs, and extracts usable text from all three.
- Attaches real metadata to every chunk: source filename, page number, and ingestion date, at minimum, since "the model found this somewhere in the corpus" is not an answer a client can act on.
- Retrieves with a hybrid approach, keyword search alongside vector similarity, not vector search alone, because exact terms (a contract number, a legal citation, a part number) are exactly what pure embedding similarity is weakest at matching.
- Reranks the hybrid results before they reach the model, since the top result from two different retrieval methods combined naively is often worse than either method's own top result alone.
- Every answer cites the specific source document and page it came from, and refuses to answer, rather than guessing, when nothing in the corpus actually supports a confident answer.
- Has a real evaluation set, ten to twenty question-and-expected-answer pairs you've written by hand against your own corpus, so a change to chunking or the retrieval pipeline has a pass/fail signal instead of "it feels a bit better."

The realistic client here is a small law firm or consulting practice with a shared drive full of scanned and native documents that nobody can search except by remembering roughly which folder something's in.

## Stack

**Ingestion and OCR**: `PyMuPDF` (`fitz`) for native PDF text extraction, since it's fast and preserves page numbers cleanly, and `pytesseract` (a Python wrapper around the open-source Tesseract OCR engine) for anything that's actually a scanned image, PDF or otherwise. The reason for two paths rather than running everything through OCR uniformly: OCR is slower and noisier than native text extraction, and running it on a PDF that already has a clean text layer throws away accuracy for no reason. Check which situation you're in per file (`PyMuPDF` can tell you whether a page has an extractable text layer) and route accordingly.

**Chunking**: a recursive character splitter (`langchain-text-splitters`' `RecursiveCharacterTextSplitter`, usable on its own without the rest of the LangChain framework) with a genuine overlap between chunks, around 15 percent of the chunk size. The alternative, splitting on a fixed character count with no overlap, routinely cuts a sentence, or an entire clause of a contract, in half at a chunk boundary, and the half that ends up in a chunk with no context around it becomes unretrievable.

**Vector store**: `pgvector`, a Postgres extension, over a dedicated vector database like Pinecone or a lighter one like Chroma. The honest tradeoff: Chroma is faster to stand up for a demo and genuinely fine for a single-user prototype. Pinecone is a managed service with less operational overhead but a recurring cost and your data sitting on someone else's infrastructure by default. `pgvector` wins here specifically because this system also needs real relational metadata, who uploaded a document, what client matter it belongs to, when it was ingested, and keeping that in the same database as the vectors means one query can filter by metadata and search by similarity together, instead of maintaining two separate systems that have to stay in sync.

**Keyword search**: Postgres's own built-in full-text search (`tsvector`/`tsquery`), running in the same database as the vectors, for the same reason: one system, one query surface, instead of standing up a separate Elasticsearch cluster for a capability Postgres already has built in at this scale.

**Reranking**: a cross-encoder reranker (`sentence-transformers`' `cross-encoder/ms-marco-MiniLM-L-6-v2` is a solid, free, locally-runnable choice) run on the combined top 20 results from the hybrid search, cut down to the real top 5 before they reach the model. A cross-encoder scores a query against a candidate document directly, rather than comparing two independently-computed embeddings, which is slower per comparison but meaningfully more accurate, and running it on 20 candidates instead of the whole corpus keeps that cost manageable.

## Architecture

Ingestion is its own offline pipeline, not something that runs live when a user asks a question: a file lands in a watched folder, gets routed to native extraction or OCR depending on whether it has a text layer, gets chunked with metadata attached to every chunk, and gets written to Postgres as both a vector embedding and a full-text-indexed row. Query time is separate and fast: a user's question gets embedded and also used as-is for the full-text search, both run against Postgres, the combined candidate set gets reranked, the top handful of chunks (with their metadata) get assembled into a prompt, and the model answers strictly from what's in that prompt, citing the specific source and page for each claim.

## Stage 1: get real text out of a messy folder

```
Persona: You are a Python developer building a document ingestion
pipeline.

Context: I'm building a RAG system for a law firm's document folder,
a mix of native PDFs, scanned PDFs, and .docx files. I need a single
ingest.py that walks a folder, detects which extraction path each
file needs, and produces plain text with page numbers attached.

Instruction: Write an ingest.py that: (1) walks a given directory
recursively, (2) for each PDF, uses PyMuPDF to check whether each
page has an extractable text layer; if yes, extract it directly, if
no, render the page to an image and run pytesseract on it, (3) for
each .docx, extracts paragraph text with python-docx, (4) returns a
list of records, each with source filename, page number (1 for
.docx), and extracted text.

Format: One file, ingest.py, plus a requirements.txt covering
PyMuPDF, pytesseract, and python-docx (note in a comment that
pytesseract also requires the Tesseract binary installed separately,
not just the pip package).
```

Run this against a real folder with at least one deliberately scanned document in it before moving on. Open the extracted text yourself and confirm the OCR output is actually legible, not garbled, before trusting it downstream.

## Stage 2: chunk with metadata and load into Postgres

```
Persona: You are a Python developer setting up a hybrid search
database.

Context: ingest.py produces a list of {source, page, text} records.
Here is that code: [paste it]. I have a Postgres database with the
pgvector extension installed. I need chunks written to a table with
both a vector embedding column and a full-text-searchable column.

Instruction: Write a load.py that: (1) creates a chunks table with columns
for id, source, page, chunk_text, embedding (vector type), and a
generated tsvector column for full-text search, (2) chunks each
record's text using RecursiveCharacterTextSplitter with roughly 15%
overlap, (3) embeds each chunk with a real embedding model, (4)
inserts every chunk with its source and page metadata preserved.

Format: Extend the pipeline with load.py and a schema.sql for the
table definition, including the GIN index the tsvector column needs
to make full-text search fast rather than a sequential scan.
```

Query the table directly with plain SQL after loading a real folder. Confirm the page numbers actually match the source document before writing a single line of retrieval code, since a metadata bug here silently poisons every citation the system will ever produce.

## Stage 3: hybrid retrieval and reranking

```
Persona: You are a Python developer building the retrieval half of a
RAG pipeline.

Context: chunks are loaded into Postgres with both embeddings and
full-text search available. I need a retrieval function that
combines both search types and reranks the result before it reaches
an LLM.

Instruction: Write a retrieve.py with a function that: (1) embeds the user's
query and runs a pgvector similarity search for the top 10 chunks,
(2) runs a tsquery full-text search for the top 10 chunks on the same
query, (3) merges the two result sets, deduplicating by chunk id, (4)
reranks the merged set with a cross-encoder (sentence-transformers,
cross-encoder/ms-marco-MiniLM-L-6-v2), and (5) returns the top 5
reranked chunks with their source and page metadata intact.

Format: One file, retrieve.py.
```

Run the same evaluation question through vector-only search, then through your new hybrid-plus-rerank function, side by side. If hybrid isn't clearly better on at least the keyword-heavy questions in your eval set (a contract number, a specific clause reference), something in the merge or rerank step is wrong before you move on.

## Stage 4: answer with citations, and refuse when unsupported

```
Persona: You are a Python developer wiring the final answer-generation
step of a RAG pipeline.

Context: retrieve.py returns the top 5 reranked chunks with source
and page metadata. I need the final answer step to cite its sources
and explicitly refuse to answer when the retrieved chunks don't
actually support a confident answer, rather than guessing.

Instruction: Write an answer.py that assembles the retrieved chunks into a
prompt instructing the model to: answer only from the provided
chunks, cite the source filename and page for every factual claim in
the format (source.pdf, p.4), and respond with "I don't have enough
information in the available documents to answer this" if the chunks
don't actually contain a supporting answer, rather than filling the
gap with general knowledge.

Format: One file, answer.py, plus a main.py that wires ingest, load,
retrieve, and answer together into a single CLI: python main.py ask
"question here".
```

## What verified actually looks like

Write your evaluation set now if you haven't already, ten to twenty real questions against your own test corpus with an expected answer and expected source document for each. Run all of them through `main.py ask` and score three things by hand: did it cite the right document, did it cite the right page, and did it correctly refuse on the one or two questions in your set that the corpus genuinely doesn't answer. A system that answers every question confidently, including the ones it has no basis for, has failed the one requirement that actually matters most for this kind of tool. Re-run the same eval set after any change to chunking, retrieval, or reranking, and treat a regression on a previously-passing question exactly like a broken test in a codebase: something to fix before you touch anything else.
