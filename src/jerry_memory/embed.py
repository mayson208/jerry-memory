"""Embedders (ADR-0006)."""

from __future__ import annotations

from collections.abc import Sequence

from .config import HASHING_DIM
from .types import Embedder, FloatMatrix


class HashingEmbedder:
    """Deterministic feature hashing. **Lexical, not semantic**: it matches shared words, not
    meaning. Say so wherever results are described.

    Words are ``re.findall(r"[^\\W_]+", text.lower())``. Features are each word (weight 1.0) and
    each pair of adjacent words joined by one space (weight 0.5), counted with repetition. For a
    feature, ``h = int.from_bytes(hashlib.blake2b(feature.encode("utf-8"),
    digest_size=8).digest(), "little")``; ``index = h % dim``; the sign is negative iff bit 63 of
    ``h`` is set. Signed weights are summed in float64, L2-normalised, then cast to float32. No
    words, or a zero sum, gives a zero vector. Documents and queries are embedded alike.
    """

    def __init__(self, dim: int = HASHING_DIM) -> None:
        """``dim`` must be positive, else ``ValueError``."""
        raise NotImplementedError

    @property
    def embedder_id(self) -> str:
        """``f"hashing-v1-{dim}"``."""
        raise NotImplementedError

    @property
    def dim(self) -> int:
        """Vector length."""
        raise NotImplementedError

    def embed_documents(self, texts: Sequence[str]) -> FloatMatrix:
        """See :class:`~jerry_memory.types.Embedder`."""
        raise NotImplementedError

    def embed_query(self, text: str) -> FloatMatrix:
        """See :class:`~jerry_memory.types.Embedder`."""
        raise NotImplementedError


class FastEmbedEmbedder:
    """``BAAI/bge-small-en-v1.5`` through the optional ``fastembed`` package (extra
    ``[semantic]``). Its first use downloads the model, so no default path or test may reach it.
    """

    def __init__(self) -> None:
        """Import ``fastembed`` here, not at module import. If it is missing, raise
        :class:`~jerry_memory.types.EmbedderUnavailableError` with a message containing
        ``pip install -e .[semantic]``."""
        raise NotImplementedError

    @property
    def embedder_id(self) -> str:
        """``"fastembed-bge-small-en-v1.5"``."""
        raise NotImplementedError

    @property
    def dim(self) -> int:
        """384."""
        raise NotImplementedError

    def embed_documents(self, texts: Sequence[str]) -> FloatMatrix:
        """See :class:`~jerry_memory.types.Embedder`."""
        raise NotImplementedError

    def embed_query(self, text: str) -> FloatMatrix:
        """Uses the model's query encoding, which differs from the document one."""
        raise NotImplementedError


def get_embedder(name: str) -> Embedder:
    """``"hashing"`` or ``"fastembed"``; any other name raises ``ValueError``."""
    raise NotImplementedError
