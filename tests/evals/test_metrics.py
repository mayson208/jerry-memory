"""Metric functions against hand-computed cases."""

from __future__ import annotations

import pytest

from evals.fakes import make_hit
from evals.golden import label_matches
from evals.metrics import mean, millis, percentile, rate, recall_at, reciprocal_rank
from jerry_memory.types import GoldenLabel

A = GoldenLabel("n/a", ("A",))
B = GoldenLabel("n/a", ("B",))
C = GoldenLabel("n/c", None)  # any chunk of n/c

# rank 1: matches nothing; 2: A; 3: A and B (one hit, two labels); 4: nothing; 5: C (via None)
HITS = [
    make_hit("n/x"),
    make_hit("n/a", (("A",),)),
    make_hit("n/a", (("Z",), ("A",), ("B",))),
    make_hit("n/a", (("Q",),)),
    make_hit("n/c", (("whatever",),)),
]


def test_recall_hand_computed() -> None:
    labels = [A, B, C]
    assert recall_at(labels, HITS, 1) == 0.0  # rank 1 matches nothing
    assert recall_at(labels, HITS, 2) == pytest.approx(1 / 3)  # A
    assert recall_at(labels, HITS, 3) == pytest.approx(2 / 3)  # A, B (one hit covers both)
    assert recall_at(labels, HITS, 5) == 1.0  # C joins at rank 5
    assert recall_at(labels, HITS, 99) == 1.0


def test_recall_uses_covered_headings_not_first_heading() -> None:
    # B only matches rank 3, whose heading_path is ("Z",): the label is found via covered_headings
    assert recall_at([B], HITS, 3) == 1.0
    assert recall_at([B], HITS, 2) == 0.0


def test_recall_without_labels_is_an_error() -> None:
    with pytest.raises(ValueError):
        recall_at([], HITS, 5)


def test_reciprocal_rank() -> None:
    assert reciprocal_rank([A], HITS) == pytest.approx(1 / 2)
    assert reciprocal_rank([B], HITS) == pytest.approx(1 / 3)
    assert reciprocal_rank([C], HITS) == pytest.approx(1 / 5)
    assert reciprocal_rank([B, C], HITS) == pytest.approx(1 / 3)  # first hit matching ANY label
    assert reciprocal_rank([C], HITS, 4) == 0.0  # beyond the cut-off
    assert reciprocal_rank([A], []) == 0.0
    assert reciprocal_rank([GoldenLabel("nope", None)], HITS) == 0.0


def test_note_must_match_exactly_and_case_sensitively() -> None:
    assert not label_matches(GoldenLabel("N/A", ("A",)), "n/a", {("A",)})
    assert label_matches(GoldenLabel("n/a", None), "n/a", set())
    assert not label_matches(GoldenLabel("n/a", ()), "n/a", {("A",)})  # [] = text under title
    assert label_matches(GoldenLabel("n/a", ()), "n/a", {(), ("A",)})


def test_percentile_nearest_rank() -> None:
    values = [50.0, 15.0, 40.0, 20.0, 35.0]  # unsorted on purpose
    assert percentile(values, 0.30) == 20.0  # ceil(1.5) = 2nd
    assert percentile(values, 0.40) == 20.0  # ceil(2.0) = 2nd
    assert percentile(values, 0.50) == 35.0  # ceil(2.5) = 3rd
    assert percentile(values, 0.95) == 50.0  # ceil(4.75) = 5th
    assert percentile([7.0], 0.5) == 7.0
    assert percentile([], 0.5) is None
    with pytest.raises(ValueError):
        percentile(values, 0)


def test_mean_and_rounding() -> None:
    assert mean([1.0, 2.0, 4.0]) == pytest.approx(7 / 3)
    assert mean([]) is None
    assert rate(2 / 3) == 0.6667
    assert rate(None) is None
    assert millis(1.23456) == 1.23
