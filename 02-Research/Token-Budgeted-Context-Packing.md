# Token-Budgeted Context Packing & Positional Attention

**Topic:** Retrieval, memory & tokens
**Researched:** 2026-12-21
**Why:** JERRY packs retrieved heading-chunks into a 1,500-approx-token budget (`chars/4`, max 2 chunks per note, `ADR-0005` & `ADR-0007`), directly affecting how much noise enters Claude's context window and where key facts land.
**Related:** [[Hybrid-Search-BM25-vs-RRF]] · [[RAG-Abstention-and-False-Hits]] · [[Claude-Prompt-Caching-and-Context-Layering]]
**Asked as:** token efficiency · use fewer tokens · reduce token usage · Claude usage too high · fit more in context · save tokens

---

## Summary
Hard token budgets make RAG outputs predictable and safe to inject into agent conversations, cutting JERRY's per-query footprint from ~17,772 vault tokens to ~1,480 approx tokens. Once basic budget capping is in place, three second-order effects govern quality and cost: character-to-token estimation drift on code/Markdown, attention loss on chunks buried in the middle of a multi-chunk block, and unnecessary padding when lower-ranked hits add noise just to fill remaining budget.

## Key Findings

### 1. The "Lost in the Middle" U-Curve (Positional Bias)
- **Empirical finding:** Liu et al. (2023, TACL, *"Lost in the Middle: How Language Models Use Long Contexts"*) demonstrated that LLM extraction accuracy follows a **U-shaped curve**: performance peaks when the answer sits at the **very beginning** (primacy) or **very end** (recency) of retrieved documents, and drops significantly in the middle — even on models supporting 100k+ context windows.
- **Impact at `k=5` vs. `k=20`:** At JERRY's default `k=5` (~1,500 tokens), positional degradation is mild, *except* across long multi-turn sessions where multiple 1,500-token tool outputs stack up in `messages`. At larger `k` (10–20), standard descending rank order (`[1, 2, 3, ..., 10]`) places ranks 4–7 in the lowest-attention trough; some RAG packers interleave high-scoring chunks at both edges (`[1, 3, 5, ..., 4, 2]`).

### 2. Greedy Packing vs. Dynamic Score-Drop Cutoffs
- **Greedy fill trap:** A pure budget packer keeps adding chunks (skipping oversized ones) until `budget` or `k` is exhausted. If rank #1 answers a narrow lookup in 180 tokens, packing ranks #2–#5 to hit ~1,480 tokens adds ~1,300 tokens of distracting context that stays in chat history for every subsequent turn.
- **Relative score-cliff early stopping *(Opinion / Unverified on this vault)*:** When `--rerank` (`ADR-0013`) is active, cross-encoder logits provide a real relevance gap: if chunk #1 scores `+6.2` and chunks #2–#5 all score `< -3.0`, stopping early saves ~70–85% of runtime retrieval tokens without hurting `R@1`. (Without `--rerank`, RRF scores cannot support a score cliff because RRF rank decay is fixed mathematically.)

### 3. `ceil(chars / 4)` Token Estimation Drift on Technical Markdown
- **Rule of thumb vs. BPE reality:** English prose averages ~4 characters per BPE token across modern tokenizers (OpenAI/Anthropic general guidelines), making `ceil(len(text) / 4)` (`ADR-0005`) an excellent zero-dependency, offline-deterministic heuristic.
- **Where it under-counts:** Code blocks, Markdown tables (`|---|---|`), file paths (`C:\Users\Rachel\...`), JSON snippets, and hex hashes tokenize closer to **2.0–3.0 characters per real token** because punctuation, backslashes, and camelCase split into separate subword tokens. A 1,500-approx-token chunk heavy with tables or Python tracebacks can easily cost **2,000–2,300 actual Claude tokens**.

## Important Details / Gotchas
- **Per-note diversity cap (`max_per_note = 2`):** Capping hits at 2 chunks per note (`ADR-0007`) prevents one long document with repeated keywords from monopolizing the entire 1,500-token budget — a lightweight substitute for Maximal Marginal Relevance (MMR, Carbonell & Goldstein, 1998) without requiring pairwise chunk-vector comparisons at query time.
- **Heading-path breadcrumbs are high-ROI tokens:** Prepending `Note > H2 > H3` costs ~10–20 tokens per chunk but prevents "orphan chunk syndrome" (e.g., a bullet list under `### Rejected` being misread as an accepted decision because its parent heading was split away; aligns with Anthropic's *Contextual Retrieval* findings, 2024).

## Sources
- Primary literature: Liu et al. (2023), *"Lost in the Middle: How Language Models Use Long Contexts"* (TACL); Carbonell & Goldstein (1998), *"The Use of MMR, Diversity-Based Reranking"* (SIGIR); Anthropic (2024), *"Introducing Contextual Retrieval"*.
- Related vault research: [[02-Research/Hybrid-Search-BM25-vs-RRF|Hybrid-Search-BM25-vs-RRF]], [[02-Research/RAG-Abstention-and-False-Hits|RAG-Abstention-and-False-Hits]], [[02-Research/Claude-Prompt-Caching-and-Context-Layering|Claude-Prompt-Caching-and-Context-Layering]].

## How This Applies to Mason's Projects
- **Leave 20–30% budget headroom for code-heavy searches:** Because `ADR-0005` rightly prioritizes offline stability over `tiktoken`, keep default MCP `token_budget` around `1200–1500` rather than cranking it near hard prompt limits when querying code/table-heavy notes.
- **Future optimization idea (post-Phase 3):** When `--rerank` is enabled, test a negative-logit cutoff after rank #1 (always return at least 1 hit unless `--min-score` fires, then drop tail chunks whose cross-encoder logit is strongly negative, e.g., `< -4.0`) to measure token savings vs. `Recall-in-budget`.
