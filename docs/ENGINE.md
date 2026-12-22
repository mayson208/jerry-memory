# Memory engine: usage, results, limits

Search over the vault's own notes. Local only: SQLite, no server, no API calls.
Design reasons live in `docs/decisions/` (ADR-0001 to 0012); the MCP tool contract is `docs/MCP.md`.

## How it works
1. **Chunk**: each note is split at headings (H1-H4). Every chunk keeps its heading path and line range.
2. **Index**: chunks go into SQLite with an FTS5 keyword index (BM25) and a vector column. Only notes whose
   content hash changed are re-read.
3. **Search**: keyword and vector rankings are fused with Reciprocal Rank Fusion (k=60), then packed
   into a token budget (default 1,500 approx tokens, at most 2 chunks per note). Token counts are chars/4,
   so they are estimates, not model tokens.
4. **Links**: `[[wikilinks]]` are resolved, so a note's neighbours can be listed (`links`).

Two embedders: `hashing` (default, no dependencies, matches words, not meaning) and `fastembed`
(`BAAI/bge-small-en-v1.5`, semantic, optional `[semantic]` extra).

## Install and run
```
python -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev,semantic,mcp]"   # drop extras you do not need

.venv\Scripts\python -m jerry_memory.cli index
.venv\Scripts\python -m jerry_memory.cli search "how do I commit and push" -k 5 --budget 1500
.venv\Scripts\python -m jerry_memory.cli --embedder fastembed search "..."
.venv\Scripts\python -m jerry_memory.cli links 01-Projects/JERRY --direction both
```
The index lives in `.memory/index.db` (gitignored). `search` brings it up to date first.

## Measured results
`python -m evals.run_eval --vault . [--embedder fastembed] [--min-score 8] [--rerank] --reference`
Golden set: 64 questions (32 dev, 32 test), 26 per split have an answer, 6 per split are deliberately
unanswerable (3 of them "topic present, fact missing"). Hand-labelled against the vault's own notes.
Full data: `evals/results/`. The table below is the committed reference run on the earlier 40-row set;
it is re-measured once Rachel has reviewed the new rows.

Test split, Recall@k and MRR@10 (higher is better):

| Mode | Embedder | R@1 | R@3 | R@5 | MRR@10 |
|---|---|---|---|---|---|
| keyword (fts) | n/a | 0.65 | 0.88 | 0.94 | 0.82 |
| vector | hashing | 0.24 | 0.53 | 0.53 | 0.40 |
| vector | fastembed | 0.38 | 0.65 | 0.74 | 0.55 |
| hybrid | hashing | 0.47 | 0.68 | 0.68 | 0.60 |
| hybrid | fastembed | 0.59 | 0.79 | 0.82 | 0.75 |

Cost: one search returns about 1,480 approx tokens, against 17,772 for loading the whole vault and
1,706 for the existing `memory_loader.py` output. Latency is about 3 ms (keyword) to 7 ms (fastembed
hybrid) at p50, measured on one Windows machine, reported but never used as a pass/fail gate.

## Known limits
- **Reranking (ADR-0013).** `--rerank` re-orders the top 20 candidates with a local
  cross-encoder: test hybrid R@1 0.48 -> 0.67, MRR 0.65 -> 0.78 (64-row set, ad hoc run), at ~250 ms
  per search. It does not tell "answers it" from "on topic".
- **Session logs rank lower (ADR-0014).** Hits from `06-Sessions/` move down 3 places by default,
  so dated logs no longer outrank the topic notes they summarise. A log that is the only match still
  appears, at rank 4 or later.
- **Small eval.** 26 answerable questions per split, so one question moves a score by about 4 points.
  Differences of a few points are noise.
- **Keyword search beats hybrid** on this vault. The cause (fusion weighting, embedder noise, or the small set) has not been investigated.
- **No "nothing relevant" answer.** On the 3 unanswerable questions per split, every mode returned a
  hit (false-hit rate 1.0). Search always returns its best guess.
- **Hand-labelled and vault-specific.** Results say nothing about other vaults.
- **Linux and CI** have not been run yet.
