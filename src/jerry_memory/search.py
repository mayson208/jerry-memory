"""Hybrid retrieval under a token budget (ADR-0007)."""

from __future__ import annotations

import re
from collections import Counter, defaultdict
from collections.abc import Sequence
from dataclasses import replace
from types import TracebackType
from typing import get_args

import numpy as np

from .config import (
    CANDIDATES_PER_RETRIEVER,
    DEFAULT_K,
    DEFAULT_MAX_PER_NOTE,
    DEFAULT_TOKEN_BUDGET,
    DEFAULT_VECTOR_WEIGHT,
    DEMOTE_RANKS,
    DEMOTED_DIRS,
    RERANK_CANDIDATES,
    RRF_K,
    VECTOR_WEIGHTS,
    Config,
)
from .embed import HashingEmbedder
from .indexer import sync_index
from .store import Store
from .tokens import ApproxTokenCounter
from .types import (
    Citation,
    Embedder,
    Hit,
    Reranker,
    SearchMode,
    SearchResult,
    SyncReport,
    TokenCounter,
)

_WORD = re.compile(r"[^\W_]+")
_MAX_QUERY_WORDS = 64


def fts_query(text: str) -> str:
    """Turn raw user text into a safe FTS5 MATCH expression.

    Words are ``re.findall(r"[^\\W_]+", text.lower())``, first occurrences only, at most the
    first 64, each in double quotes, joined by ``" OR "``. So operators, quotes, ``*``, ``:`` and
    ``-`` lose their meaning. No words gives ``""``.
    """
    words = list(dict.fromkeys(_WORD.findall(text.lower())))[:_MAX_QUERY_WORDS]
    return " OR ".join(f'"{word}"' for word in words)


def rrf_fuse(
    rankings: Sequence[Sequence[str]],
    k: int = RRF_K,
    weights: Sequence[float] | None = None,
) -> list[tuple[str, float]]:
    """Reciprocal rank fusion: each id scores the sum over rankings of ``weight / (k + rank)``,
    rank starting at 1. ``weights`` has one entry per ranking, default all 1.0. Best first,
    ties by id ascending."""
    if weights is None:
        weights = [1.0] * len(rankings)
    if len(weights) != len(rankings):
        raise ValueError("weights needs one entry per ranking")
    scores: defaultdict[str, float] = defaultdict(float)
    for ranking, weight in zip(rankings, weights, strict=True):
        for rank, item in enumerate(ranking, start=1):
            scores[item] += weight / (k + rank)
    return sorted(scores.items(), key=lambda pair: (-pair[1], pair[0]))


def truncate_text(text: str, budget: int, counter: TokenCounter) -> str:
    """Prefix of a chunk's text that counts at most ``budget`` (>= 1).

    Text that already fits is returned unchanged. Otherwise cut at the last position that fits
    of the first kind that has one: (1) a sentence end: just after ``.``, ``!`` or ``?`` followed
    by whitespace, or just before a line break; (2) just before any whitespace; (3) any
    character. For (1) and (2) the prefix, right-stripped, must reach past the first
    ``"\\n\\n"``, so that a hit is never the bare breadcrumb. The result is right-stripped.
    """
    if counter.count(text) <= budget:
        return text
    # Longest prefix that fits. Counts never decrease as text grows, so bisect.
    fits, too_long = 0, len(text)
    while too_long - fits > 1:
        middle = (fits + too_long) // 2
        if counter.count(text[:middle]) <= budget:
            fits = middle
        else:
            too_long = middle

    head, separator, body = text.partition("\n\n")
    body_start = len(head) + len(separator) + len(body) - len(body.lstrip())
    # Cutting after body_start leaves at least one character of the body.
    before_space = [p for p in range(body_start + 1, fits + 1) if separator and text[p].isspace()]
    sentence_ends = [p for p in before_space if text[p] == "\n" or text[p - 1] in ".!?"]
    cut = (sentence_ends or before_space or [fits])[-1]
    return text[:cut].rstrip()


def demote(candidates: Sequence[Hit], dirs: frozenset[str], ranks: int) -> list[Hit]:
    """Move hits whose note sits in a top-level folder in ``dirs`` down ``ranks`` places.

    Each hit sorts by its position, plus ``ranks`` if demoted; a demoted hit loses ties. So order
    within the demoted and the other hits is kept, and nothing is dropped.
    """

    def key(item: tuple[int, Hit]) -> tuple[int, bool]:
        position, hit = item
        demoted = hit.note_id.split("/", 1)[0] in dirs
        return (position + ranks if demoted else position, demoted)

    return [hit for _, hit in sorted(enumerate(candidates), key=key)]


def pack_hits(
    candidates: Sequence[Hit],
    counter: TokenCounter,
    *,
    k: int,
    token_budget: int | None,
    max_per_note: int,
) -> tuple[Hit, ...]:
    """Choose hits from ``candidates`` (best first, none truncated), keeping their order.

    Walk the list; skip a candidate whose note already has ``max_per_note`` chosen hits, or that
    does not fit the remaining budget; stop at ``k``. Exception: if the very first candidate
    alone exceeds the whole budget, return just that one, cut with :func:`truncate_text`, with
    ``truncated=True`` and its token count updated.
    """
    if candidates and token_budget is not None and candidates[0].token_count > token_budget:
        text = truncate_text(candidates[0].text, token_budget, counter)
        return (replace(candidates[0], text=text, token_count=counter.count(text), truncated=True),)
    chosen: list[Hit] = []
    per_note: Counter[str] = Counter()
    used = 0
    for hit in candidates:
        if len(chosen) >= k:
            break
        if per_note[hit.note_id] >= max_per_note:
            continue
        if token_budget is not None and used + hit.token_count > token_budget:
            continue
        chosen.append(hit)
        per_note[hit.note_id] += 1
        used += hit.token_count
    return tuple(chosen)


class Searcher:
    """The engine's front door: used by the CLI, the MCP server and the evals."""

    store: Store
    """Open index, for read access (links, chunks)."""

    def __init__(
        self,
        config: Config,
        *,
        embedder: Embedder | None = None,
        counter: TokenCounter | None = None,
        min_fts_score: float | None = None,
        reranker: Reranker | None = None,
        demote_dirs: tuple[str, ...] = DEMOTED_DIRS,
    ) -> None:
        """Defaults: ``HashingEmbedder()`` and ``ApproxTokenCounter()``. Opens the store; does
        not sync. ``min_fts_score`` is an opt-in relevance floor (default off); ``reranker`` an
        opt-in second stage (default off, ADR-0013). Hits from ``demote_dirs`` move down
        ``config.DEMOTE_RANKS`` places (ADR-0014); pass ``()`` to turn that off."""
        self._config = config
        self._demote_dirs = frozenset(demote_dirs)
        self._min_fts_score = min_fts_score
        self._reranker = reranker
        self._embedder: Embedder = HashingEmbedder() if embedder is None else embedder
        self._counter: TokenCounter = ApproxTokenCounter() if counter is None else counter
        self.store = Store(config.db_path, self._embedder.embedder_id, self._embedder.dim)

    def __enter__(self) -> Searcher:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()

    def close(self) -> None:
        """Close the store. Idempotent."""
        self.store.close()

    def sync(self, *, force: bool = False) -> SyncReport:
        """Run ``indexer.sync_index`` with this searcher's parts."""
        return sync_index(
            self._config.vault_root, self.store, self._embedder, self._counter, force=force
        )

    def search(
        self,
        query: str,
        *,
        mode: SearchMode = "hybrid",
        k: int = DEFAULT_K,
        token_budget: int | None = DEFAULT_TOKEN_BUDGET,
        max_per_note: int = DEFAULT_MAX_PER_NOTE,
    ) -> SearchResult:
        """Sync, retrieve, fuse, pack.

        Each retriever yields up to ``max(config.CANDIDATES_PER_RETRIEVER, k)`` chunks. Vector
        scores are cosines rounded to 6 decimals; scores <= 0 are dropped; order is score
        descending, then chunk id. ``hybrid`` fuses both lists with :func:`rrf_fuse`; ``fts`` and
        ``vector`` use one list and leave the other rank ``None``. With a reranker, the first
        ``max(config.RERANK_CANDIDATES, k)`` candidates are re-scored and re-ordered by its score
        (ties keep their fused order) before packing; their ``score`` becomes the reranker's.
        Then hits from demoted folders move down (:func:`demote`); scores are unchanged.

        A query without words gives no hits, not an error. ``k``, ``token_budget`` or
        ``max_per_note`` below 1, or an unknown mode, raises ``ValueError``.
        """
        if mode not in get_args(SearchMode.__value__):
            raise ValueError(f"unknown search mode: {mode!r}")
        limits = {"k": k, "token_budget": token_budget, "max_per_note": max_per_note}
        for name, value in limits.items():
            if value is not None and value < 1:
                raise ValueError(f"{name} must be at least 1, got {value}")

        self.sync()
        candidates = self._candidates(query, mode, max(CANDIDATES_PER_RETRIEVER, k))
        if self._reranker is not None and candidates:
            candidates = self._rerank(query, candidates, max(RERANK_CANDIDATES, k))
        if self._demote_dirs:
            candidates = demote(candidates, self._demote_dirs, DEMOTE_RANKS)
        hits = pack_hits(
            candidates, self._counter, k=k, token_budget=token_budget, max_per_note=max_per_note
        )
        return SearchResult(
            query=query,
            mode=mode,
            hits=hits,
            token_count=sum(hit.token_count for hit in hits),
            token_budget=token_budget,
            truncated=any(hit.truncated for hit in hits),
            embedder_id=self._embedder.embedder_id,
        )

    def _candidates(self, query: str, mode: SearchMode, limit: int) -> list[Hit]:
        """Every retrieved chunk as an untruncated hit, best first."""
        match = fts_query(query)
        if not match:
            return []
        fts = self.store.fts_search(match, limit) if mode != "vector" else []
        floor = self._min_fts_score
        if mode != "vector" and floor is not None and (not fts or fts[0][1] < floor):
            return []  # nothing in the vault matches well enough: say so rather than guess
        vector = self._vector_search(query, limit) if mode != "fts" else []
        fts_ids, vector_ids = [i for i, _ in fts], [i for i, _ in vector]
        if mode == "hybrid":
            weight = VECTOR_WEIGHTS.get(self._embedder.embedder_id, DEFAULT_VECTOR_WEIGHT)
            ranked = rrf_fuse([fts_ids, vector_ids], weights=[1.0, weight])
        else:
            ranked = fts or vector
        fts_ranks = {chunk_id: rank for rank, chunk_id in enumerate(fts_ids, start=1)}
        vector_ranks = {chunk_id: rank for rank, chunk_id in enumerate(vector_ids, start=1)}
        chunks = self.store.get_chunks([chunk_id for chunk_id, _ in ranked])
        return [
            Hit(
                chunk_id=chunk_id,
                note_id=chunk.note_id,
                citation=Citation(
                    f"{chunk.note_id}.md", chunk.heading_path, chunk.start_line, chunk.end_line
                ),
                covered_headings=chunk.covered_headings,
                text=chunk.text,
                token_count=chunk.token_count,
                score=score,
                fts_rank=fts_ranks.get(chunk_id),
                vector_rank=vector_ranks.get(chunk_id),
                truncated=False,
            )
            for chunk_id, score in ranked
            # Absent if another process re-indexed the note since the lists were read.
            if (chunk := chunks.get(chunk_id))
        ]

    def _rerank(self, query: str, candidates: list[Hit], depth: int) -> list[Hit]:
        assert self._reranker is not None
        head, tail = candidates[:depth], candidates[depth:]
        scores = self._reranker.score(query, [hit.text for hit in head])
        if len(scores) != len(head):
            raise ValueError(f"reranker returned {len(scores)} scores for {len(head)} texts")
        order = sorted(range(len(head)), key=lambda i: (-scores[i], i))
        return [replace(head[i], score=float(scores[i])) for i in order] + tail

    def _vector_search(self, query: str, limit: int) -> list[tuple[str, float]]:
        ids, matrix = self.store.vectors()
        # float64, so that rounding hides any difference between BLAS builds.
        cosines = matrix.astype(np.float64) @ self._embedder.embed_query(query).astype(np.float64)
        scores = zip(ids, np.round(cosines, 6).tolist(), strict=True)
        positive = [(chunk_id, score) for chunk_id, score in scores if score > 0]
        return sorted(positive, key=lambda pair: (-pair[1], pair[0]))[:limit]
