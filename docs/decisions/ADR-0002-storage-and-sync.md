# ADR-0002: SQLite storage and incremental sync

Status: accepted, 2026-12-21

**Decision.** One SQLite file through the standard library: FTS5 (`porter unicode61`) for words,
float32 BLOBs plus a numpy dot product for vectors. No sqlite-vec. `meta` holds `schema_version`,
`embedder_id` and `dim`; any mismatch rebuilds everything. Each search first runs a sync: compare
mtime and size, hash only files that differ, re-index only changed hashes.

**Why.** The vault has about 30 notes and 140 chunks; brute force is far below a millisecond at that
size. A vector extension would add a binary dependency for nothing. A cache that can always be
rebuilt needs no migrations.

**Consequences.**
- Changing the chunker, link parser or token counter needs a `SCHEMA_VERSION` bump, or old rows stay.
- An edit that keeps both mtime and size is missed; `index --force` finds it.

**Architect's notes.**
- FTS is an external-content table kept in step by triggers, so text is stored once and cannot
  drift. `chunks` rows are therefore immutable: delete and insert, never `REPLACE`.
- A link's target can change when *another* note appears or goes, so links of all notes are
  re-resolved on every sync. `links.target` has no foreign key for the same reason.
- A rebuild drops tables instead of deleting the file, which Windows refuses while another process
  has it open.
- Frontmatter tags and aliases are stored but not searched (backlog).
