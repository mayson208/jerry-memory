"""Embedders (ADR-0006)."""

from __future__ import annotations

import hashlib
import math
import re
from collections.abc import Iterable, Sequence
from itertools import pairwise
from typing import Any

import numpy as np

from .config import HASHING_DIM
from .types import Embedder, EmbedderUnavailableError, FloatMatrix

_WORD = re.compile(r"[^\W_]+")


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
        if dim < 1:
            raise ValueError(f"dim must be positive, got {dim}")
        self._dim = dim

    @property
    def embedder_id(self) -> str:
        """``f"hashing-v1-{dim}"``."""
        return f"hashing-v1-{self._dim}"

    @property
    def dim(self) -> int:
        """Vector length."""
        return self._dim

    def embed_documents(self, texts: Sequence[str]) -> FloatMatrix:
        """See :class:`~jerry_memory.types.Embedder`."""
        matrix = np.zeros((len(texts), self._dim), dtype=np.float32)
        for row, text in enumerate(texts):
            matrix[row] = self.embed_query(text)
        return matrix

    def embed_query(self, text: str) -> FloatMatrix:
        """See :class:`~jerry_memory.types.Embedder`."""
        words = _WORD.findall(text.lower())
        features = [(word, 1.0) for word in words]
        features += [(f"{a} {b}", 0.5) for a, b in pairwise(words)]
        vector = np.zeros(self._dim, dtype=np.float64)
        for feature, weight in features:
            digest = hashlib.blake2b(feature.encode("utf-8"), digest_size=8).digest()
            h = int.from_bytes(digest, "little")
            vector[h % self._dim] += -weight if h >> 63 else weight
        norm = math.sqrt(math.fsum(x * x for x in vector.tolist()))
        if norm:
            vector /= norm
        return vector.astype(np.float32)


class FastEmbedEmbedder:
    """``BAAI/bge-small-en-v1.5`` through the optional ``fastembed`` package (extra
    ``[semantic]``). Its first use downloads the model, so no default path or test may reach it.
    """

    def __init__(self) -> None:
        """Import ``fastembed`` here, not at module import. If it is missing, raise
        :class:`~jerry_memory.types.EmbedderUnavailableError` with a message containing
        ``pip install -e .[semantic]``."""
        try:
            from fastembed import TextEmbedding
        except ImportError as exc:
            raise EmbedderUnavailableError(
                "the fastembed embedder is not installed: pip install -e .[semantic]"
            ) from exc
        self._model: Any = TextEmbedding("BAAI/bge-small-en-v1.5")

    @property
    def embedder_id(self) -> str:
        """``"fastembed-bge-small-en-v1.5"``."""
        return "fastembed-bge-small-en-v1.5"

    @property
    def dim(self) -> int:
        """384."""
        return 384

    def embed_documents(self, texts: Sequence[str]) -> FloatMatrix:
        """See :class:`~jerry_memory.types.Embedder`."""
        return self._normalised(self._model.embed(list(texts)) if texts else [], len(texts))

    def embed_query(self, text: str) -> FloatMatrix:
        """Uses the model's query encoding, which differs from the document one."""
        vector: FloatMatrix = self._normalised(self._model.query_embed(text), 1)[0]
        return vector

    def _normalised(self, vectors: Iterable[Any], count: int) -> FloatMatrix:
        matrix = np.asarray(list(vectors), dtype=np.float64).reshape(count, self.dim)
        norms = np.linalg.norm(matrix, axis=1, keepdims=True)
        unit: FloatMatrix = (matrix / np.where(norms == 0, 1.0, norms)).astype(np.float32)
        return unit


def get_embedder(name: str) -> Embedder:
    """``"hashing"`` or ``"fastembed"``; any other name raises ``ValueError``."""
    if name == "hashing":
        return HashingEmbedder()
    if name == "fastembed":
        return FastEmbedEmbedder()
    raise ValueError(f"unknown embedder: {name!r}")
