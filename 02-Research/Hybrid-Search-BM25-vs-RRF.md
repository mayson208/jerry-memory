# Hybrid Search: Why BM25 Often Beats Equal-Weight RRF on Technical Vaults

**Topic:** Retrieval, memory & tokens
**Researched:** 2026-12-21
**Why:** Baseline evals in `docs/ENGINE.md` showed SQLite FTS5 keyword search (`MRR@10 0.82`) outperforming un-reranked RRF hybrid search (`0.75` with `fastembed`, `0.60` with `hashing`).
**Related:** [[RAG-Abstention-and-False-Hits]] · [[MCP-Tool-Design-and-Query-Formulation]] · [[Token-Budgeted-Context-Packing]]
**Asked as:** keyword search or embeddings · vector search · hybrid search · rerank results · search quality

---

## Summary
Reciprocal Rank Fusion (RRF) merges keyword (BM25) and semantic (vector) rankings using ordinal positions rather than raw scores, avoiding brittle score calibration. However, on small, jargon-heavy developer vaults full of exact identifiers (filenames, CLI flags, ADR numbers), zero-shot dense embeddings introduce semantic drift that dilutes exact lexical matches when fused 1:1. Combining weighted RRF with a second-stage cross-encoder reranker recovers lexical precision while keeping semantic recall for paraphrased queries.

## Key Findings

### 1. Why RRF Discards Scores — and Why `k=60` Flattens Top Ranks
- **Mechanism:** Introduced by Cormack, Clarke, and Büttcher (2009, SIGIR), RRF scores each document $d$ across retrievers $R$ as $\sum_{r \in R} \frac{1}{k + r(d)}$ with $k = 60$.
- **Why $k = 60$:** BM25 scores are unbounded `[0, ∞)` (or negative in SQLite FTS5's internal `bm25()` sort) while cosine similarities sit in `[-1, 1]`. $k = 60$ smooths rank differences (`1/61 ≈ 0.0164` vs. `1/65 ≈ 0.0154`) so consensus across lists beats an outlier #1 rank in a single list.
- **Side effect on small vaults:** When BM25 nails the exact note at rank #1 (`1/61 = 0.01639`) and misses everything else, while a noisy vector search ranks a vaguely related note #2 in both lists (`1/62 + 1/62 = 0.03226`), consensus overrides the exact match.

### 2. Why Lexical BM25 Shines on Code & Engineering Notes (BEIR Finding)
- **Empirical precedent:** Thakur et al. (2021, *BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models*) showed that Okapi BM25 (Robertson & Zaragoza, 2009) consistently matches or beats out-of-the-box dense bi-encoders (`bge-small`, `tas-b`, etc.) on domain-specific, entity-heavy, or rare-token tasks.
- **Token granularity:** Dense embedders compress an entire chunk (up to hundreds of tokens) into a single 384-dimensional vector (`BAAI/bge-small-en-v1.5`), averaging out rare identifiers like `JERRY_MEMORY_MIN_FTS_SCORE` or `--enable-log-session`. BM25's Inverse Document Frequency (IDF) gives rare tokens maximum weight.

### 3. Three Standard Fixes for Vector Dilution
- **Weighted RRF:** Multiplies each retriever's reciprocal rank by a channel weight $w_r$. Down-weighting weaker vector channels stops random or loose semantic neighbours from outvoting strong keyword hits.
- **Two-stage retrieve-then-rerank:** Use hybrid RRF purely for **candidate recall** (e.g., top 20–50), then re-score query-chunk pairs jointly with a cross-encoder (Nogueira & Cho, 2019), which attends across query and passage tokens simultaneously.
- **Query-aware routing *(Opinion / Unverified on this vault)*:** Queries containing quotes, file paths, snake_case identifiers, or ADR IDs rarely benefit from vector expansion and could weight BM25 higher dynamically, though regex heuristics add maintenance complexity for modest gain once a reranker is active.

## Important Details / Gotchas
- **SQLite FTS5 `OR` vs. `AND` query expansion:** FTS5 defaults to implicit `AND` for space-separated words (SQLite FTS5 docs). Converting natural-language questions to `OR`-joined tokens prevents zero-hit failures on conversational words (*"how"*, *"commit"*), because BM25 naturally assigns near-zero IDF to high-frequency terms — but `OR` also admits low-score tail hits into the top-50 candidate list fed to RRF.
- **Statistical noise on small eval splits:** With 26 answerable questions per split, 1 question shifts `Recall@k` by ~3.8 percentage points, so small RRF weight tweaks (`0.8` vs. `1.0` on `fastembed`) cannot be distinguished from noise without a larger eval set.

## Sources
- Primary literature: Cormack, Clarke & Büttcher (2009), *"Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods"* (SIGIR); Robertson & Zaragoza (2009), *"The Probabilistic Relevance Framework: BM25 and Beyond"*; Thakur et al. (2021), *"BEIR"* (NeurIPS Datasets & Benchmarks).
- Related vault research: [[02-Research/RAG-Abstention-and-False-Hits|RAG-Abstention-and-False-Hits]], [[02-Research/MCP-Tool-Design-and-Query-Formulation|MCP-Tool-Design-and-Query-Formulation]], [[02-Research/Token-Budgeted-Context-Packing|Token-Budgeted-Context-Packing]].

## How This Applies to Mason's Projects
- **Already validated in JERRY-MEMORY:** `ADR-0011` implemented weighted RRF (`0.25` vector weight for `hashing`, `1.0` for `fastembed`), fixing catastrophic hashing dilution, and `ADR-0013` added `Xenova/ms-marco-MiniLM-L-6-v2` reranking over the top 20 candidates — lifting hybrid test `R@1` to `0.67` vs. keyword-only `0.58` (at ~250 ms CPU latency).
- **Next portfolio takeaway:** When presenting JERRY-MEMORY in interviews or college applications, frame hybrid search not as *"vectors beat keywords"*, but as **recall-precision division of labor**: RRF widens candidate recall at `<10 ms`, while the cross-encoder restores exact-term precision at the top rank.
