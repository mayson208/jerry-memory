"""Optional second-stage reranking of fused candidates (ADR-0013)."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from .types import EmbedderUnavailableError, Reranker

CROSS_ENCODER_MODEL = "Xenova/ms-marco-MiniLM-L-6-v2"


class CrossEncoderReranker:
    """``ms-marco-MiniLM-L-6-v2`` through the optional ``fastembed`` package (extra
    ``[semantic]``). Its first use downloads the model (about 80 MB), so no default path or test
    may reach it."""

    def __init__(self) -> None:
        """Import ``fastembed`` here, not at module import. If it is missing, raise
        :class:`~jerry_memory.types.EmbedderUnavailableError` naming
        ``pip install -e .[semantic]``."""
        try:
            from fastembed.rerank.cross_encoder import TextCrossEncoder
        except ImportError as exc:
            raise EmbedderUnavailableError(
                "the cross-encoder reranker is not installed: pip install -e .[semantic]"
            ) from exc
        self._model: Any = TextCrossEncoder(model_name=CROSS_ENCODER_MODEL)

    @property
    def reranker_id(self) -> str:
        """``"cross-encoder-ms-marco-minilm-l6-v2"``."""
        return "cross-encoder-ms-marco-minilm-l6-v2"

    def score(self, query: str, texts: Sequence[str]) -> list[float]:
        """See :class:`~jerry_memory.types.Reranker`."""
        return [float(s) for s in self._model.rerank(query, list(texts))] if texts else []


def get_reranker(name: str) -> Reranker:
    """``"cross-encoder"``; any other name raises ``ValueError``."""
    if name == "cross-encoder":
        return CrossEncoderReranker()
    raise ValueError(f"unknown reranker: {name!r}")
