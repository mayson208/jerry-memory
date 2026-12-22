"""SQLite persistence (ADR-0002). The only module that contains SQL."""

from __future__ import annotations

import json
import sqlite3
from collections.abc import Collection, Iterator, Sequence
from contextlib import AbstractContextManager, contextmanager
from importlib import resources
from pathlib import Path
from types import TracebackType
from typing import Any

import numpy as np

from .config import SCHEMA_VERSION
from .types import Chunk, FileState, FloatMatrix, Link, Note, WikiLink

_CHUNK_COLUMNS = (
    "chunk_id, note_id, heading_path, covered_headings, ordinal, text, start_line, end_line,"
    " token_count"
)
_LINK_COLUMNS = "source, line, raw, path, anchor, alias, is_embed, target, status"


def _primary_code(error: sqlite3.Error) -> int:
    """SQLite's primary result code, without the extended bits."""
    code: int = getattr(error, "sqlite_errorcode", 0)
    return code & 0xFF


def _chunk(row: tuple[Any, ...]) -> Chunk:
    chunk_id, note_id, heading_path, covered, *rest = row
    return Chunk(
        chunk_id,
        note_id,
        tuple(json.loads(heading_path)),
        tuple(tuple(path) for path in json.loads(covered)),
        *rest,
    )


def _link(row: tuple[Any, ...]) -> Link:
    source, line, raw, path, anchor, alias, is_embed, target, status = row
    link = WikiLink(source, line, raw, path, anchor, alias, bool(is_embed))
    return Link(link, target, status)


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
        self._meta = {
            "schema_version": str(SCHEMA_VERSION),
            "embedder_id": embedder_id,
            "dim": str(dim),
        }
        self._dim = dim
        self.rebuilt = False
        db_path.parent.mkdir(parents=True, exist_ok=True)
        self._db = self._connect(db_path)
        try:
            self._prepare()
        except sqlite3.DatabaseError as error:
            self._db.close()
            if _primary_code(error) not in (sqlite3.SQLITE_NOTADB, sqlite3.SQLITE_CORRUPT):
                raise  # for example locked: the file itself is fine
            db_path.unlink()
            db_path.with_name(db_path.name + "-journal").unlink(missing_ok=True)
            self._db = self._connect(db_path)
            self._prepare()
        except BaseException:
            self._db.close()
            raise

    @staticmethod
    def _connect(db_path: Path) -> sqlite3.Connection:
        # autocommit=True: transactions are only the ones this class begins.
        db = sqlite3.connect(db_path, autocommit=True)
        db.execute("PRAGMA foreign_keys = ON")
        db.execute("PRAGMA busy_timeout = 5000")
        return db

    def _prepare(self) -> None:
        """Rebuild the schema unless ``meta`` is exactly what this store expects."""
        if self._read_meta() == self._meta:
            return
        self._db.execute("PRAGMA foreign_keys = OFF")  # has no effect inside a transaction
        with self.transaction():
            # Another process may have rebuilt it while this one waited for the lock.
            if self._read_meta() != self._meta:
                self._drop_everything()
                schema = resources.files(__package__).joinpath("schema.sql")
                self._db.executescript(schema.read_text("utf-8"))
                self._db.executemany("INSERT INTO meta VALUES (?, ?)", self._meta.items())
                self.rebuilt = True
        self._db.execute("PRAGMA foreign_keys = ON")

    def _read_meta(self) -> dict[str, str]:
        try:
            return dict(self._db.execute("SELECT key, value FROM meta"))
        except sqlite3.OperationalError as error:
            if _primary_code(error) == sqlite3.SQLITE_ERROR:  # no such table or column
                return {}
            raise

    def _drop_everything(self) -> None:
        # Virtual tables first: dropping one also drops its shadow tables.
        for pattern in ("CREATE VIRTUAL TABLE%", "CREATE TABLE%"):
            names = self._db.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'"
                " AND name NOT LIKE 'sqlite!_%' ESCAPE '!' AND sql LIKE ?",
                (pattern,),
            ).fetchall()
            for (name,) in names:
                quoted = name.replace('"', '""')
                self._db.execute(f'DROP TABLE "{quoted}"')

    def __enter__(self) -> Store:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()

    def close(self) -> None:
        """Close the connection. Idempotent."""
        self._db.close()

    def transaction(self) -> AbstractContextManager[None]:
        """``BEGIN IMMEDIATE``; commit on success, roll back on any exception. Not nestable.
        Every writing method below must be called inside one."""
        return self._transaction()

    @contextmanager
    def _transaction(self) -> Iterator[None]:
        self._db.execute("BEGIN IMMEDIATE")
        try:
            yield
            self._db.execute("COMMIT")
        except BaseException:
            if self._db.in_transaction:  # SQLite rolls back by itself after some errors
                self._db.execute("ROLLBACK")
            raise

    def _write(self, sql: str, rows: Sequence[tuple[Any, ...]]) -> None:
        if not self._db.in_transaction:
            raise RuntimeError("writes must happen inside Store.transaction()")
        self._db.executemany(sql, rows)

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
        if vectors.shape != (len(chunks), self._dim):
            raise ValueError(
                f"vectors have shape {vectors.shape}, expected {(len(chunks), self._dim)}"
            )
        self.delete_note(note.note_id)
        self._write(
            "INSERT INTO notes (note_id, title, tags, aliases, content_hash, mtime_ns, size)"
            " VALUES (?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    note.note_id,
                    note.title,
                    json.dumps(note.tags),
                    json.dumps(note.aliases),
                    state.content_hash,
                    state.mtime_ns,
                    state.size,
                )
            ],
        )
        self._write(
            f"INSERT INTO chunks ({_CHUNK_COLUMNS}) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    chunk.chunk_id,
                    chunk.note_id,
                    json.dumps(chunk.heading_path, ensure_ascii=False),
                    json.dumps(chunk.covered_headings, ensure_ascii=False),
                    chunk.ordinal,
                    chunk.text,
                    chunk.start_line,
                    chunk.end_line,
                    chunk.token_count,
                )
                for chunk in chunks
            ],
        )
        self._write(
            "INSERT INTO vectors (chunk_id, embedding) VALUES (?, ?)",
            [
                (chunk.chunk_id, row.astype("<f4").tobytes())
                for chunk, row in zip(chunks, vectors, strict=True)
            ],
        )
        self.replace_links(note.note_id, links)

    def set_file_state(self, note_id: str, state: FileState) -> None:
        """Record a new state for a note whose content did not change."""
        self._write(
            "UPDATE notes SET mtime_ns = ?, size = ?, content_hash = ? WHERE note_id = ?",
            [(state.mtime_ns, state.size, state.content_hash, note_id)],
        )

    def delete_note(self, note_id: str) -> None:
        """Remove a note and everything it owns. Unknown ids are ignored."""
        self._write("DELETE FROM notes WHERE note_id = ?", [(note_id,)])

    def replace_links(self, source: str, links: Sequence[Link]) -> None:
        """Replace the outgoing links of one note."""
        self._write("DELETE FROM links WHERE source = ?", [(source,)])
        self._write(
            f"INSERT INTO links (ordinal, {_LINK_COLUMNS}) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    ordinal,
                    source,
                    item.link.line,
                    item.link.raw,
                    item.link.path,
                    item.link.anchor,
                    item.link.alias,
                    int(item.link.is_embed),
                    item.target,
                    item.status,
                )
                for ordinal, item in enumerate(links)
            ],
        )

    # Reads

    def file_states(self) -> dict[str, FileState]:
        """Every indexed note id with its recorded state."""
        rows = self._db.execute("SELECT note_id, mtime_ns, size, content_hash FROM notes")
        return {note_id: FileState(*state) for note_id, *state in rows}

    def links(self, *, source: str | None = None, target: str | None = None) -> list[Link]:
        """Links filtered by either end (both ``None``: all), ordered by source, then document
        order."""
        rows = self._db.execute(
            f"SELECT {_LINK_COLUMNS} FROM links"
            " WHERE (:source IS NULL OR source = :source)"
            " AND (:target IS NULL OR target = :target) ORDER BY source, ordinal",
            {"source": source, "target": target},
        )
        return [_link(row) for row in rows]

    def chunks(self, note_id: str | None = None) -> list[Chunk]:
        """All chunks, or one note's, ordered by note id, then start line."""
        rows = self._db.execute(
            f"SELECT {_CHUNK_COLUMNS} FROM chunks"
            " WHERE :note_id IS NULL OR note_id = :note_id ORDER BY note_id, start_line",
            {"note_id": note_id},
        )
        return [_chunk(row) for row in rows]

    def get_chunks(self, chunk_ids: Collection[str]) -> dict[str, Chunk]:
        """Chunks by id. Unknown ids are absent from the result."""
        rows = self._db.execute(
            f"SELECT {_CHUNK_COLUMNS} FROM chunks"
            " WHERE chunk_id IN (SELECT value FROM json_each(?))",
            (json.dumps(list(chunk_ids)),),
        )
        return {chunk.chunk_id: chunk for chunk in map(_chunk, rows)}

    def fts_search(self, match: str, limit: int) -> list[tuple[str, float]]:
        """``(chunk_id, -bm25)`` best first, ties by chunk id. ``match`` must come from
        ``search.fts_query``; an empty one gives ``[]``."""
        if not match:
            return []
        return self._db.execute(
            "SELECT chunks.chunk_id, -bm25(chunks_fts) AS score"
            " FROM chunks_fts JOIN chunks ON chunks.id = chunks_fts.rowid"
            " WHERE chunks_fts MATCH ? ORDER BY score DESC, chunks.chunk_id LIMIT ?",
            (match, limit),
        ).fetchall()

    def vectors(self) -> tuple[list[str], FloatMatrix]:
        """All chunk ids (sorted) and their vectors as rows of an ``(n, dim)`` matrix."""
        rows = self._db.execute(
            "SELECT chunk_id, embedding FROM vectors ORDER BY chunk_id"
        ).fetchall()
        matrix = np.frombuffer(b"".join(blob for _, blob in rows), dtype="<f4")
        return [chunk_id for chunk_id, _ in rows], matrix.astype(np.float32).reshape(
            len(rows), self._dim
        )
