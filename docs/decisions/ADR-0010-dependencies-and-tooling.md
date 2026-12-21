# ADR-0010: Dependencies and tooling

Status: accepted, 2026-12-21

**Decision.** Python 3.12. Core dependencies: numpy and PyYAML. Extras: `[semantic]` fastembed,
`[mcp]` mcp, `[dev]` pytest, ruff, mypy. `python scripts/verify.py` is the single check, locally and
in CI on Ubuntu and Windows. Anything further needs an ADR.

**Why.** numpy makes brute-force search trivial; frontmatter is YAML, and a hand-written parser would
get it wrong. Two operating systems in CI, because path case and newlines are where this project is
most likely to break.

**Consequences.**
- `verify.py` installs nothing. It names a missing tool, still runs the others, and fails.
- mypy ignores missing stubs for PyYAML instead of adding `types-PyYAML`; values from `yaml` are
  `Any` and must be narrowed by hand.
- pytest takes `src` from `pythonpath`, so tests run without installing the package.

**Architect's notes.**
- The contract tests are `xfail(strict=False)` until P1 is done. That hides partial failures, so a
  green suite proves nothing about a module until its marker is gone.
