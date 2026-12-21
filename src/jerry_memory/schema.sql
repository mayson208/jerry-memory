-- jerry-memory index schema, version 1 (ADR-0002). Run once on an empty database.
-- The index is a cache: a mismatch is handled by dropping and rebuilding, never by migration.
-- Every connection must set: PRAGMA foreign_keys = ON; PRAGMA busy_timeout = 5000;

-- Exactly three rows: schema_version, embedder_id, dim.
CREATE TABLE meta (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE TABLE notes (
    note_id      TEXT PRIMARY KEY,           -- vault-relative POSIX path without .md
    title        TEXT NOT NULL,
    tags         TEXT NOT NULL,              -- JSON array of strings
    aliases      TEXT NOT NULL,              -- JSON array of strings
    content_hash TEXT NOT NULL,
    mtime_ns     INTEGER NOT NULL,
    size         INTEGER NOT NULL
);

CREATE TABLE chunks (
    id               INTEGER PRIMARY KEY,    -- FTS rowid; internal, never exposed
    chunk_id         TEXT NOT NULL UNIQUE,
    note_id          TEXT NOT NULL REFERENCES notes (note_id) ON DELETE CASCADE,
    heading_path     TEXT NOT NULL,          -- JSON array of strings
    covered_headings TEXT NOT NULL,          -- JSON array of heading paths
    ordinal          INTEGER NOT NULL,
    text             TEXT NOT NULL,          -- breadcrumb + body
    start_line       INTEGER NOT NULL,
    end_line         INTEGER NOT NULL,
    token_count      INTEGER NOT NULL,
    UNIQUE (note_id, heading_path, ordinal),
    CHECK (start_line >= 1 AND end_line >= start_line)
);

CREATE VIRTUAL TABLE chunks_fts USING fts5 (
    text,
    content = 'chunks',
    content_rowid = 'id',
    tokenize = 'porter unicode61'
);

-- Triggers keep the FTS index in step; code never writes chunks_fts.
-- Rows in chunks are inserted and deleted (also by cascade), never updated or REPLACEd.
CREATE TRIGGER chunks_after_insert AFTER INSERT ON chunks BEGIN
    INSERT INTO chunks_fts (rowid, text) VALUES (new.id, new.text);
END;

CREATE TRIGGER chunks_after_delete AFTER DELETE ON chunks BEGIN
    INSERT INTO chunks_fts (chunks_fts, rowid, text) VALUES ('delete', old.id, old.text);
END;

CREATE TRIGGER chunks_no_update BEFORE UPDATE ON chunks BEGIN
    SELECT RAISE (ABORT, 'chunks rows are immutable: delete and insert');
END;

CREATE TABLE vectors (
    chunk_id  TEXT PRIMARY KEY REFERENCES chunks (chunk_id) ON DELETE CASCADE,
    embedding BLOB NOT NULL                  -- little-endian float32, meta.dim values
);

CREATE TABLE links (
    source   TEXT NOT NULL REFERENCES notes (note_id) ON DELETE CASCADE,
    ordinal  INTEGER NOT NULL,               -- 0-based document order within source
    line     INTEGER NOT NULL,
    raw      TEXT NOT NULL,
    path     TEXT NOT NULL,
    anchor   TEXT,
    alias    TEXT,
    is_embed INTEGER NOT NULL CHECK (is_embed IN (0, 1)),
    target   TEXT,                           -- no foreign key: re-resolved on every sync
    status   TEXT NOT NULL CHECK (status IN ('resolved', 'dangling', 'excluded')),
    PRIMARY KEY (source, ordinal),
    CHECK ((target IS NOT NULL) = (status = 'resolved'))
);

CREATE INDEX links_by_target ON links (target) WHERE target IS NOT NULL;
