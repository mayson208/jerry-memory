# STATE (operational, ~100 lines max — history goes in ADRs)

## Current task
ID: P1 engine · Status: in-progress (code done; `scripts/verify.py` still exits 1 on lint in `evals/`,
and CI has not run, see below)

## Where things are
- Behaviour: docstrings in `src/jerry_memory/` (they are the contract) · reasons: `docs/decisions/`
- Examples: `tests/fixtures/` and `tests/contract/` · evals: `evals/SCHEMA.md` · MCP: `docs/MCP.md`

## Done so far
- P0: types, stubs, schema, synthetic vault, expected outputs, contract tests, ADRs, CI ·
  verified by `python -m pytest -q` → 11 passed, 111 xfailed
- The contract tests can be satisfied: a throwaway implementation, not committed, passed all 122
  with `--runxfail` on Windows. It also generated the expected JSON; `tests/test_fixtures.py`
  checks that JSON without engine code.

- P1: engine in `src/jerry_memory/` (tokens, chunker, links, embed, store, indexer, search, cli) and
  `tests/test_engine_edges.py`; all xfail markers removed · verified on Windows by
  `python -m pytest -q` → 194 passed, 0 skipped, 0 xfailed · `python -m mypy src` → no issues ·
  ruff clean outside `evals/`. The real vault syncs without errors: 29 notes, 138 chunks.

## Unverified / gaps (each with an owner/task id)
- `python scripts/verify.py` exits 1: ruff E501 at `evals/run_eval.py:96` and `:217`, off limits to
  P1 — P2
- CI has never run (nothing was pushed); Linux is untested — whoever pushes the branch
- `FastEmbedEmbedder` against the real package — whoever installs `[semantic]`

## Open errors (exact messages)
- none

## Next task (exact)

### First: close P1
1. Wrap the two long lines in `evals/run_eval.py` (96 and 217); `python scripts/verify.py` must exit 0.
2. Push the branch and check that CI is green on Windows and Linux. Then do P2.

Rules: do not change signatures, `expected_*.json` or contract tests to make code pass. If one looks
wrong, write an ADR note and report it. Run modules with `python -m`, never by path (ADR-0001).

### P2 Eval Engineer
Done (step 1, no engine needed): `evals/golden.jsonl` (40 rows: dev 20 / test 20; per split lookup 6,
paraphrase 5, rule 3, multihop 3, unanswerable 3), `evals/golden.py` (loader, validator, label
matching), `evals/metrics.py` (pure metrics), `evals/run_eval.py` (runner, `python -m evals.run_eval
--vault . [--reference]`, not yet run against the real engine), `evals/fakes.py` (fake retrievers),
`tests/evals/`. Verified: `python -m pytest -q tests/evals` -> 40 passed. Guards: (b)
metrics on hand-computed cases pass; (c) oracle scores 1.0 and fixed-wrong / seeded-random
retrievers score 0 / <0.1, pass; (a) `test_every_label_resolves_to_a_chunk` runs since P1 landed
and passes.
Remaining:
1. `python -m evals.run_eval --vault . --reference`; commit the file in `evals/results/`.
   `main()` and `memory_loader_tokens` are untested until the engine exists: fix what breaks.
2. Tune only on dev; report test once.

### P3 MCP: done (code + tests), not yet registered
Done: `src/jerry_memory/mcp_server.py` (mcp 2.x `MCPServer`, stdio, `python -m
jerry_memory.mcp_server`), `tests/test_mcp_server.py` (every item in MCP.md's test list). Verified:
`python scripts/verify.py` -> ruff, mypy clean; 244 passed, 3 skipped (2 symlink tests need Windows
symlink privilege; a junction test covers the same check). Choices: a missing `06-Sessions` is an
error (not created); blank-only summary or items are refused; tools are `async` so SQLite stays on
the event-loop thread.
Next: Rachel registers the server (snippet at the end of `docs/MCP.md`) and tries one live
`search_memory` call; run the two symlink tests once in an elevated or Developer Mode shell.

### P4 Docs: after P2 and P3
README section (usage, measured results with their limits, "lexical, not semantic" for the default).
`README.md` was off limits in P0.
