"""Shared contract types. Data only: no I/O, no engine logic.

Conventions used by every module:

* ``note_id``: vault-relative POSIX path without the ``.md`` suffix, case preserved
  (``01-Projects/JERRY``). Comparison is always case-sensitive, on every OS.
* ``HeadingPath``: the headings enclosing a piece of text, outermost first, without the
  title heading (the first H1 of the note). Text directly under the title, or before any
  heading, has the empty path ``()``.
* Line numbers are 1-based and inclusive, counted in the newline-normalised note *including*
  its frontmatter, so they match what an editor shows.
* Token counts are always approximate; label them "approx tokens" in any user-facing output.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal, Protocol

import numpy as np
from numpy.typing import NDArray

type HeadingPath = tuple[str, ...]
type FloatMatrix = NDArray[np.float32]
type SearchMode = Literal["hybrid", "fts", "vector"]
type LinkStatus = Literal["resolved", "dangling", "excluded"]
type GoldenCategory = Literal["lookup", "paraphrase", "multihop", "rule", "unanswerable"]
type GoldenSplit = Literal["dev", "test"]


class JerryMemoryError(Exception):
    """Base class for expected errors. The CLI prints the message and exits 1."""


class EmbedderUnavailableError(JerryMemoryError):
    """An optional embedder (or reranker) was requested but its extra is not installed."""


@dataclass(frozen=True, slots=True)
class Note:
    """One parsed Markdown note."""

    note_id: str
    title: str
    """Text of the first H1 outside code fences, else the last component of ``note_id``."""
    tags: tuple[str, ...]
    """Frontmatter ``tags``, without leading ``#``, first occurrence order, no duplicates."""
    aliases: tuple[str, ...]
    text: str
    """Whole note, newline-normalised (LF, no BOM), frontmatter included."""
    body_start_line: int
    """First line after the frontmatter block; 1 when there is none."""
    content_hash: str
    """SHA-256 hex digest of ``text`` encoded as UTF-8."""

    @property
    def path(self) -> str:
        """Vault-relative POSIX path of the file."""
        return f"{self.note_id}.md"


@dataclass(frozen=True, slots=True)
class Chunk:
    """A retrievable, contiguous line range of one note."""

    chunk_id: str
    """See :func:`jerry_memory.chunker.make_chunk_id`."""
    note_id: str
    heading_path: HeadingPath
    """Path of the section the chunk starts in. With ``note_id``, its identity for citations."""
    covered_headings: tuple[HeadingPath, ...]
    """``heading_path`` first, then the path of every later heading line inside the range, in
    order, without duplicates.

    Merging a tiny section into the previous chunk removes it as a chunk of its own; this field
    is how an eval label pointing at it still resolves. Eval labels match against this field.
    """
    ordinal: int
    """0-based index among chunks of the same note with the same ``heading_path``."""
    text: str
    """Breadcrumb, a blank line, then the verbatim body. This is what is embedded and indexed."""
    start_line: int
    end_line: int
    token_count: int
    """``TokenCounter.count(text)``."""


@dataclass(frozen=True, slots=True)
class WikiLink:
    """A wikilink as written, before resolution."""

    source: str
    """``note_id`` of the note containing the link."""
    line: int
    raw: str
    """Exact source text, for example ``![[a/b\\|alias]]``."""
    path: str
    """Target as written, without anchor, alias or ``.md``; empty for ``[[#Heading]]``."""
    anchor: str | None
    """Text after the first ``#`` (``^id`` for block references)."""
    alias: str | None
    is_embed: bool


@dataclass(frozen=True, slots=True)
class Link:
    """A wikilink plus the outcome of resolving it."""

    link: WikiLink
    target: str | None
    """``note_id`` of an indexed note. ``None`` unless ``status`` is ``resolved``."""
    status: LinkStatus
    """``excluded``: points at an attachment or a note hidden by ``.memoryignore``, on purpose.
    ``dangling``: points at nothing. Only dangling links are reported as problems."""


@dataclass(frozen=True, slots=True)
class FileState:
    """What the index remembers about a file, to detect change cheaply."""

    mtime_ns: int
    size: int
    content_hash: str


@dataclass(frozen=True, slots=True)
class SyncReport:
    """Result of bringing the index up to date. All tuples are sorted note ids."""

    added: tuple[str, ...]
    updated: tuple[str, ...]
    removed: tuple[str, ...]
    unchanged: int
    errors: tuple[str, ...]
    """Notes that could not be read; their previous rows, if any, are kept."""


@dataclass(frozen=True, slots=True)
class Citation:
    """Where a hit comes from."""

    note_path: str
    """Vault-relative POSIX path, with ``.md``."""
    heading_path: HeadingPath
    start_line: int
    end_line: int

    def __str__(self) -> str:
        """``01-Projects/JERRY.md > Setup > Windows (L10-L20)``."""
        where = " > ".join((self.note_path, *self.heading_path))
        return f"{where} (L{self.start_line}-L{self.end_line})"


@dataclass(frozen=True, slots=True)
class Hit:
    """One search result, ready to show."""

    chunk_id: str
    note_id: str
    citation: Citation
    """Always the full chunk's range, also when ``truncated``."""
    covered_headings: tuple[HeadingPath, ...]
    text: str
    """``Chunk.text``, or a prefix of it when ``truncated``."""
    token_count: int
    """Count of ``text`` as returned (after truncation)."""
    score: float
    """Higher is better. hybrid: RRF score; fts: negated BM25; vector: cosine.
    Not comparable across modes."""
    fts_rank: int | None
    """1-based rank in the FTS list, ``None`` if absent from it or not consulted."""
    vector_rank: int | None
    truncated: bool


@dataclass(frozen=True, slots=True)
class SearchResult:
    """Everything one query returned."""

    query: str
    mode: SearchMode
    hits: tuple[Hit, ...]
    token_count: int
    """Sum of ``hit.token_count``; never above ``token_budget``."""
    token_budget: int | None
    """``None`` means unlimited."""
    truncated: bool
    """True if any hit is truncated."""
    embedder_id: str


@dataclass(frozen=True, slots=True)
class GoldenLabel:
    """A relevant location. ``heading`` ``None`` means any chunk of the note."""

    note: str
    heading: HeadingPath | None


@dataclass(frozen=True, slots=True)
class GoldenRow:
    """One line of ``evals/golden.jsonl``. See ``evals/SCHEMA.md``."""

    id: str
    question: str
    relevant: tuple[GoldenLabel, ...]
    category: GoldenCategory
    split: GoldenSplit


class TokenCounter(Protocol):
    """Counts tokens. Must be deterministic, offline and never decrease as text is appended."""

    @property
    def name(self) -> str: ...

    def count(self, text: str) -> int: ...


class Embedder(Protocol):
    """Turns text into vectors.

    Both methods return ``float32``; every vector is L2-normalised, or all zeros when the text
    has no features. ``embedder_id`` must change whenever output for the same text could change:
    the index is rebuilt when it does.
    """

    @property
    def embedder_id(self) -> str: ...

    @property
    def dim(self) -> int: ...

    def embed_documents(self, texts: Sequence[str]) -> FloatMatrix:
        """Shape ``(len(texts), dim)``, also for an empty sequence."""
        ...

    def embed_query(self, text: str) -> FloatMatrix:
        """Shape ``(dim,)``."""
        ...


class Reranker(Protocol):
    """Scores how well each passage answers a query (higher is better). See ADR-0013.

    Must return one finite float per text, in input order, and be deterministic for the same
    input. ``reranker_id`` names the model, so results can record which one ran.
    """

    @property
    def reranker_id(self) -> str: ...

    def score(self, query: str, texts: Sequence[str]) -> list[float]: ...
