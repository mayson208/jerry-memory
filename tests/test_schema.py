"""schema.sql is executable and its constraints and triggers do what ADR-0002 relies on."""

from __future__ import annotations

import sqlite3
from collections.abc import Iterator
from importlib.resources import files

import pytest


@pytest.fixture
def db() -> Iterator[sqlite3.Connection]:
    conn = sqlite3.connect(":memory:")
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(files("jerry_memory").joinpath("schema.sql").read_text("utf-8"))
    conn.execute("INSERT INTO notes VALUES ('A/one', 'One', '[]', '[]', 'h', 1, 1)")
    add_chunk(conn, "c1", 0, "One\n\nThe keeper was lighting [[Lamps]] nightly")
    add_chunk(conn, "c2", 1, "One\n\nBoats and ropes")
    conn.execute("INSERT INTO vectors VALUES ('c1', x'0000803f')")
    conn.execute(
        "INSERT INTO links VALUES ('A/one', 0, 3, '[[Lamps]]', 'Lamps', NULL, NULL, 0, NULL,"
        " 'dangling')"
    )
    yield conn
    conn.close()


def add_chunk(conn: sqlite3.Connection, chunk_id: str, ordinal: int, text: str) -> None:
    conn.execute(
        "INSERT INTO chunks (chunk_id, note_id, heading_path, covered_headings, ordinal, text,"
        " start_line, end_line, token_count) VALUES (?, 'A/one', '[]', '[[]]', ?, ?, 1, 3, 9)",
        (chunk_id, ordinal, text),
    )


def match(conn: sqlite3.Connection, query: str) -> list[str]:
    rows = conn.execute(
        "SELECT c.chunk_id FROM chunks_fts JOIN chunks c ON c.id = chunks_fts.rowid"
        " WHERE chunks_fts MATCH ? ORDER BY bm25(chunks_fts), c.chunk_id",
        (query,),
    )
    return [row[0] for row in rows]


def test_fts_finds_stemmed_words_and_words_inside_wikilinks(db: sqlite3.Connection) -> None:
    assert match(db, '"light"') == ["c1"]
    assert match(db, '"lamp"') == ["c1"]
    assert match(db, '"boat" OR "keeper"') == ["c2", "c1"]


def test_deleting_a_note_cascades_to_every_table_and_to_fts(db: sqlite3.Connection) -> None:
    db.execute("DELETE FROM notes")
    for table in ("chunks", "vectors", "links"):
        assert db.execute(f"SELECT count(*) FROM {table}").fetchone() == (0,)
    assert match(db, '"light" OR "boat"') == []
    db.execute("INSERT INTO chunks_fts (chunks_fts) VALUES ('integrity-check')")


def test_chunks_cannot_be_updated(db: sqlite3.Connection) -> None:
    with pytest.raises(sqlite3.IntegrityError, match="immutable"):
        db.execute("UPDATE chunks SET text = 'x'")


def test_link_target_must_agree_with_status(db: sqlite3.Connection) -> None:
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("UPDATE links SET status = 'resolved'")
    db.execute("UPDATE links SET status = 'resolved', target = 'A/one'")
