"""Deterministic fake retrievers with the ``Searcher.search`` interface, for tests only."""

from __future__ import annotations

import random
from collections.abc import Sequence

from jerry_memory.types import (
    Citation,
    GoldenLabel,
    GoldenRow,
    HeadingPath,
    Hit,
    SearchMode,
    SearchResult,
)

EMBEDDER_ID = "fake-v0"
HIT_TOKENS = 100


def make_hit(note_id: str, covered: Sequence[HeadingPath] = ((),), tokens: int = HIT_TOKENS) -> Hit:
    heading = tuple(covered[0])
    return Hit(
        chunk_id=f"{note_id}#{'/'.join(heading)}",
        note_id=note_id,
        citation=Citation(f"{note_id}.md", heading, 1, 2),
        covered_headings=tuple(tuple(c) for c in covered),
        text="x",
        token_count=tokens,
        score=1.0,
        fts_rank=None,
        vector_rank=None,
        truncated=False,
    )


def hit_for_label(label: GoldenLabel) -> Hit:
    return make_hit(label.note, (label.heading if label.heading is not None else (),))


class PoolRetriever:
    """Subclasses supply candidates; this class applies k, per-note cap and token budget."""

    def candidates(self, query: str, mode: SearchMode) -> list[Hit]:
        raise NotImplementedError

    def search(
        self,
        query: str,
        *,
        mode: SearchMode = "hybrid",
        k: int = 5,
        token_budget: int | None = 1500,
        max_per_note: int = 2,
    ) -> SearchResult:
        chosen: list[Hit] = []
        used = 0
        per_note: dict[str, int] = {}
        for hit in self.candidates(query, mode):
            if len(chosen) >= k:
                break
            if per_note.get(hit.note_id, 0) >= max_per_note:
                continue
            if token_budget is not None and used + hit.token_count > token_budget:
                continue
            chosen.append(hit)
            used += hit.token_count
            per_note[hit.note_id] = per_note.get(hit.note_id, 0) + 1
        return SearchResult(
            query=query,
            mode=mode,
            hits=tuple(chosen),
            token_count=used,
            token_budget=token_budget,
            truncated=False,
            embedder_id=EMBEDDER_ID,
        )


def distractors(n: int) -> list[Hit]:
    """Hits in notes that no golden label can name."""
    return [make_hit(f"zz-fake/Note-{i}", ((f"Section {i}",),)) for i in range(n)]


class OracleRetriever(PoolRetriever):
    """Returns the labelled locations of the question first, then distractors."""

    def __init__(self, rows: Sequence[GoldenRow]) -> None:
        self._by_question = {r.question: r for r in rows}
        self._noise = distractors(30)

    def candidates(self, query: str, mode: SearchMode) -> list[Hit]:
        row = self._by_question[query]
        return [hit_for_label(lb) for lb in row.relevant] + self._noise


class FixedWrongRetriever(PoolRetriever):
    """Always returns the same unrelated chunks, whatever the question."""

    def __init__(self) -> None:
        self._pool = distractors(30)

    def candidates(self, query: str, mode: SearchMode) -> list[Hit]:
        return list(self._pool)


class SeededRandomRetriever(PoolRetriever):
    """Returns a seeded shuffle of ``pool`` (the same sequence of calls gives the same output)."""

    def __init__(self, pool: Sequence[Hit], seed: int) -> None:
        self._pool = list(pool)
        self._rng = random.Random(seed)

    def candidates(self, query: str, mode: SearchMode) -> list[Hit]:
        shuffled = list(self._pool)
        self._rng.shuffle(shuffled)
        return shuffled


class TickTimer:
    """Fake clock: every call advances ``step`` seconds. No wall clock."""

    def __init__(self, step: float = 0.002) -> None:
        self._now = 0.0
        self._step = step

    def __call__(self) -> float:
        self._now += self._step
        return self._now
