# ADR-0014: Demote session logs three places

Status: accepted, 2026-12-21

**Decision.** After fusion (and reranking, if on), hits from top-level folders in
`config.DEMOTED_DIRS = ("06-Sessions",)` move down `config.DEMOTE_RANKS = 3` places: each hit
sorts by its position, plus 3 if demoted, and a demoted hit loses ties. Order inside each group is
kept and nothing is dropped. On by default; `Searcher(demote_dirs=())` turns it off. Scores are
unchanged.

**Why.** Session logs are dated summaries that repeat facts their topic notes hold (project notes,
preferences, standards). In the 2026-12-21 live test they outranked `01-Projects/JERRY.md` for
JERRY questions. Rachel chose "rank them lower" over removing them: some facts live only in a log.

**Why a rank shift, not a score weight.** Scores differ by mode (RRF, negated BM25, cosine,
cross-encoder logit) and logits can be negative, so a multiplier means different things per mode. A
fixed shift works the same everywhere and is easy to test. A demoted log that is the only good match
still appears at rank 4 or later, inside the default k=5 when the budget allows.

**Results (64-row golden set, all 52 answerable questions, hashing hybrid).**

| Run | session note at #1 | session note in top 3 |
|---|---|---|
| fused, no demotion | 4/52 | 12/52 |
| fused, demotion | 0/52 | 3/52 |
| rerank, no demotion | 1/52 | 12/52 |
| rerank, demotion | 0/52 | 4/52 |

Golden recall is unchanged (dev R@1 0.71, test R@1 0.67 with rerank), as expected: no golden answer
is in `06-Sessions` (they are excluded from the golden set by rule), so this metric cannot show a
cost. The cost is on questions only a log answers, which the golden set does not cover.

**Rejected.** Excluding `06-Sessions` via `.memoryignore` (loses log-only facts); a score multiplier
(mode-dependent, see above); demoting `03-People` (no evidence it outranks better notes).
