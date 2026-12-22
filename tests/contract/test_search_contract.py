"""Retrieval, packing and the CLI by example (ADR-0007)."""

from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path

import pytest

from jerry_memory.cli import main
from jerry_memory.config import Config
from jerry_memory.search import Searcher, fts_query, pack_hits, rrf_fuse, truncate_text
from jerry_memory.tokens import ApproxTokenCounter
from jerry_memory.types import Citation, Hit, SearchMode

MODES: list[SearchMode] = ["hybrid", "fts", "vector"]
NASTY = ['"', "a AND", "NEAR(", "x* OR -y", "text:z", "it's (a) ^b", "NOT", "_", "{}[]", "", "\0é"]


@pytest.fixture
def searcher(vault_copy: Path) -> Iterator[Searcher]:
    with Searcher(Config.for_vault(vault_copy)) as opened:
        yield opened


def hit(chunk_id: str, note: str, tokens: int) -> Hit:
    text = "T\n\n" + "x" * (tokens * 4 - 3)
    where = Citation(f"{note}.md", (), 1, 1)
    return Hit(chunk_id, note, where, ((),), text, tokens, 1.0, 1, 1, False)


def test_fts_query() -> None:
    raw = 'What\'s "NEAR(the lamp*" the?'
    assert fts_query(raw) == '"what" OR "s" OR "near" OR "the" OR "lamp"'
    assert fts_query("snake_case") == '"snake" OR "case"'
    assert fts_query("?! _") == ""
    assert fts_query(" ".join(f"w{i}" for i in range(99))).count(" OR ") == 63


def test_rrf_fuse() -> None:
    assert rrf_fuse([["a", "b"], ["b", "c"]]) == [
        ("b", pytest.approx(1 / 62 + 1 / 61)),
        ("a", pytest.approx(1 / 61)),
        ("c", pytest.approx(1 / 62)),
    ]
    assert [i for i, _ in rrf_fuse([["z"], ["a"]])] == ["a", "z"]
    assert rrf_fuse([[], []]) == []


def test_rrf_fuse_weights() -> None:
    # Equal weights: "b" (rank 2 + rank 1) beats "a". A near-zero second weight flips it.
    assert [i for i, _ in rrf_fuse([["a", "b"], ["b"]])] == ["b", "a"]
    assert [i for i, _ in rrf_fuse([["a", "b"], ["b"]], weights=[1.0, 0.01])] == ["a", "b"]
    assert rrf_fuse([["a"]], weights=[0.5]) == [("a", pytest.approx(0.5 / 61))]
    with pytest.raises(ValueError):
        rrf_fuse([["a"], ["b"]], weights=[1.0])


@pytest.mark.parametrize(
    ("text", "budget", "want"),
    [
        ("T\n\nOne two. Three four.", 9, "T\n\nOne two. Three four."),
        ("T\n\nOne two. Three four.", 5, "T\n\nOne two."),
        ("T\n\nv8.1 is out now", 3, "T\n\nv8.1 is"),
        ("T\n\nfirst line\nsecond line", 5, "T\n\nfirst line"),
        ("T\n\nabcdefghijkl", 2, "T\n\nabcde"),
    ],
)
def test_truncate_text(text: str, budget: int, want: str) -> None:
    assert truncate_text(text, budget, ApproxTokenCounter()) == want


def test_packer_skips_what_does_not_fit_and_keeps_order() -> None:
    hits = [hit("1", "a", 50), hit("2", "b", 60), hit("3", "c", 30), hit("4", "d", 20)]
    counter = ApproxTokenCounter()
    packed = pack_hits(hits, counter, k=9, token_budget=100, max_per_note=2)
    assert [h.chunk_id for h in packed] == ["1", "3", "4"]
    packed = pack_hits(hits, counter, k=2, token_budget=None, max_per_note=2)
    assert [h.chunk_id for h in packed] == ["1", "2"]


def test_packer_limits_hits_per_note() -> None:
    hits = [hit(str(i), "a", 1) for i in range(3)] + [hit("b", "b", 1)]
    packed = pack_hits(hits, ApproxTokenCounter(), k=9, token_budget=None, max_per_note=2)
    assert [h.chunk_id for h in packed] == ["0", "1", "b"]


def test_packer_truncates_only_an_oversized_first_hit() -> None:
    counter = ApproxTokenCounter()
    hits = [hit("1", "a", 50), hit("2", "b", 1)]
    (only,) = pack_hits(hits, counter, k=9, token_budget=10, max_per_note=2)
    assert only.truncated
    assert only.token_count == counter.count(only.text) == 10
    assert hits[0].text.startswith(only.text)
    assert pack_hits([], counter, k=1, token_budget=1, max_per_note=1) == ()


def test_hybrid_down_weights_the_hashing_vector_ranking(searcher: Searcher) -> None:
    """ADR-0011: with the hashing embedder the vector ranking counts for 0.25 of a keyword one."""
    hits = searcher.search("which fuse protects the lamp motor", mode="hybrid", k=10).hits
    assert any(h.fts_rank and h.vector_rank for h in hits)
    for h in hits:
        want = (1 / (60 + h.fts_rank) if h.fts_rank else 0) + (
            0.25 / (60 + h.vector_rank) if h.vector_rank else 0
        )
        assert h.score == pytest.approx(want)


@pytest.mark.parametrize("mode", ["fts", "hybrid"])
def test_relevance_floor_returns_nothing_below_it(vault_copy: Path, mode: SearchMode) -> None:
    """ADR-0012: a best BM25 score under the floor means no hits, not the least-bad ones."""
    query = "which fuse protects the lamp motor"
    with Searcher(Config.for_vault(vault_copy)) as open_floor:
        open_floor.sync()
        best = open_floor.store.fts_search(fts_query(query), 1)[0][1]
        assert open_floor.search(query, mode=mode).hits
    with Searcher(Config.for_vault(vault_copy), min_fts_score=best + 0.01) as above:
        assert above.search(query, mode=mode).hits == ()
    with Searcher(Config.for_vault(vault_copy), min_fts_score=best - 0.01) as below:
        assert below.search(query, mode=mode).hits


def test_relevance_floor_leaves_vector_mode_alone(vault_copy: Path) -> None:
    with Searcher(Config.for_vault(vault_copy), min_fts_score=1e9) as searcher:
        assert searcher.search("which fuse protects the lamp motor", mode="vector").hits


@pytest.mark.parametrize("mode", MODES)
def test_search_finds_and_cites(searcher: Searcher, mode: SearchMode) -> None:
    result = searcher.search("which fuse protects the lamp motor", mode=mode)
    top = result.hits[0]
    assert str(top.citation) == "01-Projects/Lighthouse.md > Wiring (L31-L46)"
    assert ("Next",) in top.covered_headings
    assert (top.fts_rank is None) == (mode == "vector")
    assert (top.vector_rank is None) == (mode == "fts")
    assert result.token_count == sum(h.token_count for h in result.hits)
    assert (result.mode, result.embedder_id) == (mode, "hashing-v1-512")
    assert [h.score for h in result.hits] == sorted((h.score for h in result.hits), reverse=True)


@pytest.mark.parametrize("mode", MODES)
@pytest.mark.parametrize("query", NASTY)
def test_no_query_text_is_an_error(searcher: Searcher, query: str, mode: SearchMode) -> None:
    result = searcher.search(query, mode=mode)
    assert result.query == query
    if not any(ch.isalnum() for ch in query):
        assert result.hits == ()


@pytest.mark.parametrize("budget", [1, 7, 60, 300, 1500])
def test_budget_is_never_exceeded(searcher: Searcher, budget: int) -> None:
    result = searcher.search("spring tide harbor mooring lamp", k=20, token_budget=budget)
    assert result.hits
    assert result.token_count <= budget
    assert result.truncated == any(h.truncated for h in result.hits)


def test_search_never_returns_excluded_or_out_of_scope_text(searcher: Searcher) -> None:
    result = searcher.search("marmalade", mode="fts", k=20, token_budget=None)
    assert result.hits == ()


def test_search_sees_edits_without_an_explicit_sync(searcher: Searcher, vault_copy: Path) -> None:
    assert searcher.search("zeppelin", mode="fts").hits == ()
    (vault_copy / "04-Ideas/Stub.md").write_bytes(b"# Stub\n\nBuild a zeppelin.\n")
    assert [h.note_id for h in searcher.search("zeppelin", mode="fts").hits] == ["04-Ideas/Stub"]
    (vault_copy / "04-Ideas/Stub.md").unlink()
    assert searcher.search("zeppelin", mode="fts").hits == ()


@pytest.mark.parametrize("bad", [{"k": 0}, {"token_budget": 0}, {"max_per_note": 0}, {"mode": "x"}])
def test_bad_arguments(searcher: Searcher, bad: dict[str, object]) -> None:
    with pytest.raises(ValueError):
        searcher.search("lamp", **bad)  # type: ignore[arg-type]


# CLI


def test_cli_index_and_search(vault_copy: Path, capsys: pytest.CaptureFixture[str]) -> None:
    base = ["--vault", str(vault_copy)]
    assert main([*base, "index"]) == 0
    assert capsys.readouterr().out == "added=12 updated=0 removed=0 unchanged=0 errors=0\n"
    assert main([*base, "search", "fuse colors", "-k", "1"]) == 0
    out = capsys.readouterr().out
    first_lines = "[1] 01-Projects/Lighthouse.md > Wiring (L31-L46)\nLighthouse Lamp > Wiring\n"
    assert out.startswith(first_lines)
    assert out.endswith("\n\n1 hits, 89 approx tokens (hybrid, hashing-v1-512)\n")
    assert main([*base, "search", "fuse colors", "--json", "--budget", "20"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["truncated"] is True
    assert data["hits"][0]["citation"]["heading_path"] == ["Wiring"]


def test_cli_links(vault_copy: Path, capsys: pytest.CaptureFixture[str]) -> None:
    base = ["--vault", str(vault_copy), "links"]
    assert main([*base, "--dangling"]) == 0
    assert capsys.readouterr().out.splitlines() == [
        "02-Research/Deep/Currents:3 [[../../../Outside]] -> dangling",
        "03-People/Keeper:4 [[Beacon]] -> dangling",
        "Home:13 [[02-Research/Lost-Chart\\|Lost chart]] -> dangling",
        "Home:17 [[Index]] -> dangling",
    ]
    assert main([*base, "01-Projects/KEEPER", "--direction", "both"]) == 0
    assert capsys.readouterr().out.splitlines() == [
        "03-People/Keeper:4 [[KEEPER|alarm]] -> 01-Projects/KEEPER",
        "Home:18 [[KEEPER]] -> 01-Projects/KEEPER",
    ]


def test_cli_exit_codes(vault_copy: Path, capsys: pytest.CaptureFixture[str]) -> None:
    base = ["--vault", str(vault_copy)]
    assert main([*base, "links", "No/Such"]) == 1
    assert main([*base, "search", "x", "-k", "0"]) == 1
    assert main(["--vault", str(vault_copy / "missing"), "index"]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert [line[:7] for line in captured.err.splitlines()] == ["error: "] * 3
    with pytest.raises(SystemExit) as caught:
        main([*base, "frobnicate"])
    assert caught.value.code == 2
