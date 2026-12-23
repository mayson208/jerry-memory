# STATE (operational, ~100 lines max — history goes in ADRs)

## Current task
ID: Phase 2 (golden v2, rerank, demotion) on branch `feat/golden-set-v2` · Status: done, PR to
master next. Phase 1 (PR #1) merged 2026-12-21, CI green on Linux.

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
- Golden set v2: 64 rows (32 dev / 32 test, 6 unanswerable each, incl. topic-present traps);
  reviewed by Rachel 2026-12-21.
- Rerank (ADR-0013): opt-in `--rerank`, local cross-encoder over the top 20. Test hybrid R@1
  0.48 -> 0.67 before demotion (0.56 -> 0.67 after), ~250 ms per search. Does not judge answerability.
- Answerability: the calling model judges it (tool description, commit 2d6cb13). Live check
  2026-12-21: 5/5 trick questions "not recorded", 3/3 answerable correct (one model, one run).
- Session demotion (ADR-0014): `06-Sessions` hits move down 3 places by default. Session note at #1
  on answerable golden questions 4/52 -> 0/52; golden recall unchanged.
- MCP registration (local scope): `--min-score 8 --rerank` (Rachel OK'd both 2026-12-21).
- Research: six Gemini side-chat notes committed in `02-Research/` (retrieval, prompting, tokens).
- P3 MCP server `src/jerry_memory/mcp_server.py` (tools: search_memory, get_linked_notes,
  log_session off by default) · live stdio smoke test lists the tools and returns wrapped results.
- P4 docs: `docs/ENGINE.md`, README "Memory Engine" section.
- `python scripts/verify.py` (ruff, mypy, pytest) -> all checks passed; 261 passed, 4 skipped (2
  symlink tests need Windows symlink privilege, two "extra missing" tests skip when fastembed is installed).

- Brain skill (2026-12-23): suggestions match a note's topic, not its text; all notes are in `02-Research/_INDEX.md`
  (tested); car-sheet Blender scripts left out of ruff. `skills/jerry-brain/scripts/remind.py` is on (Rachel, 2026-12-23).

## Unverified / gaps
- Two real-symlink tests need an elevated or Developer Mode shell — Rachel
- Hybrid-hashing without rerank is below fts at R@1; eval is small (26 per split) — BACKLOG
- Floor misses "topic present, fact missing" questions; the caller judges those — by design
- Demotion cost on log-only questions is not measured (golden excludes `06-Sessions`) — BACKLOG

## Open errors (exact messages)
- none

## Next task (exact)
1. Open and merge the Phase 2 PR (`feat/golden-set-v2` -> master) once CI is green.
2. Engine backlog, smallest first: "N more results left out" note when the budget drops whole
   hits; paraphrase misses ("wake word engine", "really finished"). Offline LLM-judge eval only if
   Rachel OKs API cost (she deferred it 2026-12-21).
3. Project priority after Phase 2: soc-log-classifier (global CLAUDE.md "next up").
