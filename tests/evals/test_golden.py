"""The golden file itself: format, safety, and that every label still resolves."""

from __future__ import annotations

import fnmatch
import json
import re
from collections import Counter
from pathlib import Path

import pytest

from evals.golden import (
    ANSWERABLE,
    GOLDEN_PATH,
    GoldenError,
    load_golden,
    parse_row,
    unresolved_labels,
)

ROOT = Path(__file__).resolve().parents[2]
ROWS = load_golden()


def _ignored(note_id: str) -> bool:
    path = f"{note_id}.md"
    ignore = ROOT / ".memoryignore"
    for raw in ignore.read_text("utf-8").splitlines() if ignore.exists() else []:
        pat = raw.strip()
        if not pat or pat.startswith("#"):
            continue
        if pat.endswith("/") and path.startswith(pat):
            return True
        if not pat.endswith("/") and fnmatch.fnmatchcase(path, pat):
            return True
    return False


def _heading_paths(text: str) -> set[tuple[str, ...]]:
    """Approximation of chunker headings (H1-H4, fences, title H1 dropped), stdlib only."""
    paths: set[tuple[str, ...]] = {()}
    stack: list[tuple[int, str]] = []
    fence: str | None = None
    title_seen = False
    for line in text.replace("\r\n", "\n").split("\n"):
        m = re.match(r"^\s*(`{3,}|~{3,})", line)
        if m:
            fence = None if fence == m.group(1)[0] else (fence or m.group(1)[0])
            continue
        if fence:
            continue
        h = re.match(r"^ {0,3}(#{1,4})[ \t]+(.+?)(?:[ \t]+#+)?\s*$", line)
        if not h:
            continue
        level, title = len(h.group(1)), h.group(2).strip()
        if level == 1 and not title_seen:
            title_seen = True
            stack = []
            continue
        stack = [s for s in stack if s[0] < level] + [(level, title)]
        paths.add(tuple(t for _, t in stack))
    return paths


def test_golden_file_is_valid_and_sized() -> None:
    assert 36 <= len(ROWS) <= 44
    assert GOLDEN_PATH.read_bytes().count(b"\r") == 0  # LF only, so the sha is stable
    by_split = Counter(r.split for r in ROWS)
    assert abs(by_split["dev"] - by_split["test"]) <= 4
    for split in ("dev", "test"):
        cats = Counter(r.category for r in ROWS if r.split == split)
        assert all(cats[c] >= 2 for c in (*ANSWERABLE, "unanswerable")), (split, cats)


def test_question_texts_are_unique() -> None:
    qs = [r.question for r in ROWS]
    assert len(qs) == len(set(qs))


def test_labels_name_existing_visible_non_sensitive_notes() -> None:
    for row in ROWS:
        for label in row.relevant:
            assert (ROOT / f"{label.note}.md").is_file(), (row.id, label)
            assert not _ignored(label.note), (row.id, label, ".memoryignore hides it")
            assert "API-Key" not in label.note and not label.note.startswith("03-People"), row.id
            assert not label.note.startswith("06-Sessions"), (row.id, "sessions hold personal data")


def test_questions_quote_no_secrets() -> None:
    secret = re.compile(r"(sk-[A-Za-z0-9]{8,}|[A-Za-z0-9_]{20,}key|password\s*[:=])", re.I)
    for row in ROWS:
        assert not secret.search(row.question), row.id


def test_labelled_headings_exist_in_the_note_source() -> None:
    """Pre-engine approximation of the resolution guard (typos, renames). The real one is below."""
    cache: dict[str, set[tuple[str, ...]]] = {}
    for row in ROWS:
        for label in row.relevant:
            if label.heading is None:
                continue
            paths = cache.setdefault(
                label.note, _heading_paths((ROOT / f"{label.note}.md").read_text("utf-8"))
            )
            assert tuple(label.heading) in paths, f"{row.id}: heading not found: {label}"


def test_every_label_resolves_to_a_chunk() -> None:
    """Guard (a): a fresh chunking of the vault must contain every labelled location."""
    from jerry_memory.chunker import chunk_note, parse_note
    from jerry_memory.indexer import discover_notes
    from jerry_memory.tokens import ApproxTokenCounter

    try:
        counter = ApproxTokenCounter()
        included = discover_notes(ROOT).included
        chunks = [
            c
            for nid in included
            for c in chunk_note(parse_note(nid, (ROOT / f"{nid}.md").read_bytes()), counter)
        ]
    except NotImplementedError as exc:  # Backend (P1) has not landed; nothing else may skip
        pytest.skip(f"engine not implemented yet (P1): {exc!r}")
    bad = unresolved_labels(ROWS, chunks)
    assert not bad, "\n".join(f"row {rid}: unresolved label {lb}" for rid, lb in bad)


# --- the validator itself (so a lax loader cannot hide a bad file) ------------------------------


def _line(**over: object) -> str:
    row: dict[str, object] = {
        "id": "ok-1",
        "question": "q?",
        "relevant": [{"note": "a/b", "heading": ["H"]}],
        "category": "lookup",
        "split": "dev",
    }
    row.update(over)
    return json.dumps(row)


def test_parse_row_accepts_a_good_row() -> None:
    row = parse_row(_line())
    assert row.relevant[0].heading == ("H",)
    assert parse_row(_line(relevant=[{"note": "a/b"}])).relevant[0].heading is None
    assert parse_row(_line(relevant=[{"note": "a/b", "heading": []}])).relevant[0].heading == ()


@pytest.mark.parametrize(
    "bad",
    [
        _line(extra=1),
        _line(id="Bad_Id"),
        _line(question="  "),
        _line(category="other"),
        _line(split="train"),
        _line(relevant=[]),  # answerable without labels
        _line(category="unanswerable"),  # unanswerable with labels
        _line(category="multihop"),  # one note only
        _line(relevant=[{"note": "a/b.md"}]),
        _line(relevant=[{"note": "a/b", "heading": "H"}]),
        _line(relevant=[{"note": "a/b", "extra": 1}]),
        "{not json",
    ],
)
def test_parse_row_rejects(bad: str) -> None:
    with pytest.raises(GoldenError):
        parse_row(bad)
