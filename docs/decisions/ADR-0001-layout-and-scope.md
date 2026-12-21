# ADR-0001: Layout and index scope

Status: accepted, 2026-12-21

**Decision.** The engine lives in `src/jerry_memory/`, beside the vault it indexes. Indexed: `*.md`
in the root and under top-level directories `00-` to `08-`, minus `.memoryignore` patterns (format:
`indexer.discover_notes`). The index is `.memory/index.db`.

**Why.** An allowlist of note directories means new code, docs or test folders are never indexed by
accident. One repo keeps notes, labels and code in the same commit.

**Consequences.**
- The index holds note text, and the Stop hook runs `git add -A` and pushes, so `.memory/` must stay
  in `.gitignore`.
- Files matched by `.memoryignore` are never opened. It is seeded with the API key note.
- `memory_loader.py`, `memory_saver.py` and the note directories are untouched, and the old scripts
  are excluded from ruff.

**Architect's notes.**
- `.gitattributes` was added: without it, `core.autocrlf` would rewrite the CRLF fixture.
- The package has a `types.py`. Running a module by file path would shadow the standard library's
  `types`; always use `python -m jerry_memory.<module>`.
- CI skips pushes that only touch `00-HOME.md` or `06-Sessions/`, which the Stop hook changes all
  the time. A label into a session note can therefore go stale until the next run.
