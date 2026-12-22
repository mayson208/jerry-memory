"""Command line interface. Run as ``jerry-memory`` or ``python -m jerry_memory.cli`` (never by
file path: that would let this package's ``types.py`` shadow the standard library's).

Global options, before the command: ``--vault PATH`` (default: current directory) and
``--embedder {hashing,fastembed}`` (default: hashing). Every command syncs the index first.

``index [--force]``
    Print one line, ``added=A updated=U removed=R unchanged=N errors=E``, then one
    ``error: <note_id>`` line per unreadable note on stderr.
``search QUERY [--mode M] [-k N] [--budget N] [--json]``
    Text: for each hit a line ``[i] <citation>`` (i from 1), the hit text and a blank line; then
    ``<n> hits, <t> approx tokens (<mode>, <embedder_id>)``, plus `` [truncated]`` if so.
    JSON: ``dataclasses.asdict`` of the ``SearchResult``, ``ensure_ascii=False``.
``links [NOTE] [--direction {out,in,both}] [--dangling]``
    One line per link: ``<source>:<line> <raw> -> <target, or status if there is none>``. NOTE is
    a note id; without it, all links and ``--direction`` is ignored. Default direction ``out``.
    ``both`` prints outgoing links, then incoming ones. ``--dangling`` keeps only dangling links.

Exit codes: 0 success (also with no hits), 1 expected error (``error: <message>`` on stderr, no
traceback): a ``JerryMemoryError``, a missing vault directory, an unknown NOTE, or a ``ValueError``
from ``search``; 2 usage error (argparse raises ``SystemExit(2)``). Stdout and stderr are switched
to UTF-8 when they support ``reconfigure``.
"""

from __future__ import annotations

import argparse
import io
import json
import sys
from collections.abc import Sequence
from dataclasses import asdict
from pathlib import Path
from typing import get_args

from .config import DEFAULT_K, DEFAULT_TOKEN_BUDGET, Config
from .embed import get_embedder
from .rerank import get_reranker
from .search import Searcher
from .types import JerryMemoryError, SearchMode


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="jerry-memory", description="Search the memory vault.")
    parser.add_argument("--vault", type=Path, default=Path(), help="default: current directory")
    parser.add_argument("--embedder", choices=("hashing", "fastembed"), default="hashing")
    parser.add_argument(
        "--min-score",
        type=float,
        default=None,
        help="relevance floor: return nothing if the best keyword (BM25) score is below this",
    )
    parser.add_argument(
        "--rerank",
        action="store_true",
        help="re-order the top candidates with a local cross-encoder (needs the [semantic] extra)",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    index = commands.add_parser("index", help="bring the index up to date")
    index.add_argument("--force", action="store_true", help="re-read every file")

    search = commands.add_parser("search", help="find passages")
    search.add_argument("query")
    search.add_argument("--mode", choices=get_args(SearchMode.__value__), default="hybrid")
    search.add_argument("-k", type=int, default=DEFAULT_K, help="most hits to return")
    search.add_argument(
        "--budget", type=int, default=DEFAULT_TOKEN_BUDGET, help="limit in approx tokens"
    )
    search.add_argument("--json", action="store_true")

    links = commands.add_parser("links", help="list wikilinks")
    links.add_argument("note", nargs="?", help="note id, for example 01-Projects/JERRY")
    links.add_argument("--direction", choices=("out", "in", "both"), default="out")
    links.add_argument("--dangling", action="store_true", help="only links to nothing")
    return parser


def _index(searcher: Searcher, args: argparse.Namespace) -> None:
    report = searcher.sync(force=args.force)
    print(
        f"added={len(report.added)} updated={len(report.updated)} removed={len(report.removed)}"
        f" unchanged={report.unchanged} errors={len(report.errors)}"
    )
    for note_id in report.errors:
        print(f"error: {note_id}", file=sys.stderr)


def _search(searcher: Searcher, args: argparse.Namespace) -> None:
    result = searcher.search(args.query, mode=args.mode, k=args.k, token_budget=args.budget)
    if args.json:
        print(json.dumps(asdict(result), ensure_ascii=False))
        return
    for i, hit in enumerate(result.hits, start=1):
        print(f"[{i}] {hit.citation}\n{hit.text}\n")
    print(
        f"{len(result.hits)} hits, {result.token_count} approx tokens"
        f" ({result.mode}, {result.embedder_id})" + (" [truncated]" if result.truncated else "")
    )


def _links(searcher: Searcher, args: argparse.Namespace) -> None:
    searcher.sync()
    store = searcher.store
    if args.note is None:
        found = store.links()
    elif args.note not in store.file_states():
        raise JerryMemoryError(f"no such note: {args.note}")
    else:
        found = store.links(source=args.note) if args.direction != "in" else []
        if args.direction != "out":
            found += store.links(target=args.note)
    for item in found:
        if item.status == "dangling" or not args.dangling:
            link = item.link
            print(f"{link.source}:{link.line} {link.raw} -> {item.target or item.status}")


_COMMANDS = {"index": _index, "search": _search, "links": _links}


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return the exit code. ``None`` means ``sys.argv[1:]``."""
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            # Arguments can hold undecodable bytes as surrogates, which plain UTF-8 rejects.
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    args = _parser().parse_args(argv)
    try:
        # Checked here because opening the index would create the directory.
        if not args.vault.is_dir():
            raise JerryMemoryError(f"no such vault directory: {args.vault}")
        embedder = get_embedder(args.embedder)
        reranker = get_reranker("cross-encoder") if args.rerank else None
        with Searcher(
            Config.for_vault(args.vault),
            embedder=embedder,
            min_fts_score=args.min_score,
            reranker=reranker,
        ) as searcher:
            _COMMANDS[args.command](searcher, args)
    except (JerryMemoryError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
