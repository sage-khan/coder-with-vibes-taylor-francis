# Tutorial: Build a Hallucination Detection System

A RAG system's whole promise is that its answers are grounded in the documents it retrieved, but retrieval and grounding are two different things, and I've seen plenty of systems retrieve the exactly right document and then have the model confidently state something that document never actually said. This tutorial builds the check that catches that specific gap: not "did we retrieve the right source," but "does the answer we generated actually follow from the source we retrieved," which is a genuinely different, and often skipped, verification step.

## Requirements

The realistic client runs a RAG-backed feature (a document Q&A tool, an internal knowledge assistant) where an ungrounded answer, one that sounds confident but isn't actually supported by the retrieved source, is a real trust problem, not just a quality nitpick. They need:

- Every generated answer checked against the specific source documents that were retrieved for it, for whether the answer's claims are actually supported by that source text.
- A faithfulness score per answer, not just a binary pass/fail, since "mostly grounded with one unsupported detail" is a genuinely different case from "entirely fabricated" and deserves different handling.
- Specific unsupported claims flagged individually, quoted alongside the source text that was searched for support, so a human reviewing a flagged answer can see exactly what's in question rather than re-verifying the whole response from scratch.
- A configurable action on a low-faithfulness score: log and flag for review, or block the response outright and return a fallback message, depending on how high-stakes the specific feature is.

## Stack

RAGAS is a real, open-source evaluation library built specifically for RAG systems, and its faithfulness metric already implements a solid, general-purpose version of exactly this check, decomposing an answer into individual claims and verifying each against the retrieved context. For a team whose domain doesn't need anything more specific than "is this claim generally supported by this text," adopting RAGAS's faithfulness metric directly is the right call and saves real implementation time. This tutorial builds a custom judge instead, because a generic faithfulness check doesn't know your domain's specific facts, a claim can be phrased in a way that's technically unsupported by the exact retrieved passage but is common, verifiable domain knowledge, and a custom judge prompt can be tuned to that distinction in a way a general-purpose library's default prompt isn't.

## Architecture

After an answer is generated, both the answer and the specific source chunks that were retrieved for it are passed to a judge LLM call with a structured prompt: decompose the answer into individual factual claims, and for each claim, state whether the retrieved source text supports it, contradicts it, or doesn't mention it at all. The results aggregate into a faithfulness score (proportion of claims supported) and a list of flagged claims (contradicted or unmentioned), which the application can act on according to its configured policy.

## The build

```
Persona: You are a backend engineer building a post-generation
verification step for a RAG pipeline.

Context: I have a function, generate_answer(query, retrieved_chunks) ->
str, that produces an answer grounded (in theory) in retrieved_chunks,
a list of source text passages. I need to verify the answer actually
is grounded before returning it.

Instruction: Write a check_faithfulness(answer: str, retrieved_chunks:
list[str]) function that sends a judge prompt to an LLM: decompose the
answer into individual factual claims, and for each claim, classify it
as supported, contradicted, or unmentioned relative to the retrieved
chunks, citing the specific chunk text it checked against.

Format: faithfulness_check.py with the function, using SCRIPT-style
prompt structure (a Situation stating what's being verified and why, a
Rules block requiring every claim to cite the specific source text it
was checked against, not just assert a verdict) for the judge prompt
itself, since this is exactly the kind of production, self-verifying
prompt Appendix A's SCRIPT framework is meant for.
```

```
Persona: You are the same engineer, turning the raw judge output into
an actionable score.

Context: check_faithfulness returns a list of per-claim classifications
from the previous stage.

Instruction: Write a compute_faithfulness_score(claims: list) function that
returns the proportion of claims marked supported, and a separate list
of flagged claims (contradicted or unmentioned), each with its claim
text and the source chunk that was checked against it.

Format: Extend faithfulness_check.py with this function and a combined
verify_answer(query, retrieved_chunks) -> (answer, score, flagged)
entry point that runs generation and verification together.
```

```
Persona: You are adding the configurable response policy, since not
every feature should handle a low score the same way.

Context: verify_answer returns a faithfulness score and a list of
flagged claims.

Instruction: Write a policy layer with two modes: "flag" (return the answer
as-is, but log the score and flagged claims for later review) and
"block" (if the score is below a configured threshold, return a
fallback message instead of the ungrounded answer). Make the mode and
threshold configurable per feature, since a low-stakes internal tool
and a customer-facing compliance answer shouldn't share the same
tolerance.

Format: response_policy.py implementing both modes, taking the mode and
threshold as explicit arguments rather than global config.
```

## What verified actually looks like

Feed the system a query where the retrieved source genuinely supports the answer and confirm the faithfulness score comes back high with no flagged claims. Then deliberately construct a case where the retrieved source says one thing and force the model to answer something subtly different, a specific number changed, a qualifier dropped, and confirm the judge catches it, flags the specific claim, and quotes the source text that contradicts it. Run that same case through both policy modes and confirm "flag" returns the answer with a logged warning while "block" returns the fallback message instead, matching whichever mode is configured.
