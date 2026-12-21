# ADR-0006: Embedders

Status: accepted, 2026-12-21

**Decision.** An `Embedder` protocol with two implementations. Default: `HashingEmbedder`, feature
hashing of words and word pairs into 512 dimensions. Optional: `FastEmbedEmbedder` with
bge-small-en-v1.5, behind the extra `[semantic]` and imported only when asked for.

**Why.** The default needs no download, runs in CI and gives the same vectors on every machine. The
optional one adds meaning-based matching for those who install it.

**Consequences.**
- The default is lexical. It does not find paraphrases, and docs and results must not call it
  semantic. Expect hybrid with it to gain little over FTS alone; the ablation will show how much.
- Switching embedders rebuilds the index, because `embedder_id` is in `meta`.
- fastembed downloads its model on first use, so no test may construct it for real.

**Architect's notes.**
- The hashing algorithm is fixed to the bit in the docstring and pinned by a test vector. Any
  change needs a new id (`hashing-v2-...`).
- Queries and documents have separate methods, because bge encodes them differently.
- 512 dimensions is a judgment call: few collisions at this vault size, about 2 KB per chunk.
