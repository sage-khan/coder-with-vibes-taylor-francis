# Tutorial: Build a Video Transcript Search Engine

A content creator I know has a few hundred hours of back-catalog video and could not tell you, without watching all of it again, which episode they made a specific point in. That's the actual problem this tutorial solves: not "transcribe a video," which is a solved, one-line problem now, but "let someone search across an entire video library by meaning and land on the exact timestamp," which is a genuinely different, harder job. This tutorial reuses the RAG pattern from `tutorial-document-chat-rag.md` in this same directory almost directly, the one real difference is that every chunk here carries a timestamp range instead of a page number, and that difference changes what "a good answer" actually looks like.

## Requirements

The realistic client is a podcaster, course creator, or media archive with a video or audio library and no way to search inside it. The tool needs to:

- Transcribe audio or video with word-level (or at least sentence-level) timestamps, not just a flat block of text.
- Chunk the transcript for semantic search while preserving each chunk's actual timestamp range, so a search result can link straight to the exact moment.
- Answer a natural-language question by finding the relevant moment(s) across the entire library, not just one video, and cite which video and timestamp the answer came from.
- Handle multiple videos as one searchable library, not one at a time.
- Never present a paraphrased answer as if it were a direct quote, distinguish the two clearly in the output.

## Stack

OpenAI's Whisper for transcription, specifically because it returns real word- and segment-level timestamps alongside the text, not just a transcript string, which is the one feature this whole tool depends on; a plain text-only transcription API without timestamps would make the "jump to this exact moment" feature impossible. For chunking and search, the same vector-store pattern as the document-chat tutorial (Chroma or pgvector, an embedding model, a text LLM for the final answer), the only real addition is carrying `start_time` and `end_time` metadata through every chunk instead of a page number. For genuinely long libraries, run transcription as a background batch job, not inline with a user's search request, transcription is slow relative to a search query and the two should never share a request cycle.

## Architecture

A `transcribe` step runs Whisper against each video/audio file once, producing timestamped segments. A `chunk_transcript` step groups consecutive segments into semantically coherent chunks (roughly 30-60 seconds of speech each, adjustable), each chunk keeping its actual start and end timestamp. Chunks get embedded and written to the vector store alongside video ID and timestamp metadata, the identical pattern as the document tutorial, timestamps standing in for page numbers. A query embeds and retrieves the closest chunks across the whole library, and the final answer is built only from those retrieved chunks, with the source video and exact timestamp cited for every claim.

## Stage 1: transcription with real timestamps

```
Persona: You are a Python developer building a video/audio
transcription pipeline.

Context: I'm building vidsearch.py. The first piece is transcribing an
audio or video file (extract audio first if it's video, using ffmpeg)
with Whisper, keeping segment-level timestamps, not just the flat
transcript text.

Instruction: Write a transcribe(file_path) function that extracts audio if
needed, runs it through the Whisper API, and returns a list of
segments, each with start_time, end_time, and text.

Format: One file, vidsearch.py, plus a requirements.txt (openai,
ffmpeg-python).
```

Run it against a real 10-15 minute video or podcast episode first. Spot-check three or four timestamps by actually scrubbing to that point in the source file and confirming the transcript text matches what's said there.

## Stage 2: timestamp-preserving chunking

```
Context: vidsearch.py can already transcribe a file into timestamped
segments. Here is that code: [paste it].

Instruction: Write a chunk_transcript(segments) function that groups
consecutive segments into chunks of roughly 30-60 seconds of speech
each (don't split mid-sentence where avoidable), and returns each
chunk with its combined text plus the actual start_time of its first
segment and end_time of its last.

Format: Extend vidsearch.py with the new function.
```

## Stage 3: embed and index across the whole library

```
Context: vidsearch.py can transcribe and chunk one file. Here is that
code: [paste it]. I need to process a folder of video/audio files and
index every chunk, from every file, into one shared Chroma collection,
with metadata for video_id (filename), start_time, and end_time on
every chunk.

Instruction: Write index_library(folder_path) that processes every file in
the folder through transcribe and chunk_transcript, embeds each chunk,
and writes it to the shared vector store with its full metadata.

Format: Extend vidsearch.py with index_library and a CLI entry point:
python vidsearch.py index ./videos/.
```

## Stage 4: search with citations

```
Persona: A research assistant answering a question using only
retrieved video transcript excerpts, always citing exactly where each
piece of information came from.

Context: Query: "[user's question]". Retrieved transcript chunks,
each with its source video and timestamp: [retrieved chunks with
metadata].

Instruction: Answer the question using only the retrieved chunks. For every
claim in your answer, cite the specific video filename and timestamp
range it came from. If the retrieved chunks don't actually answer the
question, say so explicitly rather than answering from general
knowledge.

Format: The answer, followed by a "Sources" list: video name,
timestamp range, and a short quoted excerpt for each chunk actually
used.
```

Wire this into `vidsearch.py` as `search(query, k=5)`, retrieving the top chunks and generating the cited answer. Return the raw timestamp data alongside the answer too, so a UI layer can turn each citation into an actual clickable "jump to this moment" link.

## What verified actually looks like

Index a real multi-video library (at least three or four files) and ask a question you know the answer to, spanning content from more than one video, and confirm the answer correctly cites the right video and a timestamp you can scrub to and actually hear the cited point being made. Ask a question the library genuinely doesn't cover and confirm it says so rather than answering from the model's general knowledge. Confirm every timestamp in a citation is accurate to within a few seconds of where the claim is actually made, not just plausible-looking.
