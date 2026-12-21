# STATE (operational, ~100 lines max — history goes in ADRs)

## Current task
ID: P0 contracts · Status: in-progress (ruff, mypy and CI have not been run, see below)

## Where things are
- Behaviour: docstrings in `src/jerry_memory/` (they are the contract) · reasons: `docs/decisions/`
- Examples: `tests/fixtures/` and `tests/contract/` · evals: `evals/SCHEMA.md` · MCP: `docs/MCP.md`

## Done so far
- P0: types, stubs, schema, synthetic vault, expected outputs, contract tests, ADRs, CI ·
  verified by `python -m pytest -q` → 11 passed, 111 xfailed
- The contract tests can be satisfied: a throwaway implementation, not committed, passed all 122
  with `--runxfail` on Windows. It also generated the expected JSON; `tests/test_fixtures.py`
  checks that JSON without engine code.

## Unverified / gaps (each with an owner/task id)
- ruff and mypy are not installed on this machine; `scripts/verify.py` exits 1 and says so — P1
- CI has never run (nothing was pushed); Linux is untested — P1
- `FastEmbedEmbedder` against the real package — whoever installs `[semantic]`

## Open errors (exact messages)
- none

## Next task (exact)

### P1 Backend: implement the engine
1. Start with `tokens.py`, then `chunker.py`, until this passes:
   `python -m pytest -q --runxfail tests/contract/test_chunker_contract.py`
2. Then `links.py` → `test_links_contract.py`; `embed.py`, `store.py`, `indexer.py` →
   `test_index_contract.py` (its last test also needs `Searcher`); `search.py`, `cli.py` →
   `test_search_contract.py`.
3. Remove each file's `pytestmark` xfail line when it passes. At the end
   `git grep "awaiting P1" tests` prints nothing.
4. Done when `python scripts/verify.py` exits 0 locally and CI is green on both systems.

Rules: do not change signatures, `expected_*.json` or contract tests to make code pass. If one looks
wrong, write an ADR note and report it. Run modules with `python -m`, never by path (ADR-0001).

### P2 Eval Engineer
Done (step 1, no engine needed): `evals/golden.jsonl` (40 rows: dev 20 / test 20; per split lookup 6,
paraphrase 5, rule 3, multihop 3, unanswerable 3), `evals/golden.py` (loader, validator, label
matching), `evals/metrics.py` (pure metrics), `evals/run_eval.py` (runner, `python -m evals.run_eval
--vault . [--reference]`, not yet run against the real engine), `evals/fakes.py` (fake retrievers),
`tests/evals/`. Verified: `python -m pytest -q tests/evals` -> 39 passed, 1 skipped. Guards: (b)
metrics on hand-computed cases pass; (c) oracle scores 1.0 and fixed-wrong / seeded-random
retrievers score 0 / <0.1, pass; (a) `test_every_label_resolves_to_a_chunk` SKIPS until P1 lands
(chunker raises NotImplementedError), but `test_labelled_headings_exist_in_the_note_source` already
checks every label heading against the note source.
Remaining (after P1):
1. Run `python -m pytest -q tests/evals`: (a) must now run, not skip. Fix any label it names.
2. `python -m evals.run_eval --vault . --reference`; commit the file in `evals/results/`.
   `main()` and `memory_loader_tokens` are untested until the engine exists: fix what breaks.
3. Tune only on dev; report test once.

### P3 MCP: after P1
Build `mcp_server.py` from `docs/MCP.md`, including its list of tests.

### P4 Docs: after P2 and P3
README section (usage, measured results with their limits, "lexical, not semantic" for the default).
`README.md` was off limits in P0.
