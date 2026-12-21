"""Wikilinks by example (ADR-0004)."""

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any

import pytest

from jerry_memory.chunker import parse_note
from jerry_memory.links import extract_links, resolve_links, resolve_path

pytestmark = pytest.mark.xfail(strict=False, reason="awaiting P1 implementation")


def test_mini_vault_links(mini_vault: Path, expected_links: dict[str, Any]) -> None:
    got = []
    for note_id in expected_links["included"]:
        note = parse_note(note_id, (mini_vault / f"{note_id}.md").read_bytes())
        found = resolve_links(
            extract_links(note), expected_links["included"], expected_links["excluded"]
        )
        got += [{**asdict(x.link), "target": x.target, "status": x.status} for x in found]
    assert got == expected_links["links"]


@pytest.mark.parametrize(
    ("raw", "path", "anchor", "alias"),
    [
        ("[[a/b]]", "a/b", None, None),
        ("[[ a/b | c d ]]", "a/b", None, "c d"),
        ("[[a/b\\|c]]", "a/b", None, "c"),
        ("[[a#H#I|c|d]]", "a", "H#I", "c|d"),
        ("[[#^id]]", "", "^id", None),
        ("[[v8.1.md|]]", "v8.1", None, None),
    ],
)
def test_link_syntax(raw: str, path: str, anchor: str | None, alias: str | None) -> None:
    (link,) = extract_links(parse_note("n", f"x\ny {raw} z\n".encode()))
    assert (link.source, link.line, link.raw) == ("n", 2, raw)
    assert (link.path, link.anchor, link.alias, link.is_embed) == (path, anchor, alias, False)


def test_ignored_links() -> None:
    text = "---\na: '[[x]]'\n---\n`[[x]]` ``a ` [[x]]`` [[|x]] [[ ]] [[x\ny]]\n```\n[[x]]\n```\n"
    assert extract_links(parse_note("n", text.encode())) == []


NOTES = ["Home", "a/One", "a/Two", "b/One", "b/a/Two", "b/c/Deep", "c/JERRY", "d/Jerry"]


@pytest.mark.parametrize(
    ("path", "source", "target"),
    [
        ("a/Two", "b/One", "b/a/Two"),  # relative beats root
        ("a/Two", "a/One", "a/Two"),  # root when relative fails
        ("One", "b/c/Deep", None),  # ambiguous name
        ("One", "a/Two", "a/One"),  # relative beats ambiguity
        ("Deep", "Home", "b/c/Deep"),  # unique name
        ("c/Deep", "Home", None),  # a path never falls back to its name
        ("../../a/./One", "b/c/Deep", "a/One"),
        ("../a/One", "Home", None),  # leaves the vault
        ("Jerry", "Home", "d/Jerry"),
        ("JERRY", "Home", "c/JERRY"),
        ("jerry", "Home", None),
        ("", "a/One", "a/One"),
    ],
)
def test_resolution_order(path: str, source: str, target: str | None) -> None:
    assert resolve_path(path, source, NOTES) == target


def test_excluded_is_not_dangling() -> None:
    note = parse_note("Home", b"[[k/Secret]] [[pic.PNG]] [[Nope]] [[a/One]]\n")
    found = resolve_links(extract_links(note), NOTES, ["k/Secret"])
    assert [(x.target, x.status) for x in found] == [
        (None, "excluded"),
        (None, "excluded"),
        (None, "dangling"),
        ("a/One", "resolved"),
    ]
