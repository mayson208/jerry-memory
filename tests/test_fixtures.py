"""The fixtures are what the contract tests assume, checked without any engine code."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from jerry_memory.config import MAX_CHUNK_TOKENS
from jerry_memory.types import Citation


def lines_of(vault: Path, note_id: str) -> list[str]:
    text = (vault / f"{note_id}.md").read_bytes().decode("utf-8")
    return text.replace("\r\n", "\n").split("\n")


def test_exactly_one_note_is_crlf_on_disk(mini_vault: Path) -> None:
    """Fails if git or an editor converted line endings (see .gitattributes)."""
    crlf = {p.name for p in mini_vault.rglob("*.md") if b"\r" in p.read_bytes()}
    assert crlf == {"Boat-Shed.md"}
    data = (mini_vault / "01-Projects/Boat-Shed.md").read_bytes()
    assert data.count(b"\n") == data.count(b"\r\n")


def test_expected_chunks_cite_verbatim_line_ranges(
    mini_vault: Path, expected_chunks: dict[str, Any]
) -> None:
    for chunk in expected_chunks["chunks"]:
        lines = lines_of(mini_vault, chunk["note_id"])
        cited = "\n".join(lines[chunk["start_line"] - 1 : chunk["end_line"]])
        _, _, body = chunk["text"].partition("\n\n")
        assert cited.endswith(body), chunk["chunk_id"]
        assert chunk["covered_headings"][0] == chunk["heading_path"]


def test_expected_chunk_ids_and_token_counts(expected_chunks: dict[str, Any]) -> None:
    ids = []
    for chunk in expected_chunks["chunks"]:
        key = [chunk["note_id"], chunk["heading_path"], chunk["ordinal"]]
        encoded = json.dumps(key, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        assert chunk["chunk_id"] == hashlib.sha256(encoded).hexdigest()[:16]
        assert chunk["token_count"] == -(-len(chunk["text"]) // 4)
        assert chunk["token_count"] <= MAX_CHUNK_TOKENS
        ids.append(chunk["chunk_id"])
    assert len(ids) == len(set(ids))


def test_expected_chunks_lose_no_text(mini_vault: Path, expected_chunks: dict[str, Any]) -> None:
    """Every non-blank body line is in a chunk's range or is a heading kept in a breadcrumb."""
    for note in expected_chunks["notes"]:
        chunks = [c for c in expected_chunks["chunks"] if c["note_id"] == note["note_id"]]
        covered = {n for c in chunks for n in range(c["start_line"], c["end_line"] + 1)}
        crumbs = " > ".join(c["text"].split("\n\n")[0] for c in chunks)
        for number, line in enumerate(lines_of(mini_vault, note["note_id"]), 1):
            if number < note["body_start_line"] or not line.strip() or number in covered:
                continue
            assert line.startswith("#") and line.strip("# ") in crumbs, (note["note_id"], number)


def test_expected_links_quote_their_source_line(
    mini_vault: Path, expected_links: dict[str, Any]
) -> None:
    for link in expected_links["links"]:
        assert link["raw"] in lines_of(mini_vault, link["source"])[link["line"] - 1]
        assert (link["target"] is not None) == (link["status"] == "resolved")
        assert link["target"] is None or link["target"] in expected_links["included"]


def test_expected_links_cover_every_form(expected_links: dict[str, Any]) -> None:
    links = expected_links["links"]
    assert {link["status"] for link in links} == {"resolved", "dangling", "excluded"}
    assert any("\\|" in link["raw"] for link in links)
    assert any(link["path"].startswith("../") for link in links)
    assert any(link["alias"] and "\\|" not in link["raw"] for link in links)
    assert any(link["is_embed"] for link in links)
    assert any(link["anchor"] and link["path"] for link in links)
    assert any("/" not in link["path"] and link["target"] for link in links)


def test_citation_format() -> None:
    assert str(Citation("a/B.md", ("C", "D"), 3, 9)) == "a/B.md > C > D (L3-L9)"
    assert str(Citation("a/B.md", (), 1, 1)) == "a/B.md (L1-L1)"
