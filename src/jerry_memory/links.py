"""Extract and resolve Obsidian wikilinks (ADR-0004).

Pure functions over strings: the filesystem is never consulted, so Windows' case-insensitive
paths cannot change a result.
"""

from __future__ import annotations

from collections.abc import Collection, Iterable

from .types import Link, Note, WikiLink


def extract_links(note: Note) -> list[WikiLink]:
    """All wikilinks and embeds of the body, in document order, duplicates kept.

    Links inside frontmatter, code fences (as defined in ``chunker``) and inline code spans (a
    backtick run up to the next run of equal length on the same line) are ignored. Links in
    headings and tables count.

    A link is ``[[...]]`` on one line with no bracket inside, preceded by ``!`` if an embed.
    ``\\|`` is read as ``|``. The content is split at the first ``|`` into target and alias, then
    the target at the first ``#`` into path and anchor. Every part is stripped; an empty alias
    or anchor is ``None``; one trailing ``.md`` is removed from the path. A link with neither
    path nor anchor is skipped.
    """
    raise NotImplementedError


def resolve_path(path: str, source: str, note_ids: Collection[str]) -> str | None:
    """Return the member of ``note_ids`` that ``path``, written in note ``source``, points at.

    The first match wins:

    1. ``path`` joined to the source note's directory, ``.`` and ``..`` collapsed;
    2. ``path`` taken from the vault root, collapsed the same way;
    3. only if ``path`` has no ``/``: the one note whose last component equals it. Two or more
       such notes are ambiguous and give ``None``.

    A step whose ``..`` leaves the vault does not match. An empty ``path`` is ``source`` itself.
    """
    raise NotImplementedError


def resolve_links(
    links: Iterable[WikiLink], note_ids: Collection[str], excluded_ids: Collection[str]
) -> list[Link]:
    """Resolve each link, keeping order.

    A match in ``note_ids`` is ``resolved``. Else an attachment suffix
    (``config.ATTACHMENT_SUFFIXES``) or a match in ``excluded_ids`` is ``excluded``, with target
    ``None``. Else ``dangling``. Anchors are stored but not checked against headings.
    """
    raise NotImplementedError
