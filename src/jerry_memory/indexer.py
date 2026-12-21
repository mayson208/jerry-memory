"""Find notes and keep the index in step with the vault (ADR-0001, ADR-0002)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .store import Store
from .types import Embedder, SyncReport, TokenCounter


@dataclass(frozen=True, slots=True)
class Discovery:
    """Notes on disk. Both tuples hold sorted note ids and are disjoint."""

    included: tuple[str, ...]
    excluded: tuple[str, ...]
    """In scope by location but matched by ``.memoryignore``. Their content is never read."""


def discover_notes(vault_root: Path) -> Discovery:
    """List notes: files ending in ``.md`` (exactly, lowercase) directly in the root, and at any
    depth under top-level directories matching ``config.NOTE_DIR_PATTERN``. Names starting with
    ``.`` and symlinks (files or directories) are skipped.

    ``.memoryignore`` in the root, if present: UTF-8, one pattern per line, stripped; blank lines
    and lines starting with ``#`` are skipped. A pattern ending in ``/`` excludes every path that
    starts with it; any other is ``fnmatch.fnmatchcase(path, pattern)`` against the
    vault-relative POSIX path with its ``.md`` (so ``*`` also crosses ``/``). No negation.
    """
    raise NotImplementedError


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
    raise NotImplementedError
