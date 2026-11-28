# Tutorial: Build an AI Chatbot

**Goal:** a terminal chatbot that holds a real multi-turn conversation, remembers what was said earlier in the session, and doesn't fall over the first time the API call fails.

**Definition of done:** you can run `python chatbot.py`, have a back-and-forth conversation of at least five exchanges where the bot correctly refers back to something you said three turns earlier, exit cleanly with `Ctrl+C` or a typed `exit`, and the whole thing survives one deliberately-triggered network failure without crashing.

This is the shortest of the tutorials in this directory and the right one to start with if you've never directed an agent through a build from a completely empty folder. Everything here maps onto Part I and Part II: the CLI mechanics from Chapter 3, the API call itself from Chapter 13, and the prompting discipline from Chapter 15 and Appendix A.

## Requirements

Picture the actual client here: someone who wants a quick internal tool, a support bot for their own team, a persona-driven assistant they can test ideas against, before they commit budget to a full platform like Intercom or a custom web app. What they need, concretely: a conversation that remembers what was said earlier in the same session, a program that doesn't crash the moment their Wi-Fi hiccups, and a clean way to exit. Nothing here needs a database, a web server, or a login system yet. That's deliberate. A five-minute terminal prototype that actually holds a coherent conversation is worth more to a client deciding whether to invest further than a half-built web app that doesn't.

## Stack

One dependency, the Anthropic Python SDK, talking to Claude's Messages API. I'm picking that specifically over rolling your own HTTP calls with `requests` because the SDK already handles retries, streaming, and request formatting correctly, the kind of plumbing that's easy to get subtly wrong by hand and not worth reinventing for a tutorial-scale tool. If your provider of choice is OpenAI instead, the shape barely changes: the Chat Completions API uses the same fundamental idea, a growing list of role-tagged messages sent back on every call, so everything you build in this tutorial transfers with mostly a find-and-replace on the client library. No web framework, no database. State lives in a plain Python list in memory for now, which is exactly enough for a single-session terminal tool and nothing more than that.

## Architecture

One process, one loop: read a line from stdin, append it to a growing message list, send the whole list to the API, print the response, append that too, repeat. No persistence between runs yet, no concurrency, no separate storage layer. That simplicity is the point. Everything added in Stages 2 through 4 below extends this same loop instead of replacing it.

## Stage 1: scaffold the project

Start a new directory, a virtual environment, and one dependency: the Anthropic Python SDK (or your provider's equivalent). Don't hand this to your agent as "build me a chatbot" and walk away. Give it the shape of what you want first.

```
Persona: You are a senior Python developer who writes small, readable
command-line tools.

Context: I'm starting a new project called chatbot.py. It will be a
terminal-based chatbot using the Anthropic API. I have a virtual
environment active and the anthropic package installed.

Instruction: Scaffold chatbot.py with a main loop that reads a line from
stdin, sends it to the API, and prints the response. Don't implement
conversation memory yet, just a single-turn request/response loop with
a clean exit on typing "exit" or pressing Ctrl+C.

Format: One file, chatbot.py. Include a requirements.txt listing the
single dependency.
```

Run it. Confirm you get a real single-turn response before adding anything else. This is the same "get the smallest possible thing working before layering on complexity" discipline Chapter 15 argues for, and skipping it is how you end up debugging three new features at once instead of one.

**Practical task:** before moving to Stage 2, break it on purpose. Kill your Wi-Fi and send a message. Watch what actually happens, a raw stack trace, most likely. You'll fix that in Stage 3, but seeing the real failure first means you'll recognize whether your fix actually worked later, instead of just trusting that it did.

## Stage 2: add real conversation memory

A single-turn loop isn't a chatbot, it's a slower version of curl. The bot needs to remember the conversation, which means building the message history list the API expects and passing the whole thing back on every call, not just the latest line.

```
Persona: You are a senior Python developer who understands the
Anthropic Messages API's conversation format.

Context: chatbot.py currently sends one message and gets one response,
with no memory between turns. Here is the current file: [paste
chatbot.py].

Instruction: Add conversation memory. Maintain a list of message dicts
(role: user/assistant, content: text) across turns, append each new
user message and each assistant response to it, and send the full
history on every API call so the model has context from earlier in
the conversation.

Format: Modify chatbot.py in place. Keep the message list as a plain
Python list, no external state store yet.

Examples: After two exchanges, the list should look like:
[{"role": "user", "content": "My name is Dan"},
 {"role": "assistant", "content": "Nice to meet you, Dan."},
 {"role": "user", "content": "What's my name?"}]
```

**Verify it here, not later.** Have a conversation where turn four depends on something you said in turn one ("Remember the number I gave you earlier? Multiply it by three.") If the bot gets it right, memory works. If it doesn't, don't move on, the rest of this tutorial assumes it does.

## Stage 3: handle failure like it's going to happen, because it will

Every real chatbot eventually hits a rate limit, a timeout, or a dropped connection. Chapter 8's whole argument is that the difference between a toy and something you'd actually ship is exactly this kind of handling, the part that isn't visible until something goes wrong.

```
Persona: You are a senior Python developer focused on production
reliability, not just happy-path behavior.

Context: chatbot.py works correctly for a normal conversation but has
no error handling. Here is the current file: [paste chatbot.py].

Instruction: Add error handling around the API call: catch connection errors
and timeouts specifically (not a bare except), print a readable
message to the user instead of a stack trace, and let them try again
or exit cleanly rather than crashing the whole program.

Format: Modify chatbot.py in place. Don't add a retry loop yet, just
make failure visible and survivable.
```

Redo the Wi-Fi test from Stage 1. This time you should see a message you wrote, not a stack trace Python wrote for you.

## Stage 4 (stretch): a system prompt with an actual persona

Everything so far has used the model's default behavior. A system prompt is where you actually shape it, the same Persona-setting move from Appendix A, applied to the bot itself instead of to a one-off prompt.

```
Instruction: Add a system prompt to chatbot.py that gives the assistant a
specific, consistent persona (your choice, keep it genuinely useful,
not a novelty voice) and confirm the persona holds across at least
five turns without the model drifting back to a generic assistant
tone.
```

## What verified actually looks like

Run through the full definition of done from the top of this tutorial in one sitting: five-plus turns, a callback to an early turn that only works if memory is intact, a clean exit both ways, and one deliberately broken network call that produces a message instead of a crash. If any one of those fails, that's the specific thing to hand back to your agent, not "it's broken," the same way Chapter 15 argues a vague bug report gets you a vague fix.
