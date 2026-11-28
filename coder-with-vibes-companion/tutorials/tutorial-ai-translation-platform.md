# Tutorial: Build an AI Translation Platform

A SaaS founder I spoke with had already tried the obvious thing, running their UI strings through a classic machine-translation API, and it broke in a specific, embarrassing way: strings like `"Welcome back, {username}!"` came back with the `{username}` placeholder itself translated, or mangled, because a literal machine-translation engine has no idea that token is code, not language. This tutorial builds the version that actually understands the difference, because that distinction, not raw translation quality, is the real reason to reach for an LLM-based pipeline over a classic translation API in the first place.

## Requirements

The realistic client is a SaaS company localizing their product's UI strings for new markets, currently burned by literal machine translation breaking their placeholder variables and missing product-specific terminology. The tool needs to:

- Translate a batch of UI strings into one or more target languages while leaving code placeholders (`{username}`, `%s`, `{{count}}`) completely untouched, in their original position.
- Respect a glossary of do-not-translate terms, the product's own brand name, specific feature names the company has decided to keep in English across all markets.
- Preserve formatting markup (HTML tags, Markdown) without corrupting it.
- Translate with actual context, not word-by-word substitution, a button labeled "Save" needs a different translation than the verb "save" in "save the whales."
- Flag, rather than silently ship, any translation where a placeholder count doesn't match the original, that's a deterministic, checkable failure, not a matter of translation quality.

## Stack

An LLM for the actual translation work over a classic machine-translation API (Google Translate, DeepL) as the primary engine, specifically because the placeholder-preservation and glossary-adherence requirements are instruction-following problems, not pure translation-quality problems, and that's exactly where an LLM's ability to follow an explicit rule ("never translate the text inside curly braces") beats a translation-only model that has no channel for taking instructions at all. DeepL remains the better choice if you're translating enormous volumes of plain prose with no placeholders or glossary constraints, it's cheaper per word at scale and its raw translation quality for major language pairs is excellent, but that's a different job than this one. The one thing you cannot skip regardless of engine: a deterministic post-translation check, real code, not another LLM call, that counts placeholders in the source and the translation and flags any mismatch.

## Architecture

A glossary file (do-not-translate terms, one per line, with a short note on why) loads once. A `translate_batch` step sends strings to the LLM in batches, with the glossary and explicit placeholder-preservation instructions in every call. A deterministic `validate_translation` step, plain Python regex, runs on every result: extracts all placeholder patterns from both source and translation and confirms they match exactly, extracts all HTML/Markdown tags and confirms the same. Anything that fails validation gets flagged for human review rather than shipped, the same "deterministic check catches what the model's own confidence can't be trusted for" pattern the marketing-copy-generator tutorial in this directory already uses for its character-limit and forbidden-word checks.

## Stage 1: the glossary and placeholder extraction

```
Persona: You are a Python developer building a localization pipeline.

Context: I'm building translate.py. The first piece is a glossary file
(do_not_translate.txt, one term per line) and a function that extracts
every placeholder pattern from a string, curly-brace ({username}),
printf-style (%s), and double-curly (Handlebars-style {{count}})
variants.

Instruction: Write load_glossary() and extract_placeholders(text) (returning
a list of the exact matched patterns, in order). Also write a starter
do_not_translate.txt with a couple of realistic example entries.

Format: One file, translate.py, one starter do_not_translate.txt, and
a requirements.txt.
```

Test `extract_placeholders` against a handful of real strings from the client's actual UI and confirm it catches every placeholder format they actually use before moving on.

## Stage 2: the translation call itself

```
Persona: A professional localization translator working into
[target language], who understands UI context, not a literal
word-for-word translator.

Context: Glossary of terms to leave untranslated, exactly as written:
[glossary]. String to translate: "[source string]". UI context: "[a
short note on where this string appears, e.g. 'a button label' or 'an
error message shown after a failed login']".

Instruction: Translate this string into [target language]. Do not translate
anything inside curly braces, percent-sign placeholders, or any term
from the glossary, leave those exactly as they appear in the source,
in the same position. Preserve any HTML or Markdown markup unchanged.

Format: Just the translated string, no explanation, no quotation
marks around it.
```

Wire this into `translate.py` as `translate_string(text, target_lang, context, glossary)`. Run it against five or six real UI strings, including at least one with a placeholder and one with a glossary term, and read the output directly against the source.

## Stage 3: the deterministic validation gate

```
Context: translate.py can now translate individual strings. Here is
that code: [paste it]. I need a validation step that runs after every
translation, comparing the source and translated string's placeholder
sets, not another LLM call, plain string matching.

Instruction: Write validate_translation(source, translated) that extracts
placeholders from both using extract_placeholders, and returns a pass
result only if the exact same set of placeholders (same patterns,
same count) appears in both. Also confirm any glossary term present in
the source still appears verbatim in the translation.

Format: Extend translate.py. Failed validations get returned with a
specific reason (e.g. "source has 2 placeholders, translation has 1"),
not just a boolean.
```

## Stage 4: batch processing with a review queue

```
Context: translate.py can translate and validate one string. Here is
that code: [paste it]. I need to process a batch of UI strings (a
JSON file: key, source text, context) into one or more target
languages, running validation on every result.

Instruction: Write process_batch(strings_file, target_langs) that translates
every string into every target language, runs validation on each
result, and writes two output files: translations.json (everything
that passed) and needs_review.json (everything that failed
validation, with the specific failure reason attached).

Format: Extend translate.py with process_batch and a CLI entry point.
```

## What verified actually looks like

Run a real batch of at least twenty UI strings, including several with placeholders and at least one glossary term, into two target languages. Confirm every string in `translations.json` actually preserved its placeholders and glossary terms by spot-checking ten of them by eye. Deliberately include one string with a tricky nested placeholder (`{count} {item, plural, one{item} other{items}}}`-style) and confirm it either translates correctly or lands in `needs_review.json`, never ships silently broken.
