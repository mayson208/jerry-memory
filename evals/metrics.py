"""Metric functions (pure). Definitions: evals/SCHEMA.md 'Metrics'."""

from __future__ import annotations

import math
from collections.abc import Sequence

from jerry_memory.types import GoldenLabel, Hit

from .golden import hit_matches


def recall_at(labels: Sequence[GoldenLabel], hits: Sequence[Hit], n: int) -> float:
    """Labels matched by the first ``n`` hits / labels. One hit may match several labels."""
    if not labels:
        raise ValueError("recall is undefined without labels")
    top = hits[:n]
    return sum(any(hit_matches(lb, h) for h in top) for lb in labels) / len(labels)


def reciprocal_rank(labels: Sequence[GoldenLabel], hits: Sequence[Hit], n: int = 10) -> float:
    """1 / rank of the first hit matching any label within ``n``, else 0."""
    for rank, hit in enumerate(hits[:n], 1):
        if any(hit_matches(lb, hit) for lb in labels):
            return 1.0 / rank
    return 0.0


def percentile(values: Sequence[float], p: float) -> float | None:
    """Nearest-rank percentile: the sorted value at position ``ceil(p * n)`` (from 1)."""
    if not values:
        return None
    if not 0 < p <= 1:
        raise ValueError("p must be in (0, 1]")
    ordered = sorted(values)
    return ordered[max(1, math.ceil(p * len(ordered))) - 1]


def mean(values: Sequence[float]) -> float | None:
    return sum(values) / len(values) if values else None


def rate(x: float | None) -> float | None:
    return None if x is None else round(x, 4)


def millis(x: float | None) -> float | None:
    return None if x is None else round(x, 2)
