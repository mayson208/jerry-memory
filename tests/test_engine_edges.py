"""Edge cases the contract tests do not cover."""

from __future__ import annotations

import os
import sqlite3
from collections.abc import Iterator, Sequence
from itertools import product
from pathlib import Path

import numpy as np
import pytest

from jerry_memory.chunker import chunk_note, parse_note
from jerry_memory.config import Config
from jerry_memory.embed import HashingEmbedder
from jerry_memory.indexer import discover_notes
from jerry_memory.links import extract_links
from jerry_memory.search import Searcher, fts_query, pack_hits, truncate_text
from jerry_memory.store import Store
from jerry_memory.tokens import ApproxTokenCounter
from jerry_memory.types import Citation, FloatMatrix, Hit

COUNTER = ApproxTokenCounter()


class RecordingEmbedder(HashingEmbedder):
    """Remembers every document it embeds."""

    def __init__(self) -> None:
        super().__init__(64)
        self.documents: list[str] = []

    def embed_documents(self, texts: Sequence[str]) -> FloatMatrix:
        self.documents += texts
        return super().embed_documents(texts)


@pytest.fixture
def embedder() -> RecordingEmbedder:
    return RecordingEmbedder()


@pytest.fixture
def vault(tmp_path: Path) -> Path:
    root = tmp_path / "vault"
    (root / "01-A").mkdir(parents=True)
    (root / "01-A/One.md").write_bytes(b"# One\n\nalpha walrus\n")
    (root / "01-A/Two.md").write_bytes(b"# Two\n\nbeta walrus\n")
    return root


@pytest.fixture
def searcher(vault: Path, embedder: RecordingEmbedder) -> Iterator[Searcher]:
    with Searcher(Config.for_vault(vault), embedder=embedder) as opened:
        yield opened


def make_hit(chunk_id: str, note: str, text: str) -> Hit:
    where = Citation(f"{note}.md", (), 1, 1)
    return Hit(chunk_id, note, where, ((),), text, COUNTER.count(text), 1.0, 1, None, False)


# Query sanitising


@pytest.mark.parametrize(
    ("raw", "want"),
    [
        ("", ""),
        ("   \t\n", ""),
        ('"""', ""),
        ('say "hi"', '"say" OR "hi"'),
        ("a AND b NOT c", '"a" OR "and" OR "b" OR "not" OR "c"'),
        ("text:lamp* ^x -y + z", '"text" OR "lamp" OR "x" OR "y" OR "z"'),
        ("Lamp LAMP lamp", '"lamp"'),
        ("Café 日本", '"café" OR "日本"'),
    ],
)
def test_fts_query_leaves_only_quoted_words(raw: str, want: str) -> None:
    assert fts_query(raw) == want


def test_operator_words_are_searched_as_words(searcher: Searcher, vault: Path) -> None:
    (vault / "01-A/Near.md").write_bytes(b"# Other\n\nharbor near town\n")
    result = searcher.search('NEAR("zzz")', mode="fts")
    assert [h.note_id for h in result.hits] == ["01-A/Near"]


# Truncating and packing


def test_packer_never_exceeds_any_budget() -> None:
    texts = [f"T\n\n{'word. ' * n}end" for n in (12, 3, 30, 1, 8)]
    for budget, rotation in product(range(1, 90), range(len(texts))):
        order = texts[rotation:] + texts[:rotation]
        hits = [make_hit(str(i), f"n{i}", text) for i, text in enumerate(order)]
        packed = pack_hits(hits, COUNTER, k=9, token_budget=budget, max_per_note=2)
        assert packed
        assert sum(COUNTER.count(h.text) for h in packed) <= budget
        assert all(h.token_count == COUNTER.count(h.text) for h in packed)
        oversized = hits[0].token_count > budget
        assert [h.truncated for h in packed] == ([True] if oversized else [False] * len(packed))


def test_exact_budget_is_not_truncated() -> None:
    hit = make_hit("1", "a", "T\n\nabcde")
    assert pack_hits([hit], COUNTER, k=1, token_budget=2, max_per_note=1) == (hit,)


def test_truncation_does_not_stop_at_the_bare_breadcrumb() -> None:
    assert truncate_text("A. B > C\n\n" + "x" * 50, 4, COUNTER) == "A. B > C\n\n" + "x" * 6
    assert truncate_text("breadcrumb only here", 3, COUNTER) == "breadcrumb o"


def test_result_flags_truncation(searcher: Searcher, vault: Path) -> None:
    (vault / "01-A/One.md").write_bytes(b"# One\n\n" + b"zebra runs. " * 40)
    cut = searcher.search("zebra", mode="fts", token_budget=20)
    assert cut.truncated
    assert [h.truncated for h in cut.hits] == [True]
    assert cut.hits[0].text.endswith("runs.")
    assert cut.token_count <= 20
    assert not searcher.search("zebra", mode="fts", token_budget=None).truncated


def test_search_returns_at_most_two_chunks_per_note(searcher: Searcher, vault: Path) -> None:
    sections = "".join(f"## S{i}\n\n{'walrus fact ' * 20}\n\n" for i in range(5))
    (vault / "01-A/One.md").write_text(f"# One\n\n{sections}", encoding="utf-8")
    result = searcher.search("walrus", k=10, token_budget=None)
    notes = [h.note_id for h in result.hits]
    assert sorted(notes) == ["01-A/One", "01-A/One", "01-A/Two"]
    more = searcher.search("walrus", k=10, token_budget=None, max_per_note=4)
    assert [h.note_id for h in more.hits].count("01-A/One") == 4


# Sync


def test_only_changed_content_is_embedded_again(
    searcher: Searcher, vault: Path, embedder: RecordingEmbedder
) -> None:
    searcher.sync()
    assert embedder.documents == ["One\n\nalpha walrus", "Two\n\nbeta walrus"]
    embedder.documents.clear()

    os.utime(vault / "01-A/One.md", ns=(1, 1))
    (vault / "01-A/Two.md").write_bytes(b"# Two\n\ngamma walrus\n")
    report = searcher.sync()

    assert (report.updated, report.unchanged) == (("01-A/Two",), 1)
    assert embedder.documents == ["Two\n\ngamma walrus"]


def test_force_finds_an_edit_that_kept_mtime_and_size(searcher: Searcher, vault: Path) -> None:
    path = vault / "01-A/One.md"
    searcher.sync()
    stat = path.stat()
    path.write_bytes(path.read_bytes().replace(b"alpha", b"omega"))
    os.utime(path, ns=(stat.st_atime_ns, stat.st_mtime_ns))
    assert searcher.sync().updated == ()
    assert searcher.sync(force=True).updated == ("01-A/One",)


@pytest.mark.parametrize("mode", ["hybrid", "fts", "vector"])
def test_search_never_uses_a_stale_index(searcher: Searcher, vault: Path, mode: str) -> None:
    # Compare texts, not hit lists: with 64 dimensions unrelated words can share a feature.
    def texts(query: str) -> dict[str, str]:
        hits = searcher.search(query, mode=mode).hits  # type: ignore[arg-type]
        return {h.note_id: h.text for h in hits}

    assert texts("alpha")["01-A/One"] == "One\n\nalpha walrus"
    (vault / "01-A/One.md").write_bytes(b"# One\n\nreplaced walrus\n")
    assert texts("replaced")["01-A/One"] == "One\n\nreplaced walrus"
    assert "01-A/Two" in texts("beta")
    (vault / ".memoryignore").write_bytes(b"01-A/Two.md\n")
    assert "01-A/Two" not in texts("beta")


def test_unreadable_note_keeps_its_rows(
    searcher: Searcher, vault: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    searcher.sync()
    (vault / "01-A/One.md").write_bytes(b"# One\n\nchanged a lot\n")
    (vault / "01-A/New.md").write_bytes(b"# New\n\n[[One]]\n")
    (vault / "01-A/Two.md").write_bytes(b"# Two\n\n[[New]] [[One]]\n")
    real = Path.read_bytes

    def read_bytes(path: Path) -> bytes:
        if path.name in ("One.md", "New.md"):
            raise PermissionError(path)
        return real(path)

    monkeypatch.setattr(Path, "read_bytes", read_bytes)
    report = searcher.sync()
    assert report.errors == ("01-A/New", "01-A/One")
    assert report.updated == ("01-A/Two",)
    assert [c.text for c in searcher.store.chunks("01-A/One")] == ["One\n\nalpha walrus"]
    # New was never indexed, so a link to it has no target yet.
    assert [x.target for x in searcher.store.links(source="01-A/Two")] == [None, "01-A/One"]

    monkeypatch.undo()
    assert searcher.sync().added == ("01-A/New",)
    assert [x.target for x in searcher.store.links(source="01-A/Two")] == ["01-A/New", "01-A/One"]


def test_ignore_file_syntax(vault: Path) -> None:
    (vault / "Root.md").write_bytes(b"x")
    (vault / "02-B/deep").mkdir(parents=True)
    (vault / "02-B/deep/Three.md").write_bytes(b"x")
    ignore = b"\xef\xbb\xbf02-B/\r\n\r\n# Root.md\r\n  *Two.md  \r\n01-a/One.md\r\n"
    (vault / ".memoryignore").write_bytes(ignore)
    found = discover_notes(vault)
    assert found.included == ("01-A/One", "Root")
    assert found.excluded == ("01-A/Two", "02-B/deep/Three")


# Store


def test_store_guards(tmp_path: Path) -> None:
    store = Store(tmp_path / "index.db", "e", 2)
    with pytest.raises(RuntimeError):
        store.delete_note("a")
    note = parse_note("a", b"text\n")
    with pytest.raises(ValueError), store.transaction():
        store.put_note(note, None, [], np.zeros((1, 2), dtype=np.float32), [])  # type: ignore[arg-type]
    store.close()
    store.close()


def test_locked_index_is_not_deleted(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    path = tmp_path / "index.db"
    Store(path, "e", 2).close()
    real = Store._connect

    def connect(db_path: Path) -> sqlite3.Connection:
        db = real(db_path)
        db.execute("PRAGMA busy_timeout = 0")
        return db

    monkeypatch.setattr(Store, "_connect", staticmethod(connect))
    other = sqlite3.connect(path, autocommit=True)
    other.execute("BEGIN EXCLUSIVE")
    with pytest.raises(sqlite3.OperationalError, match="locked"):
        Store(path, "e", 2)
    other.execute("ROLLBACK")
    other.close()
    with Store(path, "e", 2) as store:
        assert not store.rebuilt


# Parsing


def test_unclosed_fence_runs_to_the_end() -> None:
    note = parse_note("n", b"# T\n\n```\n## no\n[[x]]\n\n~~~\n")
    (chunk,) = chunk_note(note, COUNTER)
    assert (chunk.heading_path, chunk.start_line, chunk.end_line) == ((), 1, 7)
    assert extract_links(note) == []


def test_oversized_fence_is_cut_into_parts_that_fit() -> None:
    lines = ["```", *(f"line {i} {'x' * 20}" + "\n" * (i % 3) for i in range(20)), "```"]
    note = parse_note("n", "\n".join(lines).encode())
    chunks = chunk_note(note, COUNTER, max_tokens=30)
    source = note.text.split("\n")
    assert len(chunks) > 1
    assert all(c.token_count <= 30 for c in chunks)
    assert [c.ordinal for c in chunks] == list(range(len(chunks)))
    covered = {n for c in chunks for n in range(c.start_line, c.end_line + 1)}
    assert {i for i, line in enumerate(source, start=1) if line} <= covered
    for c in chunks:
        assert c.text == "n\n\n" + "\n".join(source[c.start_line - 1 : c.end_line])


@pytest.mark.parametrize("front", ["a: 2024-13-45", "a: [", "a: !!python/object:x.y {}"])
def test_bad_yaml_is_body(front: str) -> None:
    assert parse_note("n", f"---\n{front}\n---\nx\n".encode()).body_start_line == 1


@pytest.mark.parametrize("data", [b"", b"\n\n", b"---\ntags: a\n---\n"])
def test_note_without_content_gives_its_title(data: bytes) -> None:
    (chunk,) = chunk_note(parse_note("d/Name", data), COUNTER)
    assert (chunk.text, chunk.start_line) == ("Name", 1)
    assert chunk.end_line == max(1, data.count(b"\n"))


def test_link_around_a_code_span_is_a_link() -> None:
    note = parse_note("n", b"[[a|the `b` note]] `[[c]]` `[[d` ]]\n")
    assert [x.path for x in extract_links(note)] == ["a"]
