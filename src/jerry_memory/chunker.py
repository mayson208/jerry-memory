"""Parse notes and split them into heading-based chunks (ADR-0003).

Terms used below. *Lines* are ``text.split("\\n")`` without the empty last item a final newline
leaves (never ``splitlines``, which also cuts at form feeds and other characters). *Blank* means
``line.strip() == ""``. *Fence*: opened by a line whose first non-blank characters are three or
more backticks or tildes (a backtick fence's info string has no backtick), at any indentation;
closed by a line holding only a run of the same character at least as long; an unclosed fence
runs to the end of the note. *Heading*: outside fences and frontmatter, up to three spaces, 1-4
``#``, space or tab, non-empty text; an optional closing run of ``#`` preceded by whitespace is
dropped and the text stripped. Setext headings, H5, H6 and ``#tag`` are body text.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from collections.abc import Iterable, Iterator
from dataclasses import dataclass

import yaml

from .config import MAX_CHUNK_TOKENS, MIN_CHUNK_TOKENS
from .types import Chunk, HeadingPath, Note, TokenCounter

_FENCE = re.compile(r"\s*(`{3,}|~{3,})(.*)", re.DOTALL)
_HEADING = re.compile(r" {0,3}(#{1,4})([ \t].*)", re.DOTALL)
_CLOSING_HASHES = re.compile(r"\s#+\s*\Z")


@dataclass(frozen=True, slots=True)
class _Heading:
    index: int
    level: int
    path: HeadingPath


@dataclass(frozen=True, slots=True)
class _Section:
    path: HeadingPath
    start: int
    """Heading line, or first non-blank line of the preamble."""
    body_from: int
    """Where the body may start: after the heading line."""
    end: int
    """Last non-blank line, inclusive; ``start`` when only a heading is left."""
    empty: bool


@dataclass(frozen=True, slots=True)
class _Part:
    """A chunk in the making. Indexes are 0-based and inclusive."""

    path: HeadingPath
    start: int
    body_from: int
    end: int


def split_lines(text: str) -> list[str]:
    """Lines as defined in the module docstring."""
    lines = text.split("\n")
    if lines[-1] == "":
        lines.pop()
    return lines


def find_fences(lines: list[str], start: int) -> list[tuple[int, int]]:
    """0-based inclusive line spans of the code fences from line ``start`` on."""
    spans = []
    marker, opened = "", 0
    for i in range(start, len(lines)):
        if marker:
            line = lines[i].strip()
            if len(line) >= len(marker) and not line.strip(marker[0]):
                spans.append((opened, i))
                marker = ""
        elif (match := _FENCE.match(lines[i])) and not (match[1][0] == "`" and "`" in match[2]):
            marker, opened = match[1], i
    if marker:
        spans.append((opened, len(lines) - 1))
    return spans


def _raw_headings(lines: list[str], start: int) -> Iterator[tuple[int, int, str]]:
    """``(line index, level, text)`` of every heading from line ``start`` on."""
    fenced = {i for first, last in find_fences(lines, start) for i in range(first, last + 1)}
    for i in range(start, len(lines)):
        if i in fenced or not (match := _HEADING.fullmatch(lines[i])):
            continue
        if text := _CLOSING_HASHES.sub("", match[2]).strip():
            yield i, len(match[1]), text


def _headings(lines: list[str], start: int) -> list[_Heading]:
    found = []
    open_headings: list[tuple[int, str]] = []
    title_seen = False
    for index, level, text in _raw_headings(lines, start):
        open_headings = [h for h in open_headings if h[0] < level]
        if level == 1 and not title_seen:
            title_seen = True
        else:
            open_headings.append((level, text))
        found.append(_Heading(index, level, tuple(t for _, t in open_headings)))
    return found


def _strings(items: Iterable[object], strip_hash: bool) -> tuple[str, ...]:
    texts = [str(item).strip() for item in items if item is not None]
    if strip_hash:
        texts = [text.lstrip("#").strip() for text in texts]
    return tuple(dict.fromkeys(text for text in texts if text))


def _frontmatter(lines: list[str]) -> tuple[dict[object, object], int]:
    """The metadata and the 1-based first body line."""
    if not lines or lines[0].rstrip() != "---":
        return {}, 1
    for i in range(1, len(lines)):
        if lines[i].rstrip() in ("---", "..."):
            break
    else:
        return {}, 1
    try:
        data = yaml.safe_load("\n".join(lines[1:i]))
    except Exception:  # PyYAML leaks ValueError, RecursionError and others besides YAMLError
        return {}, 1
    if data is None:
        return {}, i + 2
    return (data, i + 2) if isinstance(data, dict) else ({}, 1)


def normalize_text(data: bytes) -> str:
    """Decode UTF-8 (undecodable bytes become U+FFFD), drop one leading BOM, turn CRLF and lone
    CR into LF. Nothing else changes; in particular trailing whitespace is kept."""
    text = data.decode("utf-8", errors="replace").removeprefix("\ufeff")
    return text.replace("\r\n", "\n").replace("\r", "\n")


def parse_note(note_id: str, data: bytes) -> Note:
    """Build a :class:`Note` from raw file bytes. Never raises on malformed content.

    Frontmatter exists iff line 1 is ``---``, a later line is ``---`` or ``...`` (trailing
    whitespace allowed on both; the first such line closes), and ``yaml.safe_load`` of what lies
    between gives a mapping or nothing. Otherwise the whole file is body.

    ``tags``: a list, or a string split on commas and whitespace. ``aliases``: a list, or a
    string taken as one alias. Items are ``str()``-ed and stripped (tags also of leading ``#``),
    ``None`` and empty items dropped, duplicates removed. Any other type gives ``()``.
    """
    text = normalize_text(data)
    lines = split_lines(text)
    meta, body_start_line = _frontmatter(lines)
    tags, aliases = meta.get("tags"), meta.get("aliases")
    if isinstance(tags, str):
        tags = re.split(r"[,\s]+", tags)
    if isinstance(aliases, str):
        aliases = [aliases]
    titles = (t for _, level, t in _raw_headings(lines, body_start_line - 1) if level == 1)
    return Note(
        note_id=note_id,
        title=next(titles, note_id.rpartition("/")[2]),
        tags=_strings(tags, strip_hash=True) if isinstance(tags, list) else (),
        aliases=_strings(aliases, strip_hash=False) if isinstance(aliases, list) else (),
        text=text,
        body_start_line=body_start_line,
        content_hash=hashlib.sha256(text.encode("utf-8")).hexdigest(),
    )


def make_chunk_id(note_id: str, heading_path: HeadingPath, ordinal: int) -> str:
    """First 16 hex digits of the SHA-256 of the UTF-8 encoding of
    ``json.dumps([note_id, list(heading_path), ordinal], ensure_ascii=False,
    separators=(",", ":"))``."""
    key = json.dumps(
        [note_id, list(heading_path), ordinal], ensure_ascii=False, separators=(",", ":")
    )
    return hashlib.sha256(key.encode("utf-8")).hexdigest()[:16]


def chunk_note(
    note: Note,
    counter: TokenCounter,
    *,
    max_tokens: int = MAX_CHUNK_TOKENS,
    min_tokens: int = MIN_CHUNK_TOKENS,
) -> list[Chunk]:
    """Split a note into chunks in document order. Always returns at least one chunk.

    1. **Sections.** Each heading starts a section that ends before the next heading. Lines
       between the frontmatter and the first heading form a *preamble* section with path ``()``.
       A heading of level L closes all open headings of level >= L; its path is the open
       headings plus itself. The first H1 is the title: its section's path is ``()`` and it
       never appears in a path. Any later H1 does.
    2. **Empty sections** (no non-blank line besides the heading). Dropped if it is the preamble,
       or if the next section's heading is deeper (its breadcrumb carries this one). Otherwise
       kept, with an empty body.
    3. **Breadcrumb** = ``" > ".join((note.title, *heading_path))``. **Body** = the verbatim
       lines of the range from first to last non-blank line, without the section's own heading
       line. **Text** = breadcrumb + ``"\\n\\n"`` + body, or just the breadcrumb if the body is
       empty. ``start_line`` is the heading line (first body line for a preamble or a
       continuation part); ``end_line`` is the last non-blank line.
    4. **Merge.** Sections are taken in order. One whose verbatim lines (own heading included,
       outer blank lines excluded) count fewer than ``min_tokens`` is merged into the previous
       chunk P, if there is one, when P's parent path (``P.heading_path[:-1]``) is a prefix of
       the section's path, the section's path is at least as long as P's, and the merged text
       counts at most ``max_tokens``. Merging extends P's range to the section's last line, so
       every line between, headings included, is verbatim in P's body. Otherwise it stands
       alone.
    5. **Split.** A section whose text exceeds ``max_tokens`` is cut into units: a unit is a
       fence, or a run of non-blank lines outside fences. (A fence is a unit of its own even with
       no blank line around it.) A unit that together with the breadcrumb exceeds ``max_tokens``
       is replaced by runs of its lines, each taken greedily as long as breadcrumb + run fits.
       Units are then packed greedily: the next one joins the current part while breadcrumb +
       the verbatim lines from the part's first to the unit's last fit. A line is never cut, so
       a single long line (or table row) may exceed ``max_tokens``. All parts keep the
       breadcrumb and heading path; ordinals tell them apart. A later tiny section may merge
       into the last part.
    6. A note with no section left gives one chunk: path ``()``, text = title, lines 1 to
       ``max(1, number of lines)``.
    """
    splitter = _Splitter(note, counter, max_tokens)
    parts: list[_Part] = []
    for section in splitter.sections():
        if parts and splitter.verbatim_count(section) < min_tokens:
            previous = parts[-1]
            parent = previous.path[:-1]
            merged = _Part(previous.path, previous.start, previous.body_from, section.end)
            if (
                section.path[: len(parent)] == parent
                and len(section.path) >= len(previous.path)
                and splitter.fits(merged)
            ):
                parts[-1] = merged
                continue
        parts += splitter.split(section)
    if not parts:
        text = note.title
        last_line = max(1, len(splitter.lines))
        chunk_id = make_chunk_id(note.note_id, (), 0)
        return [
            Chunk(chunk_id, note.note_id, (), ((),), 0, text, 1, last_line, counter.count(text))
        ]
    return splitter.chunks(parts)


class _Splitter:
    """The lines of one note, with the helpers :func:`chunk_note` needs on them."""

    def __init__(self, note: Note, counter: TokenCounter, max_tokens: int) -> None:
        self.note = note
        self.counter = counter
        self.max_tokens = max_tokens
        self.lines = split_lines(note.text)
        self.body_start = note.body_start_line - 1
        self.headings = _headings(self.lines, self.body_start)
        self.fences = dict(find_fences(self.lines, self.body_start))

    def sections(self) -> list[_Section]:
        """Steps 1 and 2: the sections that survive."""
        found = []
        first_heading = self.headings[0].index if self.headings else len(self.lines)
        filled = self._filled(self.body_start, first_heading)
        if filled:
            found.append(_Section((), filled[0], filled[0], filled[-1], False))
        for i, heading in enumerate(self.headings):
            following = self.headings[i + 1] if i + 1 < len(self.headings) else None
            stop = following.index if following else len(self.lines)
            filled = self._filled(heading.index + 1, stop)
            if not filled and following and following.level > heading.level:
                continue
            end = filled[-1] if filled else heading.index
            found.append(_Section(heading.path, heading.index, heading.index + 1, end, not filled))
        return found

    def verbatim_count(self, section: _Section) -> int:
        return self.counter.count("\n".join(self.lines[section.start : section.end + 1]))

    def text(self, part: _Part) -> str:
        """Step 3: breadcrumb and body."""
        breadcrumb = " > ".join((self.note.title, *part.path))
        filled = self._filled(part.body_from, part.end + 1)
        if not filled:
            return breadcrumb
        return breadcrumb + "\n\n" + "\n".join(self.lines[filled[0] : filled[-1] + 1])

    def fits(self, part: _Part) -> bool:
        return self.counter.count(self.text(part)) <= self.max_tokens

    def split(self, section: _Section) -> list[_Part]:
        """Step 5: the section as one part, or as several if it is too long."""
        whole = _Part(section.path, section.start, section.body_from, section.end)
        if section.empty or self.fits(whole):
            return [whole]
        parts: list[_Part] = []
        for first, last in self._units(section):
            if parts:
                current = parts[-1]
                longer = _Part(current.path, current.start, current.body_from, last)
                if self.fits(longer):
                    parts[-1] = longer
                    continue
                parts.append(_Part(section.path, first, first, last))
            else:
                parts.append(_Part(section.path, section.start, first, last))
        return parts

    def chunks(self, parts: list[_Part]) -> list[Chunk]:
        made = []
        ordinals: Counter[HeadingPath] = Counter()
        for part in parts:
            ordinal = ordinals[part.path]
            ordinals[part.path] += 1
            later = (h.path for h in self.headings if part.start < h.index <= part.end)
            text = self.text(part)
            made.append(
                Chunk(
                    chunk_id=make_chunk_id(self.note.note_id, part.path, ordinal),
                    note_id=self.note.note_id,
                    heading_path=part.path,
                    covered_headings=tuple(dict.fromkeys((part.path, *later))),
                    ordinal=ordinal,
                    text=text,
                    start_line=part.start + 1,
                    end_line=part.end + 1,
                    token_count=self.counter.count(text),
                )
            )
        return made

    def _filled(self, start: int, stop: int) -> list[int]:
        """Indexes of the non-blank lines in ``range(start, stop)``."""
        return [i for i in range(start, stop) if self.lines[i].strip()]

    def _units(self, section: _Section) -> Iterator[tuple[int, int]]:
        """Fences and paragraphs, with the oversized ones cut into runs of lines."""
        for first, last in self._blocks(section):
            if self.fits(_Part(section.path, first, first, last)):
                yield first, last
                continue
            start = end = first
            # Blank lines (only fences have them) never start or end a run.
            for i in self._filled(first + 1, last + 1):
                if not self.fits(_Part(section.path, start, start, i)):
                    yield start, end
                    start = i
                end = i
            yield start, end

    def _blocks(self, section: _Section) -> Iterator[tuple[int, int]]:
        i = section.body_from
        while i <= section.end:
            if i in self.fences:
                last = min(self.fences[i], section.end)
                yield i, last
                i = last + 1
            elif self.lines[i].strip():
                first = i
                while i <= section.end and self.lines[i].strip() and i not in self.fences:
                    i += 1
                yield first, i - 1
            else:
                i += 1
