# ADR-0012: Opt-in relevance floor on the keyword score

Status: accepted, 2026-12-22

**Decision.** `Searcher(min_fts_score=)` (CLI/MCP/eval `--min-score`): in `fts` and `hybrid` modes,
if the best BM25 score is below the floor the search returns no hits. `vector` mode is unaffected.
Default is off. `config.JERRY_MEMORY_MIN_FTS_SCORE = 8.0` is the value tuned for this vault.

**Why.** Before, every query returned something (unanswerable false-hit rate 1.0). RRF scores are
rank-based, so they cannot say "bad match". Vector cosine did not separate answerable from
unanswerable questions either (fastembed dev: unanswerable 0.50-0.75, answerable 0.67-0.81). The top
BM25 score was the only usable signal; the dev ranges overlap by about 0.1, so any floor trades
recall for rejection. 8.0 was picked on dev only.

**Why off by default.** BM25 depends on index size and query length. The tiny test vaults score far
below 8.0, so a hard-coded default would silently return nothing there. The value does not transfer
between vaults; each needs its own.

**Results (floor 8.0; dev tuned, test run once).**
- Dev: false-hit 1.0 -> 0.0 (fts, hybrid); answerable recall unchanged for hybrid.
- Test: answerable recall unchanged in every mode; false-hit 1.0 -> 0.67 (2 of 3 still returned).
- Not caught: `unans-discord-db` (BM25 13.0) and `unans-stars` (8.2). Their words are in the vault,
  but the fact asked for is not. A score floor only catches questions about things the vault never
  mentions; "right topic, missing fact" needs an answerability check (a reranker or an LLM judge).

**Consequences.**
- Dev result of 3/3 did not carry over (1/3 on test). Three questions per split is too few to say
  how well the floor generalizes; this is a first step, not a solution.
- Callers must handle an empty result (the MCP and CLI already do).
- Evidence files: `evals/results/*-floor8.json`.
