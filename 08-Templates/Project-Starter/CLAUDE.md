# <Project> — CLAUDE.md (keep under 100 lines)

Resume: "Read `docs/STATE.md` and implement the next approved task."

## Rules
- Read `docs/STATE.md` first; never require chat history. Put anything learned in the repo.
- Done = verified, not written: `docs/DEFINITION_OF_DONE.md`. Context discipline: `docs/TOKEN_EFFICIENCY.md`.
- Grep before read; read ranges; don't print files into chat; short summaries; no subagents unless asked.
- One verify command (`<verify cmd>`) run once at the end; narrowest check while iterating.
- Decisions go in `docs/decisions/` (ADR). Out-of-scope ideas go in `docs/BACKLOG.md`.
- Commit and push after every meaningful change. The assistant is named JERRY.

## Commands
- verify: `<cmd>` · test: `<cmd>` · typecheck: `<cmd>` · lint: `<cmd>`

## Layout
<one line per top-level dir>
