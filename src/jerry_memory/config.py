"""Paths and frozen constants.

Changing a constant marked [index] changes stored rows: bump ``SCHEMA_VERSION`` with it, which
forces a full rebuild of every existing index.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

SCHEMA_VERSION = 1
"""Bump on any change to schema.sql, chunker/link/token output, or an [index] constant."""

MAX_CHUNK_TOKENS = 300  # [index]
MIN_CHUNK_TOKENS = 40  # [index]
HASHING_DIM = 512  # part of the embedder id, so changing it needs no version bump

RRF_K = 60
VECTOR_WEIGHTS: dict[str, float] = {"hashing-v1-512": 0.25}
"""Weight of the vector ranking in hybrid fusion, by embedder id; keyword ranking is always 1.0.
Embedders not listed get ``DEFAULT_VECTOR_WEIGHT``. See ADR-0011."""
DEFAULT_VECTOR_WEIGHT = 1.0
JERRY_MEMORY_MIN_FTS_SCORE = 8.0
"""Relevance floor tuned for this vault on the dev split: ``fts`` and ``hybrid`` return nothing when
the best keyword (BM25) score is below it. Opt-in (``Searcher(min_fts_score=)``, ``--min-score``):
BM25 depends on index size and query length, so the value does not transfer. See ADR-0012."""
CANDIDATES_PER_RETRIEVER = 50
DEFAULT_K = 5
DEFAULT_TOKEN_BUDGET = 1500
DEFAULT_MAX_PER_NOTE = 2
DEMOTED_DIRS: tuple[str, ...] = ("06-Sessions",)
"""Top-level folders whose hits rank lower by default: dated session logs repeat facts that the
topic notes hold, and outranked them in live tests. See ADR-0014."""
DEMOTE_RANKS = 3
"""How many places a demoted hit moves down (it loses ties). See ADR-0014."""

NOTE_DIR_PATTERN = r"0[0-8]-.*"
"""A top-level directory is indexed (recursively) iff ``re.fullmatch`` of this on its name."""

IGNORE_FILE = ".memoryignore"

ATTACHMENT_SUFFIXES = (
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".svg",
    ".webp",
    ".bmp",
    ".pdf",
    ".mp3",
    ".wav",
    ".m4a",
    ".ogg",
    ".mp4",
    ".webm",
    ".mov",
    ".canvas",
)
"""Link paths ending in one of these (compared lowercased) are attachments, never notes."""


@dataclass(frozen=True, slots=True)
class Config:
    """Where the vault and its index live."""

    vault_root: Path
    db_path: Path

    @classmethod
    def for_vault(cls, vault_root: Path) -> Config:
        """Default layout: the index at ``<vault>/.memory/index.db``."""
        root = vault_root.resolve()
        return cls(vault_root=root, db_path=root / ".memory" / "index.db")

RERANK_CANDIDATES = 20
"""How many fused candidates an opt-in reranker re-scores (the rest keep their order after them).
See ADR-0013."""
