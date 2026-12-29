# BACKLOG
Deferred / out-of-scope items. Format: `- [id] item — why deferred`

- [B-01] Search frontmatter tags and aliases — no note in the vault has frontmatter yet; needs a second FTS column.
- [B-02] Parse Markdown links `[x](y.md)` as graph edges — not in the brief; `06-Sessions/_INDEX.md` uses them.
- [B-03] Check link anchors against the target's headings — useful for reports, not for retrieval.
- [B-04] A "nothing relevant" threshold — needs eval numbers first (`false_hit_rate`).
- [B-05] Tune `MIN_CHUNK_TOKENS`, `MAX_CHUNK_TOKENS` and `HASHING_DIM` on the dev split — needs the golden set.
- [B-06] Repeat the header row when a long table is split — would break verbatim line ranges.
- [B-07] Exclude `08-Templates/` from search — placeholder text may crowd results; one line in `.memoryignore` if the evals show it.
- [B-08] Done 2026-12-26: dangling links are repaired, and `scripts/check_vault.py` refuses new ones.
- [B-09] Make `memory_loader.py` use the engine — it must not change for now.
- [B-10] Done 2026-12-27: lookups hand over summaries, and the six changes after it. Results: `docs/ROADMAP.md`.
- [B-11] Done 2026-12-27: `evals/proof/`. Memory against none: better answers. New against old: no difference shown.
- [B-13] Done 2026-12-27: the search weighs the whole note text, 111/178 on new questions (old memory 51), `evals/proof/round-2/`.
- [B-14] Casual questions that share few words with a note: right note 26/89. Idea: more "Asked as" phrases, or matching by meaning. Needs new questions to score.
- [B-15] Done 2026-12-29: a short message is matched on the words the chat keeps repeating. Left: a new chat that starts with "pick up where we stopped" has no words yet.
- [B-12] The four missed messages (three about the 3D cat) — left alone so the score is not tuned to its own test.
