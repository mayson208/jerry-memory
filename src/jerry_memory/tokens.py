"""Approximate token counting (ADR-0005)."""

from __future__ import annotations


class ApproxTokenCounter:
    """``ceil(len(text) / 4)`` over Unicode code points; the empty string counts 0."""

    @property
    def name(self) -> str:
        """Always ``"approx-chars/4"``."""
        return "approx-chars/4"

    def count(self, text: str) -> int:
        """Approximate number of tokens in ``text``."""
        return (len(text) + 3) // 4
