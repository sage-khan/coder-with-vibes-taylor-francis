# Tutorial: Build a Document Chat Tool (Basic RAG)

**Goal:** a command-line tool that answers questions about your own documents, PDFs, text files, whatever you point it at, grounded in what those documents actually say rather than whatever the model happens to remember or guess.

**Definition of done:** you can run `python docchat.py ingest ./my-docs/` to index a folder of at least three real documents, then `python docchat.py ask "some question"` and get an answer that's actually traceable to a specific chunk of a specific document, not a fluent-sounding guess. You've also tested it with a question the documents genuinely don't answer, and it says so instead of inventing something.

This is a step up from the chatbot tutorial in this directory: it introduces chunking, embeddings, and a local vector store, the actual mechanics behind retrieval-augmented generation rather than the phrase alone. It maps onto the context-window and token-economics material in Chapter 16 and the hallucination discussion in Chapter 8.

## Requirements

The realistic client here is someone sitting on a folder of real documents, a contractor's own project specs, a small firm's policy manual, a consultant's stack of client reports, who wants to ask plain-language questions and get answers grounded in what those documents actually say, with a source they can go check. The two capabilities that actually matter: an answer has to be traceable to a specific chunk of a specific file, and a question the documents genuinely don't cover has to get an honest "I don't know" instead of a fluent, invented answer. Everything else, a nicer interface, multi-user access, is secondary to getting those two things right first.

## Stack

Local `sentence-transformers` for embeddings and ChromaDB, persisted to disk, for the vector store. I'm choosing local over a hosted vector database like Pinecone specifically because this tool has one user and a handful of documents, and standing up a cloud account, an API key, and a network dependency for that scale is solving a problem you don't have yet. The trade-off is real, though, and worth naming honestly: a local ChromaDB directory doesn't handle concurrent multi-user writes well and doesn't scale cleanly past a few hundred thousand chunks. The moment you actually need either of those, reach for the "Full RAG System" tutorial in this same directory, which walks the production-grade version of this exact pipeline with hybrid search and reranking. `pypdf` handles text extraction because it's pure Python with no external binary dependency, good enough for text-based PDFs; a scanned, image-only PDF needs OCR first, which this tutorial doesn't cover, flagged rather than silently mishandled.

## Architecture

Two independent pipelines sharing one ChromaDB collection. Ingestion: read a file, chunk it with overlap, embed each chunk, store the vector plus the original text plus the source filename. Retrieval: embed the incoming question with the same model, pull the most similar stored chunks, hand only those chunks to Claude as context, and instruct it explicitly to answer only from what's provided. The two pipelines never talk to each other directly; ChromaDB's persisted directory is the only thing connecting them, which is exactly what lets you `ingest` once and `ask` many times without re-processing anything.

## Stage 1: get the documents into chunks

You cannot hand an entire folder of PDFs to a model and expect a clean, targeted answer, that's what Chapter 16's context-window discussion is about: more text in the prompt is not free, and stuffing everything in degrades focus long before it hits a hard token limit. The fix is chunking: breaking each document into smaller, overlapping pieces you can search over individually.

```
Persona: You are a Python developer experienced with document
processing and text extraction.

Context: I'm building docchat.py, a command-line RAG tool. The first
piece is ingestion: reading PDFs and text files from a folder and
splitting them into overlapping chunks for later embedding.

Instruction: Write an ingest function that takes a folder path, extracts text
from every .pdf and .txt file in it (use pypdf or similar for PDFs),
and splits each document's text into chunks of roughly 500 tokens with
about 50 tokens of overlap between consecutive chunks. Each chunk
should keep a reference to its source filename.

Format: A function in docchat.py, plus a requirements.txt covering the
PDF library and a tokenizer for the chunk-size counting.
```

**Practical task:** before moving on, print out five chunks from a real document and read them. Bad chunking, splitting mid-sentence with no overlap, is invisible in code and obvious the moment you actually look at the output. This is the same "read what your agent produced instead of trusting the summary" habit the book argues for everywhere else.

## Stage 2: embed the chunks and store them

An embedding turns a chunk of text into a vector, a list of numbers positioned so that texts with similar meaning end up near each other in that space. That's what makes semantic search possible: you're not matching keywords, you're matching meaning.

```
Persona: You are a Python developer building a local, no-cloud-database
RAG pipeline.

Context: docchat.py can already chunk documents (see the ingest
function). Here is that code: [paste it]. Now each chunk needs to be
embedded and stored so it can be searched later.

Instruction: Add an embedding step using a local sentence-transformers model
(all-MiniLM-L6-v2 is a good default, small and fast) and store the
resulting vectors, chunk text, and source filename in a local ChromaDB
collection persisted to disk.

Format: Extend docchat.py with an embed_and_store function, called
after ingestion. Add chromadb and sentence-transformers to
requirements.txt.
```

Run `python docchat.py ingest ./my-docs/` against a real folder. Confirm a persistent ChromaDB directory actually gets created on disk, this is the piece that lets `ask` run later without re-ingesting every time.

## Stage 3: retrieve, then answer, in that order

This is the part that actually makes it RAG instead of a chatbot with extra steps: a question triggers a similarity search over the stored chunks first, and only the top few results get handed to the model as context for the final answer.

```
Persona: You are a Python developer implementing the retrieval and
generation halves of a RAG pipeline.

Context: docchat.py can ingest and embed documents into ChromaDB. Here
is that code: [paste it]. Now I need the ask command: take a question,
retrieve the most relevant chunks, and generate an answer grounded in
them.

Instruction: Implement an ask function that embeds the incoming question,
retrieves the top 4 most similar chunks from ChromaDB, builds a prompt
that includes those chunks as context and instructs the model to
answer only from the provided context and say so explicitly if the
context doesn't contain the answer, then prints the model's response
along with which source files it drew from.

Format: An ask function in docchat.py, wired to a CLI ask subcommand.

Examples: The prompt sent to the model should look roughly like:
"Context:\n[chunk 1]\n[chunk 2]\n...\n\nQuestion: {question}\n\nAnswer
only using the context above. If the context doesn't contain the
answer, say so directly instead of guessing."
```

## Stage 4: test the failure mode on purpose

The entire point of RAG is reducing hallucination by grounding answers in real retrieved text, so the one test that actually matters is asking something your documents don't cover. Chapter 8 treats an ungrounded, confident-sounding wrong answer as the specific failure mode worth designing against, not an edge case to shrug off.

Ask a question with no relation to any document in your folder. If the tool answers instead of saying it can't find the answer, that's the bug to fix, tighten the prompt instruction from Stage 3, or add a relevance-score threshold on the retrieved chunks so weak matches get dropped before they ever reach the model.

## What verified actually looks like

Ingest at least three real documents you didn't write for this exercise, ask a question with a genuine, findable answer and confirm the tool names the right source file, then ask an out-of-scope question and confirm it declines instead of confabulating. All three have to hold before this one counts as done, a tool that only gets the easy case right isn't grounded, it's just lucky.
