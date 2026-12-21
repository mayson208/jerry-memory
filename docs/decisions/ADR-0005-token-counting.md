# ADR-0005: Approximate token counting

Status: accepted, 2026-12-21

**Decision.** A `TokenCounter` protocol whose default is `ceil(characters / 4)`, shown everywhere as
"approx tokens". No tiktoken.

**Why.** tiktoken downloads its vocabulary on first use, which breaks offline CI, and it is not the
tokenizer of the models that will read the results. A budget needs a stable measure more than an
exact one.

**Consequences.**
- Budgets are approximate. Code, tables and non-English text usually have more real tokens than
  estimated, so leave headroom.
- Comparisons between baselines and search results are fair, as both use the same counter.
- The counter decides chunk boundaries: replacing the default needs a `SCHEMA_VERSION` bump.
