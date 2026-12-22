"""Opt-in second-stage reranking (ADR-0013), with a deterministic fake reranker."""

from __future__ import annotations

import importlib.util
from collections.abc import Sequence
from pathlib import Path

import pytest

from evals.run_eval import extra_params
from jerry_memory.cli import _parser as cli_parser
from jerry_memory.config import RERANK_CANDIDATES, Config
from jerry_memory.mcp_server import _parser as mcp_parser
from jerry_memory.rerank import get_reranker
from jerry_memory.search import Searcher
from jerry_memory.types import EmbedderUnavailableError

QUERY = "which fuse protects the lamp motor"
WIDE = {"k": 50, "token_budget": None, "max_per_note": 100}


class FakeReranker:
    """Scores the i-th text ``i`` (reversing the order); records every call."""

    def __init__(self, wrong_length: bool = False) -> None:
        self.calls: list[tuple[str, list[str]]] = []
        self._wrong_length = wrong_length

    @property
    def reranker_id(self) -> str:
        return "fake"

    def score(self, query: str, texts: Sequence[str]) -> list[float]:
        self.calls.append((query, list(texts)))
        n = len(texts) + (1 if self._wrong_length else 0)
        return [float(i) for i in range(n)]  # later texts score higher: reverses the order


class ConstantReranker(FakeReranker):
    def score(self, query: str, texts: Sequence[str]) -> list[float]:
        self.calls.append((query, list(texts)))
        return [1.0] * len(texts)


def _ids(vault: Path, reranker: FakeReranker | None) -> list[str]:
    with Searcher(Config.for_vault(vault), reranker=reranker) as searcher:
        return [h.chunk_id for h in searcher.search(QUERY, **WIDE).hits]


def test_reranker_reorders_only_the_head(vault_copy: Path) -> None:
    fused = _ids(vault_copy, None)
    assert len(fused) > 1
    fake = FakeReranker()
    with Searcher(Config.for_vault(vault_copy), reranker=fake) as searcher:
        hits = searcher.search(QUERY, **WIDE).hits
    head = fused[:RERANK_CANDIDATES]
    assert [h.chunk_id for h in hits] == head[::-1] + fused[RERANK_CANDIDATES:]
    assert [h.score for h in hits[: len(head)]] == [float(i) for i in reversed(range(len(head)))]
    assert len(fake.calls) == 1 and fake.calls[0][0] == QUERY
    assert len(fake.calls[0][1]) == len(head)


def test_reranker_ties_keep_the_fused_order(vault_copy: Path) -> None:
    assert _ids(vault_copy, ConstantReranker()) == _ids(vault_copy, None)


def test_reranker_is_not_called_without_candidates(vault_copy: Path) -> None:
    fake = FakeReranker()
    with Searcher(Config.for_vault(vault_copy), reranker=fake) as searcher:
        assert searcher.search("?!", **WIDE).hits == ()
    with Searcher(Config.for_vault(vault_copy), reranker=fake, min_fts_score=1e9) as searcher:
        assert searcher.search(QUERY, **WIDE).hits == ()  # the floor runs before the reranker
    assert fake.calls == []


def test_reranker_with_wrong_score_count_is_an_error(vault_copy: Path) -> None:
    bad = FakeReranker(wrong_length=True)
    with (
        Searcher(Config.for_vault(vault_copy), reranker=bad) as s,
        pytest.raises(ValueError, match="scores for"),
    ):
        s.search(QUERY, **WIDE)


def test_get_reranker_rejects_unknown_names() -> None:
    with pytest.raises(ValueError, match="unknown reranker"):
        get_reranker("nope")


@pytest.mark.skipif(importlib.util.find_spec("fastembed") is not None, reason="extra installed")
def test_cross_encoder_without_the_extra_names_it() -> None:
    with pytest.raises(EmbedderUnavailableError, match=r"\[semantic\]"):
        get_reranker("cross-encoder")


@pytest.mark.parametrize("parser", [cli_parser, mcp_parser])
def test_rerank_flag_is_off_by_default(parser: object) -> None:
    argv = ["search", "x"] if parser is cli_parser else []
    assert parser().parse_args(argv).rerank is False  # type: ignore[operator]
    assert parser().parse_args(["--rerank", *argv]).rerank is True  # type: ignore[operator]


def test_eval_params_record_floor_and_reranker() -> None:
    assert extra_params(None, None) is None
    base = {"token_budget": 1500, "max_per_note": 2, "rrf_k": 60}
    assert extra_params(8.0, None) == {**base, "min_fts_score": 8.0}
    assert extra_params(None, "fake") == {
        **base,
        "reranker": "fake",
        "rerank_candidates": RERANK_CANDIDATES,
    }
