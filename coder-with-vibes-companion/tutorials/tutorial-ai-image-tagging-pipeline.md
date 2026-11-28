# Tutorial: Build an AI Image Tagging Pipeline

I've worked with a stock-photo library and an e-commerce catalog that both had the identical problem: tens of thousands of images, almost none of them tagged with anything more useful than the original filename, and a search box that was consequently useless. This tutorial builds the fix, a pipeline that processes a batch of images once and produces two genuinely different, complementary things: descriptive tags a human can read, and a similarity embedding a computer can search against. Conflating those two jobs into one model call is the most common mistake in a homegrown version of this tool, and it's worth understanding why before you build it.

## Requirements

The realistic client is a small e-commerce store or a stock-photo library with an existing image archive and no metadata worth searching on. The pipeline needs to:

- Process a batch of images (a folder, or an existing catalog export) without a human touching each one individually.
- Generate a genuinely descriptive caption per image, not a bag of disconnected keywords.
- Generate a fixed set of structured, filterable tags (subject, dominant colors, setting, style) usable in faceted search UI.
- Support "find images similar to this one" search, not just keyword search, a shopper searching for a red dress wants visually similar results even if the exact word "red" was never in the caption.
- Flag anything that looks like it needs a human review before publishing (a face in a stock photo needing a model release, content that looks like it might need a content-moderation check), rather than silently tagging and publishing everything.

## Stack

Two different models doing two different jobs, not one model asked to do both. For the caption and structured tags, a multimodal LLM (Claude or GPT-4-class vision) is the right call, generating natural, accurate descriptive language is exactly what these models are strong at. For the similarity-search embedding, CLIP (OpenAI's open-weight image-text embedding model, run locally or through a hosted endpoint) is the right call instead of asking the multimodal LLM to somehow produce a comparable vector, CLIP was purpose-built to put images and text into the same embedding space so "similar image" and "text search that matches an image" both become a plain vector-distance lookup, and it's dramatically cheaper to run at catalog scale than a full LLM call per image. Store the embeddings in the same kind of vector store the RAG tutorial in this directory already covers (pgvector or Chroma), the pattern is identical, just embedding images instead of text chunks.

## Architecture

A batch runner iterates the image folder. For each image, two independent calls happen: a CLIP embedding (fast, cheap, no natural language involved) gets written straight to the vector store, and a multimodal LLM call produces the caption and structured tags, written to a regular metadata table (or JSON store) keyed by image ID. A lightweight moderation flag step runs on the LLM's own output, if it mentions a recognizable face or anything sensitive, the image gets marked for human review instead of auto-publishing. Search happens two ways against the same data: a text query embeds through CLIP's text encoder and does a vector search for similar images, and a keyword query does a normal filter against the structured tags.

## Stage 1: the CLIP embedding step

```
Persona: You are a Python developer building an image processing
pipeline.

Context: I'm building imagetag.py. The first piece is generating a
CLIP embedding for a batch of images using the sentence-transformers
library's CLIP model (clip-ViT-B-32 is a reasonable default,
lightweight enough to run on CPU for a batch job).

Instruction: Write an embed_images(image_paths: list[str]) function that
loads each image, generates its CLIP embedding, and returns a dict of
image_path to embedding vector. Process in batches of 32 to keep
memory use reasonable on a modest machine.

Format: One file, imagetag.py, plus a requirements.txt
(sentence-transformers, pillow).
```

Run this against ten real images and confirm the embeddings actually cluster sensibly, two photos of similar products should have a smaller cosine distance between their vectors than two photos of unrelated products. Check this with a quick cosine-similarity print before trusting the rest of the pipeline.

## Stage 2: the caption and structured tags

```
Persona: A product photographer's assistant writing accurate,
specific image descriptions, not a generic image-recognition label
list.

Context: I'm tagging product images for an e-commerce catalog.

Instruction: For the following image, produce: a one-sentence natural
description (what's actually shown, not a marketing pitch), a subject
tag (the primary object or scene), up to 3 dominant color tags, a
setting tag (studio, outdoor, lifestyle, flat-lay), and a style tag
(minimalist, bold, vintage, modern). If the image contains a
recognizable human face, note that explicitly as a separate flag.

Format: JSON: {"caption": "", "subject": "", "colors": [], "setting":
"", "style": "", "contains_face": false}
```

Wire this into `imagetag.py` as `tag_image(image_path)`, calling the vision API with the actual image bytes. Run it against a real batch and read the captions yourself, a caption that's technically accurate but useless ("an image of an object") means the prompt needs to ask for more specificity, not that the model failed.

## Stage 3: the batch runner and moderation flag

```
Context: imagetag.py has embed_images and tag_image. Here is that
code: [paste it]. I need a batch runner that processes an entire image
folder, writes CLIP embeddings to a vector store (Chroma is fine to
start), writes captions and tags to a JSON metadata file keyed by
image filename, and separates anything with contains_face: true into a
"needs review" list instead of the main published set.

Instruction: Write process_batch(folder_path) tying all three pieces
together, with a progress indicator since this can take a while over a
large catalog.

Format: Extend imagetag.py with process_batch and a CLI entry point:
python imagetag.py process ./images/.
```

## Stage 4: search, both ways

```
Context: imagetag.py has processed a batch into a Chroma vector store
plus a tags JSON file. Here is that code: [paste it].

Instruction: Write two search functions: search_similar(image_path, k=5)
which embeds a query image and returns the k nearest images in the
vector store; and search_by_tags(subject=None, color=None,
setting=None) which filters the tags JSON directly, no embedding
involved, a plain structured filter.

Format: Extend imagetag.py with both functions and matching CLI
subcommands.
```

## What verified actually looks like

Process a real batch of at least fifty images and manually check twenty of the resulting captions against the actual images, they should be genuinely accurate, not just plausible-sounding. Run `search_similar` with a query image and confirm the top results are actually visually related, not just topically adjacent. Deliberately include one image with a recognizable face in the test batch and confirm it lands in the needs-review list rather than the published set.
