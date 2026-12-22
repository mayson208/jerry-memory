# ADR-0013: Opt-in cross-encoder reranking

Status: accepted, 2026-12-22

**Decision.** `Searcher(reranker=)` (CLI/MCP/eval `--rerank`) re-scores the first
`config.RERANK_CANDIDATES = 20` fused candidates (or `k`, if larger) and re-orders them by that score
before packing; ties keep the fused order; the rest follow unchanged. The relevance floor
(ADR-0012) runs first. The model is `Xenova/ms-marco-MiniLM-L-6-v2` through fastembed's
`TextCrossEncoder` (Apache-2.0, ~80 MB, downloaded on first use). Default is off. No new dependency:
fastembed is already the optional `[semantic]` extra (ADR-0010).

**Why.** Hybrid with the hashing embedder still lost to keyword-only on R@1 (ADR-0011). A
cross-encoder reads query and passage together, so it judges relevance instead of word overlap.

**Choice of model (dev split only, hashing hybrid, 64-row golden set).**

| Reranker | dev R@1 | dev R@3 |
|---|---|---|
| none | 0.48 | 0.79 |
| ms-marco-MiniLM-L-6-v2 | **0.75** | 0.87 |
| ms-marco-MiniLM-L-12-v2 | 0.67 | 0.90 |
| jina-reranker-v1-tiny-en | 0.62 | 0.90 |

L-6 had the best R@1 and is the smallest. Reranking fastembed-hybrid candidates (0.71) was not
better than reranking hashing-hybrid ones, so the cheap embedder stays the default.

**Results (`run_eval --rerank`, hybrid; test run once).**

| Embedder | split | R@1 | R@3 | R@5 | MRR@10 | p50 |
|---|---|---|---|---|---|---|
| hashing | test, before | 0.48 | 0.75 | 0.85 | 0.65 | 4 ms |
| hashing | test, rerank | **0.67** | 0.75 | 0.79 | **0.78** | 246 ms |
| fastembed | test, rerank | 0.67 | 0.75 | 0.77 | 0.78 | 303 ms |

Keyword-only on the same test split: R@1 0.58, MRR 0.73. Reranked hybrid is now the best ranking
the engine has.

**Not solved: answerability.** The cross-encoder's top score does not separate "the vault answers
this" from "the vault is on topic but lacks the fact". Dev: `unans-chosen-voice-id` scores 5.68,
above most answerable questions (range -8.3 to 6.8). The unanswerable false-hit rate stays at 1.0
with `--rerank` alone. Abstention needs a different check (an LLM judge), tracked in STATE.md.

**Also tried, rejected (dev only):** IDF-weighted coverage of the question's content words by the
top 3 reranked passages, as a free lexical answerability check. Off-topic questions score low
(0.00-0.27), but the "topic present, fact missing" rows score 0.53-0.64, inside the answerable
range (0.17-1.00): paraphrases miss words too. Lexical signals are exhausted; it needs semantics.

**Consequences.**
- R@5 and recall-in-budget dropped a few points on test (0.85 -> 0.79): the reranker sometimes
  pushes a labelled chunk below unlabelled ones. One question is about 4 points here.
- Latency goes from ~4 ms to ~250 ms on CPU (one ONNX pass over 20 passages). Fine for an MCP call;
  noticeable in a tight loop.
- The first `--rerank` use downloads the model; tests use a fake reranker and never reach it.
