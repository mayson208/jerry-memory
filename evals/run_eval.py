"""Run the golden questions against a retriever and write results.json (evals/SCHEMA.md).

    python -m evals.run_eval --vault . [--reference]

Ad hoc runs go to ``<vault>/.memory/evals/`` (git-ignored); ``--reference`` writes
``evals/results/<date>-<embedder_id>.json``, the file meant to be committed.
"""

from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import json
import subprocess
import sys
import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Protocol

from jerry_memory.config import (
    DEFAULT_MAX_PER_NOTE,
    DEFAULT_TOKEN_BUDGET,
    RERANK_CANDIDATES,
    RRF_K,
)
from jerry_memory.types import GoldenRow, SearchMode, SearchResult, TokenCounter

from .golden import ANSWERABLE, GOLDEN_PATH, SPLITS, golden_sha256, load_golden
from .metrics import mean, millis, percentile, rate, recall_at, reciprocal_rank

MODES: tuple[SearchMode, ...] = ("fts", "vector", "hybrid")
RANKED_K = 10
BUDGET_K = 20
SCHEMA_VERSION = 1


class Retriever(Protocol):
    """The slice of ``jerry_memory.search.Searcher`` the evals use."""

    def search(
        self,
        query: str,
        *,
        mode: SearchMode = ...,
        k: int = ...,
        token_budget: int | None = ...,
        max_per_note: int = ...,
    ) -> SearchResult: ...


@dataclass(frozen=True, slots=True)
class RowOutcome:
    """Everything measured for one question in one mode."""

    row: GoldenRow
    ranked: SearchResult
    budgeted: SearchResult
    latency_ms: float


def measure(
    retriever: Retriever,
    rows: Sequence[GoldenRow],
    mode: SearchMode,
    timer: Callable[[], float] = time.perf_counter,
    max_per_note: int = DEFAULT_MAX_PER_NOTE,
    token_budget: int = DEFAULT_TOKEN_BUDGET,
) -> list[RowOutcome]:
    """Run every row in one mode. One discarded warm-up query comes first."""
    if rows:
        retriever.search(
            rows[0].question,
            mode=mode,
            k=BUDGET_K,
            token_budget=token_budget,
            max_per_note=max_per_note,
        )
    out: list[RowOutcome] = []
    for row in rows:
        ranked = retriever.search(
            row.question, mode=mode, k=RANKED_K, token_budget=None, max_per_note=max_per_note
        )
        start = timer()
        budgeted = retriever.search(
            row.question,
            mode=mode,
            k=BUDGET_K,
            token_budget=token_budget,
            max_per_note=max_per_note,
        )
        latency = (timer() - start) * 1000.0
        out.append(RowOutcome(row, ranked, budgeted, latency))
    return out


def summarize(
    outcomes: Sequence[RowOutcome], mode: str, split: str, category: str
) -> dict[str, Any]:
    """One ``runs`` entry. ``category`` is ``all`` or an answerable category."""
    group = [o for o in outcomes if category in ("all", o.row.category)]
    answerable = [o for o in group if o.row.relevant]
    lat = [o.latency_ms for o in group]

    def avg(f: Callable[[RowOutcome], float]) -> float | None:
        return mean([f(o) for o in answerable])

    return {
        "mode": mode,
        "split": split,
        "category": category,
        "n": len(answerable),
        "recall_at_1": rate(avg(lambda o: recall_at(o.row.relevant, o.ranked.hits, 1))),
        "recall_at_3": rate(avg(lambda o: recall_at(o.row.relevant, o.ranked.hits, 3))),
        "recall_at_5": rate(avg(lambda o: recall_at(o.row.relevant, o.ranked.hits, 5))),
        "mrr_at_10": rate(avg(lambda o: reciprocal_rank(o.row.relevant, o.ranked.hits, 10))),
        "recall_in_budget": rate(
            avg(lambda o: recall_at(o.row.relevant, o.budgeted.hits, BUDGET_K))
        ),
        "tokens_returned_mean": rate(avg(lambda o: float(o.budgeted.token_count))),
        "latency_ms_p50": millis(percentile(lat, 0.5)),
        "latency_ms_p95": millis(percentile(lat, 0.95)),
    }


def summarize_unanswerable(outcomes: Sequence[RowOutcome], mode: str, split: str) -> dict[str, Any]:
    group = [o for o in outcomes if not o.row.relevant]
    hit_rate = mean([1.0 if o.budgeted.hits else 0.0 for o in group])
    return {"mode": mode, "split": split, "n": len(group), "false_hit_rate": rate(hit_rate)}


def evaluate(
    retriever: Retriever,
    rows: Sequence[GoldenRow],
    *,
    modes: Sequence[SearchMode] = MODES,
    timer: Callable[[], float] = time.perf_counter,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], str]:
    """``(runs, unanswerable, embedder_id)`` in the order SCHEMA.md prescribes."""
    runs: list[dict[str, Any]] = []
    unans: list[dict[str, Any]] = []
    embedder_id = ""
    for mode in modes:
        outcomes = measure(retriever, rows, mode, timer)
        if outcomes:
            embedder_id = outcomes[0].ranked.embedder_id
        for split in SPLITS:
            part = [o for o in outcomes if o.row.split == split]
            for category in ("all", *ANSWERABLE):
                runs.append(summarize(part, mode, split, category))
            unans.append(summarize_unanswerable(part, mode, split))
    return runs, unans, embedder_id


def memory_loader_tokens(vault_root: Path, counter: TokenCounter) -> int | None:
    """Approx tokens of everything ``memory_loader.main()`` prints; ``None`` if it is absent."""
    path = vault_root / "memory_loader.py"
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location("_memory_loader_baseline", path)
    if spec is None or spec.loader is None:
        return None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        module.main()
    return counter.count(buf.getvalue())


def git_state(repo: Path) -> tuple[str, bool]:
    def run(*args: str) -> str:
        return subprocess.run(
            ["git", *args], cwd=repo, capture_output=True, text=True, check=True
        ).stdout

    return run("rev-parse", "HEAD").strip(), bool(run("status", "--porcelain").strip())


def extra_params(min_score: float | None, reranker_id: str | None) -> dict[str, float | str] | None:
    """Results ``params`` when a floor or reranker was used, else ``None`` (the defaults)."""
    if min_score is None and reranker_id is None:
        return None
    params: dict[str, float | str] = {
        "token_budget": DEFAULT_TOKEN_BUDGET,
        "max_per_note": DEFAULT_MAX_PER_NOTE,
        "rrf_k": RRF_K,
    }
    if min_score is not None:
        params["min_fts_score"] = min_score
    if reranker_id is not None:
        params["reranker"] = reranker_id
        params["rerank_candidates"] = RERANK_CANDIDATES
    return params


def build_results(
    *,
    runs: list[dict[str, Any]],
    unanswerable: list[dict[str, Any]],
    embedder_id: str,
    counter_name: str,
    golden_sha: str,
    index: dict[str, int],
    baselines: dict[str, int | None],
    commit: str,
    dirty: bool,
    created: str,
    params: dict[str, float | str] | None = None,
) -> dict[str, Any]:
    """Assemble the results object with keys in SCHEMA.md order."""
    return {
        "schema": SCHEMA_VERSION,
        "commit": commit,
        "dirty": dirty,
        "created": created,
        "embedder_id": embedder_id,
        "token_counter": counter_name,
        "golden_sha256": golden_sha,
        "params": params
        or {
            "token_budget": DEFAULT_TOKEN_BUDGET,
            "max_per_note": DEFAULT_MAX_PER_NOTE,
            "rrf_k": RRF_K,
        },
        "index": index,
        "baselines": baselines,
        "runs": runs,
        "unanswerable": unanswerable,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m evals.run_eval")
    parser.add_argument("--vault", type=Path, default=Path.cwd())
    parser.add_argument("--golden", type=Path, default=GOLDEN_PATH)
    parser.add_argument("--embedder", choices=("hashing", "fastembed"), default="hashing")
    parser.add_argument(
        "--min-score", type=float, default=None, help="relevance floor to evaluate (default off)"
    )
    parser.add_argument(
        "--rerank", action="store_true", help="evaluate with the cross-encoder reranker"
    )
    parser.add_argument(
        "--reference", action="store_true", help="write evals/results/<date>-<id>.json"
    )
    args = parser.parse_args(argv)

    from jerry_memory.chunker import parse_note
    from jerry_memory.config import Config
    from jerry_memory.embed import get_embedder
    from jerry_memory.indexer import discover_notes
    from jerry_memory.rerank import get_reranker
    from jerry_memory.search import Searcher
    from jerry_memory.tokens import ApproxTokenCounter

    vault = args.vault.resolve()
    rows = load_golden(args.golden)
    counter = ApproxTokenCounter()
    embedder = get_embedder(args.embedder)
    reranker = get_reranker("cross-encoder") if args.rerank else None
    with Searcher(
        Config.for_vault(vault),
        embedder=embedder,
        counter=counter,
        min_fts_score=args.min_score,
        reranker=reranker,
    ) as searcher:
        searcher.sync()
        chunks = searcher.store.chunks()
        notes = [
            parse_note(nid, (vault / f"{nid}.md").read_bytes())
            for nid in discover_notes(vault).included
        ]
        runs, unans, embedder_id = evaluate(searcher, rows)
    commit, dirty = git_state(vault)
    now = datetime.now(UTC)
    results = build_results(
        runs=runs,
        unanswerable=unans,
        embedder_id=embedder_id,
        counter_name=counter.name,
        golden_sha=golden_sha256(args.golden),
        index={"notes": len(notes), "chunks": len(chunks)},
        baselines={
            "full_vault_tokens": sum(counter.count(n.text) for n in notes),
            "memory_loader_tokens": memory_loader_tokens(vault, counter),
        },
        params=extra_params(args.min_score, reranker.reranker_id if reranker else None),
        commit=commit,
        dirty=dirty,
        created=now.strftime("%Y-%m-%dT%H:%M:%SZ"),
    )
    suffix = ("" if args.min_score is None else f"-floor{args.min_score:g}") + (
        "-rerank" if reranker else ""
    )
    name = f"{now:%Y-%m-%d}-{embedder_id}{suffix}.json"
    out_dir = Path(__file__).with_name("results") if args.reference else vault / ".memory" / "evals"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / name
    out.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
