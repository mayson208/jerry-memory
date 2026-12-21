"""Chunking by example (ADR-0003, ADR-0005)."""

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any

import pytest

from jerry_memory.chunker import chunk_note, make_chunk_id, normalize_text, parse_note
from jerry_memory.tokens import ApproxTokenCounter
from jerry_memory.types import Chunk

pytestmark = pytest.mark.xfail(strict=False, reason="awaiting P1 implementation")


def chunks_of(text: str, **limits: int) -> list[Chunk]:
    return chunk_note(parse_note("Dir/Name", text.encode("utf-8")), ApproxTokenCounter(), **limits)


def test_token_counter() -> None:
    counter = ApproxTokenCounter()
    assert counter.name == "approx-chars/4"
    assert [counter.count(t) for t in ("", "a", "abcd", "abcde", "éééé")] == [0, 1, 1, 2, 1]


def test_mini_vault_notes(mini_vault: Path, expected_chunks: dict[str, Any]) -> None:
    for want in expected_chunks["notes"]:
        note = parse_note(want["note_id"], (mini_vault / f"{want['note_id']}.md").read_bytes())
        got = asdict(note)
        del got["text"]
        got["tags"], got["aliases"] = list(note.tags), list(note.aliases)
        assert got == want


def test_mini_vault_chunks(mini_vault: Path, expected_chunks: dict[str, Any]) -> None:
    for want in expected_chunks["notes"]:
        note_id = want["note_id"]
        note = parse_note(note_id, (mini_vault / f"{note_id}.md").read_bytes())
        got = []
        for chunk in chunk_note(note, ApproxTokenCounter()):
            row = asdict(chunk)
            row["heading_path"] = list(chunk.heading_path)
            row["covered_headings"] = [list(path) for path in chunk.covered_headings]
            got.append(row)
        assert got == [c for c in expected_chunks["chunks"] if c["note_id"] == note_id]


def test_newline_style_and_bom_do_not_change_anything(mini_vault: Path) -> None:
    crlf = (mini_vault / "01-Projects/Boat-Shed.md").read_bytes()
    lf = crlf.replace(b"\r\n", b"\n")
    assert crlf != lf
    assert normalize_text(b"\xef\xbb\xbfa\r\nb\rc \n") == "a\nb\nc \n"
    assert parse_note("n", crlf) == parse_note("n", lf) == parse_note("n", b"\xef\xbb\xbf" + lf)


def test_chunk_id_is_frozen() -> None:
    assert make_chunk_id("01-Projects/JERRY", ("Setup", "Café"), 0) == "7cd10c0c5b83df68"


def test_ordinals_restart_per_heading_path() -> None:
    chunks = chunks_of("# T\n\n## A\n\none\n\n## B\n\ntwo\n\n## A\n\nthree\n", min_tokens=0)
    assert [(*c.heading_path, c.ordinal) for c in chunks] == [("A", 0), ("B", 0), ("A", 1)]


def test_a_fence_is_never_cut_at_its_blank_line_when_it_fits() -> None:
    fence = "~~~\n# x\n\n" + "y" * 40 + "\n~~~"
    chunks = chunks_of(f"{'a' * 40}\n{fence}\n{'b' * 40}\n", max_tokens=17)
    assert [c.text for c in chunks] == [f"Name\n\n{b}" for b in ("a" * 40, fence, "b" * 40)]


def test_oversized_table_splits_between_rows_and_long_lines_stay_whole() -> None:
    rows = [f"| {i} | {'x' * 30} |" for i in range(6)] + ["| 6 | " + "y" * 200 + " |"]
    chunks = chunks_of("\n".join(rows), max_tokens=25)
    bodies = [c.text.partition("\n\n")[2] for c in chunks]
    assert "\n".join(bodies).split("\n") == rows
    assert bodies[-1] == rows[-1]
    assert all(c.token_count <= 25 for c in chunks[:-1])
    assert [(c.start_line, c.end_line) for c in chunks] == [(1, 2), (3, 4), (5, 6), (7, 7)]


def test_tiny_section_merges_only_below_the_previous_parent() -> None:
    long = "w" * 200
    chunks = chunks_of(f"# T\n\n{long}\n\n## A\n\n### A1\n\n{long}\n\n### A2\n\ntiny\n\n## B\n\nb\n")
    assert [c.heading_path for c in chunks] == [(), ("A", "A1"), ("B",)]
    assert chunks[1].covered_headings == (("A", "A1"), ("A", "A2"))
    assert chunks[1].text.endswith("\n\n### A2\n\ntiny")


def test_heading_syntax() -> None:
    text = "# T ##\n\n#tag\n\n##\n\n    # code\n\n ## Two # words #\n\nbody\n\n##### five\n"
    chunks = chunks_of(text, min_tokens=0)
    assert [c.heading_path for c in chunks] == [(), ("Two # words",)]
    assert chunks[0].text == "T\n\n#tag\n\n##\n\n    # code"


@pytest.mark.parametrize(
    ("front", "tags", "aliases"),
    [
        ("tags: a, b c\naliases: One Two", ("a", "b", "c"), ("One Two",)),
        ("tags: [2024, null, '#x', x]\naliases: [A, A]", ("2024", "x"), ("A",)),
        ("tags: 5\naliases: {a: 1}", (), ()),
        ("", (), ()),
    ],
)
def test_frontmatter(front: str, tags: tuple[str, ...], aliases: tuple[str, ...]) -> None:
    note = parse_note("n", f"---\n{front}\n---\nbody\n".encode())
    assert (note.tags, note.aliases) == (tags, aliases)
    assert note.body_start_line == front.count("\n") + 4


@pytest.mark.parametrize("text", ["---\njust text\n---\n", "---\na: 1\n", "\n---\na: 1\n---\n"])
def test_not_frontmatter(text: str) -> None:
    assert parse_note("n", text.encode()).body_start_line == 1
