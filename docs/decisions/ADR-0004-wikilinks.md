# ADR-0004: Wikilink parsing and resolution

Status: accepted, 2026-12-21

**Decision.** Parse `[[path#anchor|alias]]`, the table form `\|`, and `![[embeds]]`. Resolve relative
to the source note, then from the vault root, then by unique file name. A link that matches nothing
is kept with a `NULL` target and reported as dangling. Chunk text keeps links exactly as written.

**Why.** These are the forms the vault uses, and Obsidian accepts all of them. Keeping dangling links
makes missing notes visible instead of losing them.

**Consequences.** Renaming a note changes link targets on the next sync, with no edit elsewhere.

**Architect's notes.**
- **Added status `excluded`** for attachments and notes hidden by `.memoryignore`. They also have a
  `NULL` target, but calling them dangling would report two correct links to the API key note as
  broken on every run.
- The file name step applies only to bare names. Otherwise a wrong path such as `[[old/README]]`
  would silently point at an unrelated `README`.
- Matching is case-sensitive and never asks the filesystem. The vault has `01-Projects/JERRY` and
  `03-People/Jerry`: ignoring case would mix them up, and differently on Windows and Linux.
- An ambiguous bare name is dangling, not a guess.
- Links in frontmatter and code are ignored. Anchors are stored but not checked. Aliases from
  frontmatter do not resolve links, as in Obsidian.
- Ordinary Markdown links (`[x](y.md)`), used by the session index, are not parsed (backlog).
