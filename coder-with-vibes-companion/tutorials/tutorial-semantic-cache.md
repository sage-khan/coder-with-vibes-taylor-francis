# Tutorial: Build a Semantic Cache

An ordinary cache only helps when the exact same request comes in twice, but a surprising amount of real LLM traffic is near-duplicate rather than identical: fifty customers asking a support bot some version of "how do I reset my password" in fifty slightly different phrasings. An exact-match cache misses every one of those. A semantic cache catches them, and for a high-traffic feature that's often the single highest-leverage cost optimization available, cheaper than switching models and less risky than trimming your prompt.

## Requirements

The realistic client runs a customer-facing feature (a support chatbot, a FAQ assistant) with genuinely repetitive traffic, and wants to cut LLM spend without degrading response quality for genuinely novel questions. Concretely:

- Incoming queries are checked against previously-answered, semantically similar queries before hitting the LLM at all.
- The similarity threshold is tunable, and set conservatively by default, a near-miss that returns a wrong cached answer is worse than a cache miss that costs one extra API call.
- Cached entries expire, since a cached answer to "what's your current pricing" shouldn't outlive an actual pricing change.
- A cache hit is logged distinctly from a cache miss, so the team can actually measure the hit rate and the real dollar savings, not just assume the cache is helping.
- The system degrades safely: if the vector store is unreachable, queries fall through to the LLM directly rather than failing the request.

## Stack

GPTCache is a real, existing open-source library that does exactly this, embedding-based similarity caching for LLM calls, and for a team that wants this working today with minimal custom logic, adopting it directly is the honest recommendation. This tutorial builds a smaller version yourself instead, because the actual judgment calls, what threshold is safe for your specific traffic, how aggressively to expire entries, are domain-specific enough that understanding the mechanism pays off even if you end up adopting GPTCache in production afterward.

Redis with its vector search module (or pgvector if your team already runs Postgres and doesn't want a new dependency) for the store itself, since both give you approximate nearest-neighbor search with a TTL built in, which is exactly the two features this needs. An embedding model, the same one you'd use for any RAG pipeline, OpenAI's `text-embedding-3-small` or a local sentence-transformers model if the client's data policy keeps calls in-house.

## Architecture

Every incoming query gets embedded before anything else happens. That embedding is used to search the vector store for the nearest previously-cached query within the similarity threshold. A hit returns the cached response immediately, no LLM call. A miss calls the LLM as normal, then writes the new query's embedding and the LLM's response into the cache with a TTL before returning it. The threshold and TTL are both configuration, not hardcoded, because the right values genuinely differ by feature.

## The build

```
Persona: You are a backend engineer adding a caching layer in front of
an existing LLM call.

Context: I have a function, call_llm(query: str) -> str, that currently
hits the LLM directly on every request. I want to cache semantically
similar queries using Redis with vector search.

Instruction: Write a SemanticCache class with a get(query: str) method that
embeds the query, searches Redis for the nearest cached entry, and
returns the cached response if the cosine similarity is above a
configurable threshold (default 0.95, deliberately conservative), else
returns None. Also write a set(query: str, response: str, ttl_seconds:
int) method that embeds and stores a new entry.

Format: semantic_cache.py, plus a requirements.txt including the Redis
client with vector search support.
```

```
Persona: You are wiring the cache into the existing call path.

Context: Here is call_llm and semantic_cache.py from the previous
stages: [paste both].

Instruction: Wrap call_llm so that every call first checks
SemanticCache.get(query); on a hit, return the cached response and log
a cache_hit event with the similarity score; on a miss, call the LLM
as before, then write the result to the cache with set(), and log a
cache_miss event.

Format: A cached_call_llm(query: str) function that's a drop-in
replacement for the original call_llm, plus the logging calls.
```

```
Persona: You are adding the safe-degradation behavior.

Context: cached_call_llm currently assumes Redis is always reachable.

Instruction: Wrap the SemanticCache.get and .set calls so that any Redis
connection error is caught, logged as a warning, and treated as a
cache miss (fall through to calling the LLM directly) rather than
raising and failing the request.

Format: Updated semantic_cache.py and cached_call_llm.
```

## What verified actually looks like

Send the same question phrased three different ways ("how do I reset my password," "I forgot my password, help," "password reset instructions") and confirm only the first one actually calls the LLM, the other two return cache hits with a logged similarity score. Then send a genuinely different question that happens to share a few words with a cached one and confirm it correctly misses rather than returning a wrong cached answer, that's the case the conservative default threshold is protecting against. Finally, stop Redis and confirm requests still succeed, just without caching, rather than failing outright.
