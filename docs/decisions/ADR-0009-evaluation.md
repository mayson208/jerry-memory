# ADR-0009: Evaluation

Status: accepted, 2026-12-21 (formats and metric definitions in `evals/SCHEMA.md`)

**Decision.** Hand-written questions in `evals/golden.jsonl` with labels by note and heading, split
into dev and test. Report Recall@1/3/5, MRR@10, recall within the token budget, latency, and tokens
returned against two baselines: the whole vault, and what `memory_loader.py` prints. Compare FTS
only, vector only and hybrid. A test fails when a label no longer resolves.

**Why.** Labels by heading survive rewording and re-chunking; chunk ids or line numbers would not.
The ablation shows whether each part earns its place.

**Consequences.**
- Renaming a labelled note or heading breaks CI until the label is fixed. That is intended.
- Latency depends on the machine, so it is reported and never gated.
- The vault is small and the questions come from someone who knows it: results describe this
  vault and do not generalise.
- Tune only on dev.

**Architect's notes.**
- `heading` is an array, not a joined string, because headings may contain " > ".
- Labels match `covered_headings` (ADR-0003).
- Unanswerable questions get a false-hit rate instead of recall, which is undefined without labels.
- Ad hoc results go to `.memory/evals/`, or the Stop hook would commit every run.
