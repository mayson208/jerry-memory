"""The runner against fake retrievers. Fully deterministic: no engine, network, sleeps or clock."""

from __future__ import annotations

from typing import Any

import pytest

from evals.fakes import (
    FixedWrongRetriever,
    OracleRetriever,
    SeededRandomRetriever,
    TickTimer,
    distractors,
    hit_for_label,
)
from evals.golden import ANSWERABLE, CATEGORIES, SPLITS, load_golden
from evals.run_eval import MODES, build_results, evaluate

ROWS = load_golden()
METRICS = (
    "recall_at_1",
    "recall_at_3",
    "recall_at_5",
    "mrr_at_10",
    "recall_in_budget",
)


def _run(retriever: Any) -> tuple[list[dict[str, Any]], list[dict[str, Any]], str]:
    return evaluate(retriever, ROWS, timer=TickTimer())


def _all(runs: list[dict[str, Any]], mode: str, split: str) -> dict[str, Any]:
    (entry,) = [r for r in runs if (r["mode"], r["split"], r["category"]) == (mode, split, "all")]
    return entry


def test_oracle_scores_perfectly() -> None:
    runs, _, embedder_id = _run(OracleRetriever(ROWS))
    assert embedder_id == "fake-v0"
    for mode in MODES:
        for split in SPLITS:
            entry = _all(runs, mode, split)
            assert entry["n"] > 0
            for metric in METRICS[1:]:  # recall@1 is below 1 for multi-label questions
                assert entry[metric] == 1.0, (mode, split, metric)
            assert 0.8 <= entry["recall_at_1"] < 1.0, entry
            assert entry["mrr_at_10"] == 1.0  # the first hit is always a labelled one


def test_fixed_wrong_retriever_scores_zero() -> None:
    runs, _, _ = _run(FixedWrongRetriever())
    for run in runs:
        if run["n"]:
            for metric in METRICS:
                assert run[metric] == 0.0, run


def test_seeded_random_retriever_scores_near_zero_and_oracle_does_not() -> None:
    # Pool holds every labelled location (so a hit is possible) among 400 distractors.
    labelled = [hit_for_label(lb) for r in ROWS for lb in r.relevant]
    pool = labelled + distractors(400)
    runs, _, _ = _run(SeededRandomRetriever(pool, seed=20261221))
    for split in SPLITS:
        entry = _all(runs, "hybrid", split)
        assert entry["recall_at_5"] < 0.1, entry
        assert entry["mrr_at_10"] < 0.1, entry
    oracle_runs, _, _ = _run(OracleRetriever(ROWS))
    assert _all(oracle_runs, "hybrid", "test")["recall_at_5"] - entry["recall_at_5"] > 0.9


def test_seeded_random_is_reproducible() -> None:
    pool = distractors(50) + [hit_for_label(lb) for r in ROWS for lb in r.relevant]
    a, _, _ = _run(SeededRandomRetriever(pool, seed=7))
    b, _, _ = _run(SeededRandomRetriever(pool, seed=7))
    assert a == b


def test_runs_layout_follows_schema() -> None:
    runs, unans, _ = _run(OracleRetriever(ROWS))
    expected = [
        (m, s, c) for m in MODES for s in SPLITS for c in ("all", *ANSWERABLE)
    ]
    assert [(r["mode"], r["split"], r["category"]) for r in runs] == expected
    assert [(u["mode"], u["split"]) for u in unans] == [(m, s) for m in MODES for s in SPLITS]
    assert list(runs[0]) == [
        "mode", "split", "category", "n", *METRICS, "tokens_returned_mean",
        "latency_ms_p50", "latency_ms_p95",
    ]  # fmt: skip


def test_group_sizes_match_golden_and_exclude_unanswerable() -> None:
    runs, unans, _ = _run(OracleRetriever(ROWS))
    for split in SPLITS:
        in_split = [r for r in ROWS if r.split == split]
        assert _all(runs, "fts", split)["n"] == sum(1 for r in in_split if r.relevant)
        (u,) = [x for x in unans if (x["mode"], x["split"]) == ("fts", split)]
        assert u["n"] == sum(1 for r in in_split if r.category == "unanswerable")
        for cat in ANSWERABLE:
            (entry,) = [
                r for r in runs
                if (r["mode"], r["split"], r["category"]) == ("fts", split, cat)
            ]  # fmt: skip
            assert entry["n"] == sum(1 for r in in_split if r.category == cat)


def test_false_hit_rate_counts_unanswerable_rows_that_returned_hits() -> None:
    _, unans, _ = _run(FixedWrongRetriever())  # always returns something
    assert all(u["false_hit_rate"] == 1.0 for u in unans if u["n"])


def test_tokens_and_latency_come_from_the_budgeted_search() -> None:
    runs, _, _ = _run(OracleRetriever(ROWS))
    entry = _all(runs, "hybrid", "dev")
    # 100-token hits, max_per_note 2, 30 distractors in separate notes: the 1500 budget fills up
    assert entry["tokens_returned_mean"] == 1500.0
    # TickTimer: start and stop are consecutive calls, so every latency is exactly 2.0 ms
    assert entry["latency_ms_p50"] == entry["latency_ms_p95"] == 2.0


def test_empty_group_reports_n_zero_and_nulls() -> None:
    only_dev = [r for r in ROWS if r.split == "dev"]
    runs, unans, _ = evaluate(OracleRetriever(ROWS), only_dev, timer=TickTimer())
    entry = _all(runs, "hybrid", "test")
    assert entry["n"] == 0
    assert all(entry[m] is None for m in (*METRICS, "tokens_returned_mean"))
    assert entry["latency_ms_p50"] is None
    assert [u["false_hit_rate"] for u in unans if u["split"] == "test"] == [None] * 3


def test_results_object_key_order_and_json_roundtrip() -> None:
    import json

    runs, unans, embedder_id = _run(OracleRetriever(ROWS))
    res = build_results(
        runs=runs, unanswerable=unans, embedder_id=embedder_id, counter_name="approx-chars/4",
        golden_sha="0" * 64, index={"notes": 1, "chunks": 2},
        baselines={"full_vault_tokens": 10, "memory_loader_tokens": 5},
        commit="a" * 40, dirty=False, created="2026-01-31T12:00:00Z",
    )  # fmt: skip
    assert list(res) == [
        "schema", "commit", "dirty", "created", "embedder_id", "token_counter", "golden_sha256",
        "params", "index", "baselines", "runs", "unanswerable",
    ]  # fmt: skip
    assert res["params"] == {"token_budget": 1500, "max_per_note": 2, "rrf_k": 60}
    assert json.loads(json.dumps(res)) == res


def test_all_categories_present_in_golden() -> None:
    assert {r.category for r in ROWS} == set(CATEGORIES)


@pytest.mark.parametrize("mode", MODES)
def test_every_mode_is_exercised(mode: str) -> None:
    runs, _, _ = _run(OracleRetriever(ROWS))
    assert any(r["mode"] == mode for r in runs)
