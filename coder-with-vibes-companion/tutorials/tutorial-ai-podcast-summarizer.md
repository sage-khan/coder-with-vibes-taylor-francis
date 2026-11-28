# Tutorial: Build an AI Podcast Summarizer

A podcast producer I know pays a virtual assistant a few hours a week just to listen back to each episode and write the shownotes, chapter markers, and a pull-quote list for social. That's a real, recurring cost for something that's actually well within reach of an automated pipeline now, as long as the pipeline does the one thing a lot of "AI podcast tool" demos skip: knowing who's talking, not just what was said.

## Requirements

The realistic client is an independent podcast producer handling shownotes for their own or a client's show, currently doing it by hand or paying someone else to. The tool needs to:

- Transcribe an episode, if a transcript doesn't already exist, and identify which speaker said what, not just produce one undifferentiated block of text.
- Generate a concise episode summary suitable for a podcast directory description.
- Generate chapter markers with real timestamps, for platforms that support them.
- Pull out a short list of genuinely quotable moments, actual verbatim lines, not paraphrased summaries dressed up as quotes.
- Extract any guest name and a one-line bio if the guest introduces themselves during the episode, flagged as unverified if it can't confirm it from the audio itself.

## Stack

For transcription with built-in speaker separation and chapter detection, AssemblyAI is the right call over rolling your own Whisper-plus-diarization pipeline, AssemblyAI's API includes speaker diarization and an auto-chapters feature as first-class outputs, which is exactly the two hardest pieces of this job, and building that yourself means running Whisper plus a separate diarization library like pyannote.audio and stitching the two outputs together by hand, real, but more moving parts than a solo producer needs to own for this specific job. If you're already deep into a Whisper-based pipeline for other reasons (like the video-transcript-search tutorial in this same directory), rolling your own is a reasonable alternative, just budget for the extra integration work diarization actually takes. An LLM handles the summarization, chapter-title writing, and quote-selection on top of the structured transcript AssemblyAI returns.

## Architecture

An `ingest` step sends the audio file to AssemblyAI and polls until transcription, diarization, and auto-chapter detection all complete, returning a structured transcript: per-speaker segments with timestamps, plus suggested chapter boundaries. The LLM never sees raw audio, only this already-structured, already-timestamped transcript. Separate prompts handle the summary, the chapter titles (AssemblyAI detects *where* chapters break, the LLM writes what to actually call each one), and quote extraction, each one working from the same structured transcript so nothing has to be re-transcribed per feature.

## Stage 1: ingest and structured transcript

```
Persona: You are a Python developer building a podcast processing
pipeline.

Context: I'm building podsum.py. The first piece is sending an audio
file to the AssemblyAI API with speaker diarization and auto-chapters
enabled, and polling until the job completes.

Instruction: Write an ingest(audio_path) function that uploads the file,
requests transcription with speaker_labels and auto_chapters both
enabled, polls for completion, and returns the structured result:
per-speaker timestamped segments, and the suggested chapter
boundaries with their timestamps.

Format: One file, podsum.py, plus a requirements.txt (assemblyai).
```

Run this against a real episode first. Read through the per-speaker segments and confirm the diarization is actually distinguishing hosts from guests correctly, it occasionally merges two speakers together on crosstalk-heavy sections, worth knowing that limitation going in rather than discovering it on a client deliverable.

## Stage 2: the summary

```
Persona: A podcast editor writing a directory-ready episode
description, accurate and enticing, never inventing a topic the
episode didn't actually cover.

Context: Full episode transcript with speaker labels: [transcript].

Instruction: Write a 2-3 sentence episode summary suitable for a podcast
directory listing, covering the actual topics discussed and, if
identifiable from the transcript, the guest's name and role.

Format: Plain text, no preamble, ready to paste into a directory
listing field.
```

## Stage 3: chapter titles and quotable moments

```
Context: Here are the chapter boundary timestamps AssemblyAI detected:
[chapter boundaries]. Here is the full transcript with those
timestamps: [transcript].

Instruction: For each detected chapter boundary, write a short, specific
chapter title (not "Chapter 3", an actual description of what's
discussed in that segment). Separately, identify 3-5 genuinely
quotable moments, verbatim lines exactly as spoken, not paraphrased,
each with its speaker and timestamp.

Format: JSON: {"chapters": [{"timestamp": "", "title": ""}], "quotes":
[{"timestamp": "", "speaker": "", "text": ""}]}
```

Wire Stages 2 and 3 into `podsum.py` as `summarize(transcript)` and `extract_highlights(transcript, chapters)`. Read the extracted quotes against the actual transcript and confirm they're verbatim, a paraphrased line presented as a quote is a real accuracy problem the moment it's published under someone's name.

## Stage 4: guest identification, honestly uncertain when it should be

```
Context: Here is the transcript's opening few minutes, where a guest
is most likely introduced: [opening segment].

Instruction: If a guest introduces themselves or is introduced by the host
with a name and role/title, extract that as guest_name and
guest_bio. If the transcript doesn't clearly establish this
(ambiguous, or no guest present), set both fields to null rather than
guessing from context clues.

Format: JSON: {"guest_name": null, "guest_bio": null}
```

## What verified actually looks like

Run the full pipeline against a real episode and manually check every extracted quote against the actual transcript, they should match verbatim. Confirm the chapter timestamps, when you scrub to them in the actual audio, land at genuine topic transitions rather than mid-thought. Run it against an episode with no guest (a solo host episode) and confirm guest_name comes back null instead of the model inventing a plausible-sounding guest from nothing.
