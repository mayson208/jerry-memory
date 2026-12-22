"""Extract and resolve Obsidian wikilinks (ADR-0004).

Pure functions over strings: the filesystem is never consulted, so Windows' case-insensitive
paths cannot change a result.
"""

from __future__ import annotations

import re
from collections.abc import Collection, Iterable

from .chunker import find_fences, split_lines
from .config import ATTACHMENT_SUFFIXES
from .types import Link, Note, WikiLink

_LINK = re.compile(r"(!?)\[\[([^\[\]]*)\]\]")
_BACKTICKS = re.compile(r"`+")


def _code_spans(line: str) -> list[tuple[int, int]]:
    """Half-open ranges of the inline code spans of one line."""
    runs = [match.span() for match in _BACKTICKS.finditer(line)]
    spans = []
    i = 0
    while i < len(runs):
        start, end = runs[i]
        for j in range(i + 1, len(runs)):
            if runs[j][1] - runs[j][0] == end - start:
                spans.append((start, runs[j][1]))
                i = j
                break
        i += 1
    return spans


def _collapse(path: str) -> str | None:
    """Resolve ``.`` and ``..``; ``None`` if that leaves the vault."""
    parts: list[str] = []
    for part in path.split("/"):
        if part == "..":
            if not parts:
                return None
            parts.pop()
        elif part not in ("", "."):
            parts.append(part)
    return "/".join(parts)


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
    lines = split_lines(note.text)
    start = note.body_start_line - 1
    fenced = {i for first, last in find_fences(lines, start) for i in range(first, last + 1)}
    found = []
    for i in range(start, len(lines)):
        if i in fenced or "[[" not in lines[i]:
            continue
        code = _code_spans(lines[i])
        for match in _LINK.finditer(lines[i]):
            # A link that starts or ends inside a code span is code; one around a span is a link.
            if any(a <= match.start() < b or a < match.end() <= b for a, b in code):
                continue
            target, _, alias = match[2].replace("\\|", "|").partition("|")
            path, _, anchor = target.partition("#")
            path, anchor, alias = path.strip().removesuffix(".md"), anchor.strip(), alias.strip()
            if path or anchor:
                found.append(
                    WikiLink(
                        source=note.note_id,
                        line=i + 1,
                        raw=match[0],
                        path=path,
                        anchor=anchor or None,
                        alias=alias or None,
                        is_embed=bool(match[1]),
                    )
                )
    return found


def resolve_path(path: str, source: str, note_ids: Collection[str]) -> str | None:
    """Return the member of ``note_ids`` that ``path``, written in note ``source``, points at.

    The first match wins:

    1. ``path`` joined to the source note's directory, ``.`` and ``..`` collapsed;
    2. ``path`` taken from the vault root, collapsed the same way;
    3. only if ``path`` has no ``/``: the one note whose last component equals it. Two or more
       such notes are ambiguous and give ``None``.

    A step whose ``..`` leaves the vault does not match. An empty ``path`` is ``source`` itself.
    """
    if not path:
        return source if source in note_ids else None
    folder = source.rpartition("/")[0]
    for candidate in (_collapse(f"{folder}/{path}"), _collapse(path)):
        if candidate is not None and candidate in note_ids:
            return candidate
    if "/" in path:
        return None
    named = [note_id for note_id in note_ids if note_id.rpartition("/")[2] == path]
    return named[0] if len(named) == 1 else None


def resolve_links(
    links: Iterable[WikiLink], note_ids: Collection[str], excluded_ids: Collection[str]
) -> list[Link]:
    """Resolve each link, keeping order.

    A match in ``note_ids`` is ``resolved``. Else an attachment suffix
    (``config.ATTACHMENT_SUFFIXES``) or a match in ``excluded_ids`` is ``excluded``, with target
    ``None``. Else ``dangling``. Anchors are stored but not checked against headings.
    """
    included, excluded = frozenset(note_ids), frozenset(excluded_ids)
    resolved = []
    for link in links:
        target = resolve_path(link.path, link.source, included)
        if target is not None:
            resolved.append(Link(link, target, "resolved"))
        elif (
            link.path.lower().endswith(ATTACHMENT_SUFFIXES)
            or resolve_path(link.path, link.source, excluded) is not None
        ):
            resolved.append(Link(link, None, "excluded"))
        else:
            resolved.append(Link(link, None, "dangling"))
    return resolved
