# Tutorial: Build a Marketing Copy Generator

I've watched a lot of small businesses try to solve "we need more marketing copy" by pasting a product name into a chatbot and hoping. It works, sort of, for one email. It falls apart the moment you need fifty product descriptions that all sound like they came from the same brand, because a fresh chat window has no memory of what your brand actually sounds like, and every session reinvents its voice from scratch. This tutorial builds the fix: a tool that reads your brand's voice once, from a file, and then generates copy against that same fixed voice every single time, the same discipline Chapter 12 taught you for code, aimed at product descriptions and ad copy instead.

## Requirements

Picture the actual client: a small e-commerce store owner with eighty products and no in-house copywriter, who needs consistent, on-brand copy across a storefront, ads, and email, and can't afford an agency retainer for it. The tool needs to:

- Generate on-brand copy for four concrete formats: a product description, an ad headline (with a strict character limit), an email subject line plus body, and a social caption.
- Load a brand voice once, from a single config file, not restate it in every prompt by hand.
- Produce multiple genuinely distinct variants per request, not five reworded copies of the same sentence, so the client actually has something to A/B test.
- Flag copy that drifts from the configured brand voice (too formal when the brand is casual, or vice versa) before it ever reaches the client.
- Never invent a product claim, a price, a discount percentage, or a specification the input brief didn't actually state. A generated ad claiming "50% off" when no discount exists is a legal problem, not a copywriting one.

## Stack

Python, and a text LLM API (Claude or GPT-4-class), which is the right call here over a smaller, cheaper model: brand-voice consistency and copywriting quality are exactly the kind of nuanced, subjective judgment where a frontier model's stronger instruction-following earns its cost, and marketing copy runs infrequently enough per client that the price difference barely matters. I'd reach against a specialized "AI copywriting" SaaS product (Jasper, Copy.ai) here only if you needed a polished UI for non-technical marketers to self-serve; if you're the one building and running this for clients, the API-plus-your-own-scaffolding version costs a fraction as much per generation and you own the brand-voice logic outright instead of renting it back from a vendor.

For the brand voice itself: a plain YAML file, not a database, not a settings UI. It's read once per run, it's easy for a non-technical client to review and edit in a text editor, and it's the same "identity file loaded once, referenced everywhere" pattern Appendix E already walked you through for a personal writing voice.

## Architecture

A `brand_voice.yaml` file (tone, forbidden words, reading-level target, real example sentences in the brand's actual voice) gets loaded once at startup. A format-specific prompt template (one per output format) gets combined with the brand voice and the specific product brief at request time. The model generates N variants in a single call rather than N separate calls, so the model can see its own earlier variants and is naturally pushed toward genuine difference rather than N independent attempts that happen to converge on the same phrasing. A lightweight deterministic check (not another LLM call) flags variants that violate a hard constraint, an ad headline over its character limit, a forbidden word from the brand voice file appearing anywhere in the output, before anything reaches the client.

## Stage 1: the brand voice file and loader

```
Persona: You are a Python developer building a small CLI tool for
generating on-brand marketing copy.

Context: I'm building copygen.py. The first piece is a brand voice
file, brand_voice.yaml, holding: brand_name, tone (a short phrase,
e.g. "warm, direct, a little funny, never corporate"), forbidden_words
(a list, e.g. ["synergy", "revolutionary", "game-changing"]),
reading_level (a target grade level, e.g. 7), and example_sentences (2-3
real sentences written in the brand's actual voice, used to anchor the
model rather than describe the voice abstractly).

Instruction: Write a load_brand_voice function that reads and validates this
YAML file (fail loudly with a specific missing-field error, not a
generic KeyError, if a required field is absent), and a starter
brand_voice.yaml with realistic example values.

Format: One file, copygen.py, one starter brand_voice.yaml, and a
requirements.txt (pyyaml at minimum).
```

## Stage 2: the first format, product descriptions

```
Persona: A specific brand's in-house copywriter who has fully
internalized this brand's voice, not a generic marketing assistant.

Context: Brand voice: [insert the loaded YAML content]. Product brief:
"[name, key features as bullet points, target customer, one sentence
on what makes it different]." Only use facts stated in this brief.
Never invent a price, a discount, a certification, or a claim the
brief doesn't state.

Instruction: Write 5 genuinely distinct product description variants, 40-60
words each, in the specified brand voice. Vary the actual angle
between variants (one leads with the core benefit, one leads with the
target customer's specific problem, one leads with a concrete detail),
not just the wording of the same angle five times.

Format: A numbered list of 5 variants, each on its own line, no
preamble.
```

Wire this into `copygen.py` as `generate_product_description(brief, brand_voice, n=5)`. Run it against a real product from a real small business (yours, or one you know) before moving on, and read the five variants out loud. If two of them are barely distinguishable, that's the model defaulting to safe rephrasing instead of genuinely different angles, tighten the "vary the actual angle" instruction rather than just asking for more variants.

## Stage 3: the other three formats

```
Context: copygen.py already generates product descriptions. Here is
that code: [paste it]. I need three more format-specific generator
functions using the same brand-voice-loading pattern.

Instruction: Add generate_ad_headline (max 30 characters, 5 variants, no
punctation-heavy clickbait), generate_email (subject line under 50
characters plus a 3-4 sentence body, 3 variants), and
generate_social_caption (1-2 sentences plus up to 3 relevant hashtags,
5 variants). Each function takes the same brief and brand_voice inputs
as generate_product_description.

Format: Extend copygen.py with the three new functions and matching
CLI subcommands (copygen.py product/ad/email/social).
```

## Stage 4: catch drift and hard-constraint violations before the client sees them

This is the step a lot of "AI marketing tool" demos skip, and it's the one that actually matters for a client relationship: nothing here should reach a client's inbox without a deterministic check first, because an LLM asked to respect a 30-character limit will occasionally hand you 34 characters anyway.

```
Context: copygen.py generates variants across four formats. Here is
that code: [paste it]. I want a deterministic post-generation check,
not another LLM call, since this needs to be fast and reliable, not
another opportunity for the model to be wrong about its own output.

Instruction: Write a validate_variant function: for ad headlines, reject
anything over the character limit; for every format, reject any
variant containing a word from brand_voice's forbidden_words list
(case-insensitive); flag (don't reject, just flag) any variant whose
Flesch-Kincaid grade level, computed with the textstat library, is
more than 2 grades away from the brand voice's target reading_level.

Format: Extend copygen.py so every generator function runs its output
through validate_variant before returning, and failed/flagged variants
are shown separately from clean ones, never silently dropped.
```

## What verified actually looks like

Run all four formats against one real product brief and confirm every variant is genuinely distinct, not five rewordings. Deliberately set a brand voice with a short forbidden-words list, generate copy, and confirm the validator actually catches a violation when you plant one in a test brief's example sentences. Deliberately give it a thin brief, a product name and nothing else, and confirm it doesn't invent a price or a claim to fill the gap; if it does, that's the actual failure mode this tool exists to prevent, not a minor rough edge.
