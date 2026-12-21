"""SQLite persistence (ADR-0002). The only module that contains SQL."""

from __future__ import annotations

from collections.abc import Collection, Sequence
from contextlib import AbstractContextManager
from pathlib import Path
from types import TracebackType

from .types import Chunk, FileState, FloatMatrix, Link, Note


class Store:
    """One open index. Not thread-safe: use one instance per thread."""

    rebuilt: bool
    """True if opening created the index or threw an old one away."""

    def __init__(self, db_path: Path, embedder_id: str, dim: int) -> None:
        """Open ``db_path``, creating parent directories and running ``schema.sql`` (read with
        ``importlib.resources``) if new.

        If the ``meta`` rows differ from ``config.SCHEMA_VERSION``, ``embedder_id`` or ``dim``,
        or are missing, drop everything and recreate it over the open connection: Windows cannot
        delete a file that another process has open. If the file is not a database, delete it
        and start over.
        """
        raise NotImplementedError

    def __enter__(self) -> Store:
        raise NotImplementedError

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        raise NotImplementedError

    def close(self) -> None:
        """Close the connection. Idempotent."""
        raise NotImplementedError

    def transaction(self) -> AbstractContextManager[None]:
        """``BEGIN IMMEDIATE``; commit on success, roll back on any exception. Not nestable.
        Every writing method below must be called inside one."""
        raise NotImplementedError

    # Writes

    def put_note(
        self,
        note: Note,
        state: FileState,
        chunks: Sequence[Chunk],
        vectors: FloatMatrix,
        links: Sequence[Link],
    ) -> None:
        """Insert a note, replacing all its previous rows. Row i of ``vectors`` belongs to
        ``chunks[i]``; a shape other than ``(len(chunks), dim)`` raises ``ValueError``."""
        raise NotImplementedError

    def set_file_state(self, note_id: str, state: FileState) -> None:
        """Record a new state for a note whose content did not change."""
        raise NotImplementedError

    def delete_note(self, note_id: str) -> None:
        """Remove a note and everything it owns. Unknown ids are ignored."""
        raise NotImplementedError

    def replace_links(self, source: str, links: Sequence[Link]) -> None:
        """Replace the outgoing links of one note."""
        raise NotImplementedError

    # Reads

    def file_states(self) -> dict[str, FileState]:
        """Every indexed note id with its recorded state."""
        raise NotImplementedError

    def links(self, *, source: str | None = None, target: str | None = None) -> list[Link]:
        """Links filtered by either end (both ``None``: all), ordered by source, then document
        order."""
        raise NotImplementedError

    def chunks(self, note_id: str | None = None) -> list[Chunk]:
        """All chunks, or one note's, ordered by note id, then start line."""
        raise NotImplementedError

    def get_chunks(self, chunk_ids: Collection[str]) -> dict[str, Chunk]:
        """Chunks by id. Unknown ids are absent from the result."""
        raise NotImplementedError

    def fts_search(self, match: str, limit: int) -> list[tuple[str, float]]:
        """``(chunk_id, -bm25)`` best first, ties by chunk id. ``match`` must come from
        ``search.fts_query``; an empty one gives ``[]``."""
        raise NotImplementedError

    def vectors(self) -> tuple[list[str], FloatMatrix]:
        """All chunk ids (sorted) and their vectors as rows of an ``(n, dim)`` matrix."""
        raise NotImplementedError
