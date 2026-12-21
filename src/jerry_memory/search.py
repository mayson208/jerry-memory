"""Hybrid retrieval under a token budget (ADR-0007)."""

from __future__ import annotations

from collections.abc import Sequence
from types import TracebackType

from .config import DEFAULT_K, DEFAULT_MAX_PER_NOTE, DEFAULT_TOKEN_BUDGET, RRF_K, Config
from .store import Store
from .types import Embedder, Hit, SearchMode, SearchResult, SyncReport, TokenCounter


def fts_query(text: str) -> str:
    """Turn raw user text into a safe FTS5 MATCH expression.

    Words are ``re.findall(r"[^\\W_]+", text.lower())``, first occurrences only, at most the
    first 64, each in double quotes, joined by ``" OR "``. So operators, quotes, ``*``, ``:`` and
    ``-`` lose their meaning. No words gives ``""``.
    """
    raise NotImplementedError


def rrf_fuse(rankings: Sequence[Sequence[str]], k: int = RRF_K) -> list[tuple[str, float]]:
    """Reciprocal rank fusion: each id scores the sum over rankings of ``1 / (k + rank)``, rank
    starting at 1. Best first, ties by id ascending."""
    raise NotImplementedError


def truncate_text(text: str, budget: int, counter: TokenCounter) -> str:
    """Prefix of a chunk's text that counts at most ``budget`` (>= 1).

    Text that already fits is returned unchanged. Otherwise cut at the last position that fits
    of the first kind that has one: (1) a sentence end: just after ``.``, ``!`` or ``?`` followed
    by whitespace, or just before a line break; (2) just before any whitespace; (3) any
    character. For (1) and (2) the prefix, right-stripped, must reach past the first
    ``"\\n\\n"``, so that a hit is never the bare breadcrumb. The result is right-stripped.
    """
    raise NotImplementedError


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
    raise NotImplementedError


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
    ) -> None:
        """Defaults: ``HashingEmbedder()`` and ``ApproxTokenCounter()``. Opens the store; does
        not sync."""
        raise NotImplementedError

    def __enter__(self) -> Searcher:
        raise NotImplementedError

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        raise NotImplementedError

    def close(self) -> None:
        """Close the store. Idempotent."""
        raise NotImplementedError

    def sync(self, *, force: bool = False) -> SyncReport:
        """Run ``indexer.sync_index`` with this searcher's parts."""
        raise NotImplementedError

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
        ``vector`` use one list and leave the other rank ``None``.

        A query without words gives no hits, not an error. ``k``, ``token_budget`` or
        ``max_per_note`` below 1, or an unknown mode, raises ``ValueError``.
        """
        raise NotImplementedError
