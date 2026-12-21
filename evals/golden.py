"""Load and validate ``golden.jsonl`` and match its labels (evals/SCHEMA.md)."""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Collection, Iterable, Sequence
from pathlib import Path
from typing import Any, cast, get_args

from jerry_memory.types import (
    Chunk,
    GoldenCategory,
    GoldenLabel,
    GoldenRow,
    GoldenSplit,
    HeadingPath,
    Hit,
)

GOLDEN_PATH = Path(__file__).with_name("golden.jsonl")
CATEGORIES: tuple[str, ...] = get_args(GoldenCategory.__value__)
SPLITS: tuple[str, ...] = get_args(GoldenSplit.__value__)
ANSWERABLE: tuple[str, ...] = tuple(c for c in CATEGORIES if c != "unanswerable")

_ROW_KEYS = {"id", "question", "relevant", "category", "split"}
_ID_RE = re.compile(r"^[a-z0-9-]+$")


class GoldenError(ValueError):
    """The golden file breaks a rule of SCHEMA.md."""


def _label(row_id: str, raw: Any) -> GoldenLabel:
    if not isinstance(raw, dict) or not set(raw) <= {"note", "heading"} or "note" not in raw:
        raise GoldenError(f"{row_id}: label must be an object with 'note' and optional 'heading'")
    note = raw["note"]
    if not isinstance(note, str) or not note or note.endswith(".md"):
        raise GoldenError(f"{row_id}: label note must be a note id without .md: {note!r}")
    heading = raw.get("heading")
    if heading is None:
        return GoldenLabel(note, None)
    if not isinstance(heading, list) or not all(isinstance(h, str) and h for h in heading):
        raise GoldenError(f"{row_id}: heading must be an array of non-empty strings")
    return GoldenLabel(note, tuple(heading))


def parse_row(line: str, line_no: int = 0) -> GoldenRow:
    """Parse and validate one JSONL line."""
    try:
        raw = json.loads(line)
    except json.JSONDecodeError as exc:
        raise GoldenError(f"line {line_no}: invalid JSON: {exc}") from exc
    if not isinstance(raw, dict) or set(raw) != _ROW_KEYS:
        raise GoldenError(f"line {line_no}: keys must be exactly {sorted(_ROW_KEYS)}")
    row_id = raw["id"]
    if not isinstance(row_id, str) or not _ID_RE.match(row_id):
        raise GoldenError(f"line {line_no}: bad id {row_id!r}")
    if not isinstance(raw["question"], str) or not raw["question"].strip():
        raise GoldenError(f"{row_id}: empty question")
    if raw["category"] not in CATEGORIES:
        raise GoldenError(f"{row_id}: bad category {raw['category']!r}")
    if raw["split"] not in SPLITS:
        raise GoldenError(f"{row_id}: bad split {raw['split']!r}")
    if not isinstance(raw["relevant"], list):
        raise GoldenError(f"{row_id}: relevant must be an array")
    labels = tuple(_label(row_id, x) for x in raw["relevant"])
    if (raw["category"] == "unanswerable") != (not labels):
        raise GoldenError(f"{row_id}: relevant is empty exactly when category is unanswerable")
    if raw["category"] == "multihop" and len({lb.note for lb in labels}) < 2:
        raise GoldenError(f"{row_id}: multihop needs labels in at least two notes")
    return GoldenRow(
        id=row_id,
        question=raw["question"],
        relevant=labels,
        category=cast("GoldenCategory", raw["category"]),
        split=cast("GoldenSplit", raw["split"]),
    )


def load_golden(path: Path = GOLDEN_PATH) -> list[GoldenRow]:
    """Read and validate the whole file (UTF-8, no blank lines, unique ids)."""
    text = path.read_text(encoding="utf-8")
    rows: list[GoldenRow] = []
    seen: set[str] = set()
    for no, line in enumerate(text.split("\n")[: -1 if text.endswith("\n") else None], 1):
        row = parse_row(line, no)
        if row.id in seen:
            raise GoldenError(f"duplicate id {row.id}")
        seen.add(row.id)
        rows.append(row)
    return rows


def golden_sha256(path: Path = GOLDEN_PATH) -> str:
    """SHA-256 of the LF-normalised file."""
    data = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def label_matches(label: GoldenLabel, note_id: str, covered: Collection[HeadingPath]) -> bool:
    """SCHEMA.md 'Matching': note equal, and heading absent or one of ``covered_headings``."""
    return label.note == note_id and (label.heading is None or label.heading in covered)


def hit_matches(label: GoldenLabel, hit: Hit) -> bool:
    return label_matches(label, hit.note_id, hit.covered_headings)


def unresolved_labels(
    rows: Iterable[GoldenRow], chunks: Sequence[Chunk]
) -> list[tuple[str, GoldenLabel]]:
    """Labels that match no chunk of the index, with their row ids."""
    bad: list[tuple[str, GoldenLabel]] = []
    for row in rows:
        for label in row.relevant:
            if not any(label_matches(label, c.note_id, c.covered_headings) for c in chunks):
                bad.append((row.id, label))
    return bad
