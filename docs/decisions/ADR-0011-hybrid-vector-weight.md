# ADR-0011: Weighted fusion for hybrid search

Status: accepted, 2026-12-22

**Decision.** Hybrid fusion is weighted RRF: keyword ranking weight 1.0, vector ranking weight
`VECTOR_WEIGHTS[embedder_id]` (`config.py`), default 1.0. The hashing embedder (`hashing-v1-512`)
gets 0.25. Fastembed keeps 1.0. `rrf_fuse(..., weights=)` is optional and defaults to equal weights.

**Why.** With equal weights, hybrid scored below keyword-only. The hashing vector ranking is close
to random (dev R@1 0.12); fusing it 1:1 pulled keyword R@1 from 0.65 to 0.24 on dev. Fastembed's
vector ranking is decent (dev R@1 0.59), so equal weights were already fine there. 0.25 was chosen
on the dev split only, from a sweep of 0.1-1.0; 0.1 scored slightly higher but nearly switches
the vector list off, which defeats hybrid. The test split was run once afterwards.

**Consequences.**
- Changes ranking, not the index: no `SCHEMA_VERSION` bump, no re-index.
- A new embedder needs an entry here if its vector ranking is much weaker than keyword search.
- Evidence is small: 17 answerable questions per split, one question is about 6 points. The
  hashing result is large and clear; any fastembed difference is within noise.
- Rejected: using only the top few vector hits, and changing the RRF constant. Neither helped on dev.
