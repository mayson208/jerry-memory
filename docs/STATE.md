# STATE (operational, ~100 lines max — history goes in ADRs)

## Current task
ID: P1-P4 on branch `feat/memory-engine` · Status: code, evals and docs done; waiting on review,
CI, and registration (see "Next").

## Where things are
- Behaviour: docstrings in `src/jerry_memory/` (they are the contract) · reasons: `docs/decisions/`
- Usage, results, limits: `docs/ENGINE.md` · MCP contract + registration snippet: `docs/MCP.md`
- Examples: `tests/fixtures/`, `tests/contract/` · eval format: `evals/SCHEMA.md`
- Use the project `.venv` (gitignored; has `[dev,semantic,mcp]`): `.venv\Scripts\python -m ...`

## Done so far (all verified on Windows)
- P0 contracts, schema, fixtures, ADR-0001..0010, CI file.
- P1 engine: tokens, chunker, links, embed (hashing + fastembed), store, indexer, search, cli ·
  111 contract tests pass with no xfail left.
- P2 evals: 40-row golden set, metrics, runner `--embedder hashing|fastembed` · results committed in
  `evals/results/` (hashing, fastembed), clean tree. Test split R@5: fts 0.94, hybrid-hashing 0.91,
  hybrid-fastembed 0.82. Unanswerable false-hit rate 1.0 in every mode.
- Hybrid fix (ADR-0011): weighted RRF, hashing vector weight 0.25. Test hybrid-hashing R@1 0.47->0.44,
  R@3 0.68->0.76, R@5 0.68->0.91, MRR 0.60->0.65 (still below fts R@1/MRR; 17 questions, noise-level).
- Relevance floor (ADR-0012): opt-in `--min-score` (8.0 for this vault). Test: answerable recall
  unchanged, unanswerable false-hit 1.0 -> 0.67; catches off-vault questions only, not "topic present,
  fact missing". Results in `evals/results/*-floor8.json`.
- P3 MCP server `src/jerry_memory/mcp_server.py` (tools: search_memory, get_linked_notes,
  log_session off by default) · live stdio smoke test lists the tools and returns wrapped results.
- P4 docs: `docs/ENGINE.md`, README "Memory Engine" section.
- `python scripts/verify.py` (ruff, mypy, pytest) -> all checks passed; 257 passed, 4 skipped (2
  symlink tests need Windows symlink privilege, two "extra missing" tests skip when fastembed is installed).

## Unverified / gaps
- CI has never run and Linux is untested — whoever opens the PR
- Golden set not yet reviewed by Rachel (64 rows; 24 added 2026-12-21, `evals/golden.jsonl`) — Rachel
- Server registered (local scope); no live `search_memory` call from a real session yet — Rachel
- Two real-symlink tests need an elevated or Developer Mode shell — Rachel
- Hybrid-hashing still below fts at R@1/MRR on test; golden set is small (26 per split) — BACKLOG
- Floor misses in-vault-topic unanswerable questions (test false-hit 0.67); floor is off by default; the local MCP registration passes `--min-score 8` (2026-12-21) — BACKLOG

## Open errors (exact messages)
- none

## Next task (exact)
1. Answerability is handled by the calling model (commit 2d6cb13, tool description). Live check
   2026-12-21 (Opus 5.5 via MCP, 8 questions): 5/5 "topic present, fact missing" questions answered
   "not recorded", 3/3 answerable answered correctly. Caveat: one model, one run, and the prompt told
   it to follow the description. Next engine task: show "N more results left out" when the budget
   drops whole hits (BACKLOG), or an offline LLM-judge eval if Rachel OKs API cost.
2. Rachel: review the 24 new golden rows; decide whether the MCP registration gets `--rerank`
   (test R@1 0.48 -> 0.67, ~250 ms per search). Then regenerate reference results.
