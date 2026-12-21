"""Find notes and keep the index in step with the vault (ADR-0001, ADR-0002)."""

from __future__ import annotations

import os
import re
from collections import defaultdict
from collections.abc import Iterator
from dataclasses import dataclass
from fnmatch import fnmatchcase
from pathlib import Path

from .chunker import chunk_note, parse_note
from .config import IGNORE_FILE, NOTE_DIR_PATTERN
from .links import extract_links, resolve_links
from .store import Store
from .types import Embedder, FileState, Link, SyncReport, TokenCounter


@dataclass(frozen=True, slots=True)
class Discovery:
    """Notes on disk. Both tuples hold sorted note ids and are disjoint."""

    included: tuple[str, ...]
    excluded: tuple[str, ...]
    """In scope by location but matched by ``.memoryignore``. Their content is never read."""


def _walk(folder: Path, prefix: str) -> Iterator[str]:
    """Vault-relative POSIX paths of the notes in ``folder``; the root has an empty prefix."""
    with os.scandir(folder) as entries:
        for entry in entries:
            if entry.name.startswith(".") or entry.is_symlink() or entry.is_junction():
                continue
            if entry.is_dir(follow_symlinks=False):
                if prefix or re.fullmatch(NOTE_DIR_PATTERN, entry.name):
                    yield from _walk(folder / entry.name, f"{prefix}{entry.name}/")
            elif entry.name.endswith(".md"):
                yield prefix + entry.name


def _ignore_patterns(vault_root: Path) -> list[str]:
    try:
        text = (vault_root / IGNORE_FILE).read_text("utf-8-sig")
    except FileNotFoundError:
        return []
    lines = (line.strip() for line in text.splitlines())
    return [line for line in lines if line and not line.startswith("#")]


def _is_ignored(path: str, patterns: list[str]) -> bool:
    return any(
        path.startswith(pattern) if pattern.endswith("/") else fnmatchcase(path, pattern)
        for pattern in patterns
    )


def discover_notes(vault_root: Path) -> Discovery:
    """List notes: files ending in ``.md`` (exactly, lowercase) directly in the root, and at any
    depth under top-level directories matching ``config.NOTE_DIR_PATTERN``. Names starting with
    ``.`` and symlinks (files or directories) are skipped.

    ``.memoryignore`` in the root, if present: UTF-8, one pattern per line, stripped; blank lines
    and lines starting with ``#`` are skipped. A pattern ending in ``/`` excludes every path that
    starts with it; any other is ``fnmatch.fnmatchcase(path, pattern)`` against the
    vault-relative POSIX path with its ``.md`` (so ``*`` also crosses ``/``). No negation.
    """
    patterns = _ignore_patterns(vault_root)
    included: list[str] = []
    excluded: list[str] = []
    for path in _walk(vault_root, ""):
        found = excluded if _is_ignored(path, patterns) else included
        found.append(path.removesuffix(".md"))
    return Discovery(tuple(sorted(included)), tuple(sorted(excluded)))


def sync_index(
    vault_root: Path,
    store: Store,
    embedder: Embedder,
    counter: TokenCounter,
    *,
    force: bool = False,
) -> SyncReport:
    """Make the index equal to what a rebuild from scratch would give, in one transaction.

    1. Discover. Indexed notes no longer included are deleted.
    2. A note whose mtime and size match its ``FileState`` is unchanged and not read, unless
       ``force``. Otherwise read it; if the content hash matches, only record the new state (it
       still counts as unchanged). Else parse, chunk, embed and store it.
    3. Re-resolve the links of **every** note against the current note sets, because adding or
       removing one note can change where another note's links go. Write only what differs.

    A note that vanishes before it is read counts as removed (or is ignored if it was never
    indexed). One that cannot be read goes to ``errors`` and keeps its old rows. When nothing
    changed, nothing is written. ``force`` re-reads every file; it does not re-embed notes whose
    hash is unchanged (deleting ``.memory/`` does that).
    """
    with store.transaction():
        return _sync(vault_root, store, embedder, counter, force)


def _sync(
    vault_root: Path, store: Store, embedder: Embedder, counter: TokenCounter, force: bool
) -> SyncReport:
    found = discover_notes(vault_root)
    known = store.file_states()
    added: list[str] = []
    updated: list[str] = []
    errors: list[str] = []
    removed = set(known) - set(found.included)
    unchanged = 0
    for note_id in found.included:
        old = known.get(note_id)
        path = vault_root / f"{note_id}.md"
        try:
            # Stat before reading: an edit in between then shows up in the next sync.
            stat = path.stat()
            if old and not force and (old.mtime_ns, old.size) == (stat.st_mtime_ns, stat.st_size):
                unchanged += 1
                continue
            data = path.read_bytes()
        except FileNotFoundError:
            if old:
                removed.add(note_id)
            continue
        except OSError:
            errors.append(note_id)
            continue
        note = parse_note(note_id, data)
        state = FileState(stat.st_mtime_ns, stat.st_size, note.content_hash)
        if old and old.content_hash == note.content_hash:
            unchanged += 1
            if old != state:
                store.set_file_state(note_id, state)
            continue
        chunks = chunk_note(note, counter)
        vectors = embedder.embed_documents([chunk.text for chunk in chunks])
        links = resolve_links(extract_links(note), found.included, found.excluded)
        store.put_note(note, state, chunks, vectors, links)
        (updated if old else added).append(note_id)
    for note_id in removed:
        store.delete_note(note_id)
    _resolve_all_links(store, found.excluded)
    return SyncReport(
        added=tuple(added),
        updated=tuple(updated),
        removed=tuple(sorted(removed)),
        unchanged=unchanged,
        errors=tuple(errors),
    )


def _resolve_all_links(store: Store, excluded: tuple[str, ...]) -> None:
    """Step 3. Targets are the notes now in the index, not the ones found on disk: some of those
    may have been unreadable."""
    indexed = store.file_states().keys()
    by_source: defaultdict[str, list[Link]] = defaultdict(list)
    for item in store.links():
        by_source[item.link.source].append(item)
    for source, old in by_source.items():
        new = resolve_links([item.link for item in old], indexed, excluded)
        if new != old:
            store.replace_links(source, new)
