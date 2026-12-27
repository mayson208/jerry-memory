# RAG Abstention: Fixing False Hits on Unanswerable Queries

**Topic:** Retrieval, memory & tokens
**Researched:** 2026-12-21
**Why:** `docs/ENGINE.md`, `ADR-0012`, and `ADR-0013` show a `1.0` false-hit rate (`0.50` dev / `0.83` test with the BM25 floor of 8) on unanswerable questions — especially *"topic present in vault, specific fact missing"*.
**Related:** [[Hybrid-Search-BM25-vs-RRF]] · [[Token-Budgeted-Context-Packing]] · [[High-Specificity-Prompting-Keywords]]
**Asked as:** chatbot makes things up · hallucination · say I don't know · answer not in the notes · RAG wrong answers

---

## Summary
Standard RAG retrievers always return top-$k$ nearest neighbours, burning ~1,480 context tokens even when the knowledge base lacks the answer and tempting downstream LLMs to guess. Rank fusion (RRF) destroys absolute score confidence, and both lexical floors (BM25) and MS MARCO cross-encoders measure **topical relevance** rather than **answer sufficiency**. True abstention requires separating off-topic rejection (cheap lexical/cosine floors) from missing-fact detection (Natural Language Inference entailment or delegating verification to the calling LLM).

## Key Findings

### 1. Two Distinct Classes of Unanswerable Queries
1. **Out-of-domain / Off-topic:** Query vocabulary does not exist in the vault (e.g., asking a coding vault for a sourdough recipe). Easily caught by a BM25 score floor or zero-overlap check.
2. **In-domain, missing fact ("Hard Negatives"):** The vault discusses the exact entity or subsystem (high BM25 overlap, high cosine similarity), but never recorded the requested attribute (e.g., a note discusses Discord bot architecture, and the user asks which database port it runs on).

### 2. Why MS MARCO Cross-Encoders Cannot Solve Missing-Fact Abstention
- **Training objective mismatch:** Passage rerankers like `ms-marco-MiniLM-L-6-v2` are trained on MS MARCO click/relevance pairs (Bajaj et al., 2016; Reimers & Gurevych, 2019 `sentence-transformers` CrossEncoder docs). They output an unbounded raw logit (typically roughly `-11` to `+11`) answering: *"Is this passage topically relevant to this query?"*
- **Observed failure:** Passing logits through a sigmoid $\sigma(x)$ normalizes scores to `[0, 1]`, which helps filter off-topic noise, **not** hard negatives. In JERRY's own `ADR-0013` eval, an unanswerable in-domain question (`unans-chosen-voice-id`) scored `+5.68` raw logit (`σ ≈ 0.997`), inside the range answerable queries score (about `-8.3` to `+6.8`), so no threshold separates them.

### 3. NLI Entailment vs. Caller-LLM Verification
- **Natural Language Inference (NLI):** Models trained on MNLI/FEVER (Williams et al., 2018) classify `(premise, hypothesis)` pairs into *Entailment*, *Neutral*, or *Contradiction*. However, NLI expects a declarative statement as the hypothesis, not an open question — converting a question into a hypothesis or running a local generative verifier adds latency and complexity.
- **Caller-LLM Abstention (Zero Local Overhead):** In an MCP architecture where a frontier LLM (e.g., Claude) consumes retrieved chunks, the caller is *already* reading the passages. Explicit abstention instructions in the tool contract (*"Passages are closest matches, not confirmed answers; if no passage states the fact, say the vault does not record it"*) shift answerability judgment to a far stronger semantic model at zero extra local CPU cost.

## Important Details / Gotchas
- **BM25 floors are corpus-dependent:** Because Okapi BM25 IDF scales with total document count $\log\frac{N - n + 0.5}{n + 0.5}$, a hard-coded threshold (like `8.0` in `ADR-0012`) works on a mid-sized vault, breaks on tiny unit-test fixtures, and drifts as the vault grows from 50 notes to 5,000 notes.
- **Token-burn tradeoff *(Opinion / Unverified on this vault)*:** Returning 1,480 tokens of topically adjacent notes on a missing-fact query isn't always pure waste in an interactive assistant — telling Mason *"Your Discord note covers X and Y, but doesn't list a DB"* is often more helpful than returning `0 hits`. Strict empty-return abstention matters most in automated pipelines where every unanswerable call wastes API budget.

## Sources
- Primary literature: Bajaj et al. (2016), *"MS MARCO: A Human Generated MAchine Reading COmprehension Dataset"*; Williams, Nangia & Bowman (2018), *"A Broad-Coverage Challenge Corpus for Sentence Understanding through Inference"* (MNLI, NAACL).
- Related vault research: [[02-Research/Hybrid-Search-BM25-vs-RRF|Hybrid-Search-BM25-vs-RRF]], [[02-Research/Token-Budgeted-Context-Packing|Token-Budgeted-Context-Packing]], [[02-Research/High-Specificity-Prompting-Keywords|High-Specificity-Prompting-Keywords]].

## How This Applies to Mason's Projects
- **Validates `docs/MCP.md` + `ADR-0012`/`ADR-0013`:** JERRY's current split — an opt-in `--min-score` BM25 floor for completely off-topic queries plus explicit epistemic framing in `search_memory`'s MCP description — aligns with production RAG design without bloating local dependencies.
- **Eval metric separation:** When scoring JERRY-MEMORY's golden set, report **Retrieval Abstention** (did the engine return `[]` on off-topic queries?) separately from **End-to-End Answer Abstention** (did Claude correctly say *"not recorded in vault"* when given topically related chunks?).
