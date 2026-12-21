# BACKLOG
Deferred / out-of-scope items. Format: `- [id] item — why deferred`

- [B-01] Search frontmatter tags and aliases — no note in the vault has frontmatter yet; needs a second FTS column.
- [B-02] Parse Markdown links `[x](y.md)` as graph edges — not in the brief; `06-Sessions/_INDEX.md` uses them.
- [B-03] Check link anchors against the target's headings — useful for reports, not for retrieval.
- [B-04] A "nothing relevant" threshold — needs eval numbers first (`false_hit_rate`).
- [B-05] Tune `MIN_CHUNK_TOKENS`, `MAX_CHUNK_TOKENS` and `HASHING_DIM` on the dev split — needs the golden set.
- [B-06] Repeat the header row when a long table is split — would break verbatim line ranges.
- [B-07] Exclude `08-Templates/` from search — placeholder text may crowd results; one line in `.memoryignore` if the evals show it.
- [B-08] Repair the 15 dangling links in the real vault — note content, Rachel's decision.
- [B-09] Make `memory_loader.py` use the engine — it must not change for now.
