# Tutorial: Build a Voice AI Assistant

**Goal:** a working speech-in, speech-out assistant that can hold a real multi-turn conversation, take a message via an actual function call rather than just describing that it would, and stop talking the instant you start talking over it.

**Definition of done:** you can have a real spoken conversation with it that includes at least one interruption (you start talking while it's still responding), and the recording afterward shows the interruption actually cut playback short rather than finishing the sentence, plus one function call (taking a message) that produced a correctly-extracted structured record, not just a transcript mentioning that a message was taken.

## Requirements

The realistic client is a small business, a dentist's office, a repair shop, that wants an after-hours phone line answered instead of going to voicemail: answer basic questions (hours, location, whether they take a specific insurance), and take a message with a callback number when the question is something only a human can actually answer. The two capabilities that make this genuinely usable rather than a novelty are handling interruption naturally, a caller who starts talking while the assistant is still mid-sentence shouldn't have to wait it out, and reliably converting "I'd like someone to call me back" into an actual structured message record, not a vague mention buried in a transcript nobody reads.

## Stack

There are two real architectures here, and the honest tradeoff is worth stating plainly before picking one. A cascaded pipeline, speech-to-text, then a text LLM turn, then text-to-speech, three separate, swappable components, is simpler to build, debug, and reason about, because you can inspect the transcript at every stage. A native realtime speech-to-speech API skips the intermediate text entirely and handles interruption and latency far better, because it's built as one system instead of three chained network calls, but it's a bigger black box and locks you into whichever provider built it.

This tutorial builds the cascaded pipeline, on purpose, because the point of a tutorial is understanding the actual mechanics, not just calling one API and trusting it. Concretely: OpenAI's Whisper (or a local `faster-whisper` if you want to avoid a network round-trip for transcription) for speech-to-text, the Anthropic API for the conversational turn with function calling, and a real TTS provider (ElevenLabs or a comparable service) for speech-out. For voice activity detection, the signal that tells you the caller has actually stopped talking (or started talking again mid-response), use `webrtcvad` or Silero VAD, a real, purpose-built component, not a fixed silence timer, which fails badly on anyone who pauses mid-sentence to think. If you ship this to production afterward, the honest next step is evaluating a realtime API specifically for the latency win; building the cascaded version first is what actually teaches you why that latency exists.

## Architecture

An audio input stream feeds a VAD component continuously. When VAD detects the caller has stopped talking, the buffered audio goes to Whisper for transcription, the transcript becomes one turn in a running conversation history sent to the LLM (with two function tools defined, `check_hours` and `take_message`), the LLM's text response goes to TTS, and the resulting audio plays back. The interruption handler runs VAD on the *microphone* input continuously, including while TTS is playing, and if it detects new speech starting, it immediately stops playback and starts a new capture, discarding whatever was left unsaid.

## Stage 1: speech to text, prove the pipeline works before anything else

```
Cast: A Python developer building the first stage of a voice
pipeline, focused purely on getting reliable transcription.

Rules: Use faster-whisper locally rather than a network API for this
stage specifically, so the base transcription loop has no external
latency to reason about yet.

Instruction: Write a script that records from the default microphone until
2 seconds of silence, then transcribes the recording and prints the
text.

Format: One file, voice_assistant.py, plus requirements.txt.
```

Speak a few real test sentences into it, including one with a mid-sentence pause, and confirm the silence-based cutoff isn't triggering on your pause. If it is, this is the first sign a fixed silence timer isn't good enough, which is exactly why Stage 4 replaces it with real VAD.

## Stage 2: the conversational turn, with function calling

```
Situation: voice_assistant.py can transcribe speech to text. Now it
needs to hold an actual conversation and take real action on two
specific requests: checking business hours and taking a message.

Cast: A friendly but efficient front-desk assistant for [a specific
kind of business], who keeps responses short, because this is being
read aloud, not displayed as text.

Rules: Responses must be no more than two sentences unless the
caller explicitly asks for more detail. Never invent business hours,
policies, or information not provided in the system context.

Input: [the transcript from Stage 1, plus running conversation
history]

Product: Either a direct spoken response, or a tool call to
check_hours() or take_message(caller_name, callback_number, message).

Test: Before calling take_message, confirm you actually have a
callback_number, if the caller hasn't given one, ask for it instead
of calling the function with a missing field.
```

Test this stage with typed input first, not voice, so you can iterate on the conversation logic quickly before adding audio's overhead back in.

## Stage 3: text to speech and playback

```
Instruction: Add a speak(text: str) function using [your TTS provider]'s
API, saving the synthesized audio and playing it through the default
output device.

Format: Extend voice_assistant.py so the LLM's spoken responses from
Stage 2 are actually heard, not just printed.
```

Full loop test: speak a question, hear a spoken answer. This is the first point where it feels like an assistant instead of a script.

## Stage 4: real interruption handling

```
Persona: A Python developer replacing a fixed silence timer with real
voice activity detection, and adding the ability to interrupt
playback.

Context: voice_assistant.py currently uses a fixed 2-second silence
cutoff for turn-taking. Here's the current code: [paste it].

Instruction: Replace the fixed timer with webrtcvad-based detection for
turn-taking. Separately, run VAD on the microphone continuously
during TTS playback, and if speech is detected, immediately stop
playback and begin a new capture.

Rules: A false-positive interruption (background noise briefly
triggering VAD) is an acceptable cost. A missed interruption, where
the caller talks over the assistant and it keeps going, is not.

Format: Extend voice_assistant.py. Log every interruption event with
a timestamp so you can verify this behavior afterward, not just trust
that it happened.
```

## What verified actually looks like

Hold a full conversation covering all three paths: a simple factual question (hours), a message-taking flow that ends with a correctly structured `take_message` call including a real callback number, and one deliberate interruption, where you start talking about ten words into the assistant's response. Check the interruption log afterward and confirm playback actually stopped at the moment you started talking, not after the sentence finished. An assistant that transcribes and responds correctly but can't be interrupted isn't actually conversational, it's a phone tree with better production values.
