# ADR-0003: Heading-based chunking

Status: accepted, 2026-12-21

**Decision.** Split at H1-H4 outside code fences, prefix each chunk with its breadcrumb, split
sections over 300 approx tokens at paragraph boundaries, merge sections under 40 into the previous
chunk. Table rows are never cut. Newlines are normalised first. Exact rules: `chunker.chunk_note`.

**Why.** Headings are where the author already divided the topic, and a breadcrumb lets a short
chunk stand on its own. Content-independent ids keep eval labels valid when wording changes.

**Consequences.**
- `chunk_id` hashes note, heading path and ordinal, not the text: renaming a heading changes it,
  editing a paragraph does not.
- A single line over the limit stays whole. An embedder with a shorter input limit cuts it itself.

**Architect's notes.**
- **Gap in the brief:** merging a tiny section removes its heading path as a chunk identity, so a
  label on it would never resolve. `Chunk.covered_headings` records every heading in the range, and
  labels match against that.
- Merging is limited to sections at or below the previous chunk's parent. Otherwise a short `## B`
  could end up under the breadcrumb `Note > A > A1`.
- "Note" in the breadcrumb is the title H1, or the file name without one. The title H1 is left out of
  heading paths, since session titles carry dates.
- The ordinal counts chunks with the same heading path, not all chunks of the note, so a new
  section does not renumber the rest.
- 40 tokens as "tiny" is a judgment call; tune it with the dev split.
