# ADR-0007: Hybrid search and token-budget packing

Status: accepted, 2026-12-21

**Decision.** Modes `hybrid`, `fts` and `vector`. Hybrid fuses the top 50 of each list with reciprocal
rank fusion, k=60. The packer takes hits in order, skips those that do not fit, allows two per note,
and never exceeds the budget. If the best hit alone is too big it is cut at a sentence end and
flagged. Every hit cites note path, heading path and line range.

**Why.** RRF needs only ranks, so BM25 and cosine scores need no calibration against each other.
k=60 is the usual default. A hard budget is what makes results safe to paste into a context window.

**Consequences.**
- Scores of different modes cannot be compared, and an RRF score says nothing about relevance.
- There is no "nothing relevant" answer: any shared word gives a hit. The evals report this.

**Architect's notes.**
- User text is reduced to quoted words joined by `OR`. Requiring all words would fail most
  natural questions; BM25 already gives common words little weight.
- Ties are broken by chunk id and cosines rounded to 6 decimals, so order is the same on every
  platform.
- Cosines of zero or less are dropped, or vector mode would return unrelated chunks for any query.
- After a truncated first hit nothing else is added.
- The budget covers hit text (breadcrumb included), not citations.
