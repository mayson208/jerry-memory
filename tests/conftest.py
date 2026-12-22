"""Shared fixtures. Tests never write inside tests/fixtures: index a copy instead."""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

import pytest

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture(scope="session")
def mini_vault() -> Path:
    """The read-only synthetic vault."""
    return FIXTURES / "mini_vault"


@pytest.fixture
def vault_copy(mini_vault: Path, tmp_path: Path) -> Path:
    """A private, writable copy of the synthetic vault."""
    return Path(shutil.copytree(mini_vault, tmp_path / "vault"))


@pytest.fixture(scope="session")
def expected_chunks() -> dict[str, Any]:
    data: dict[str, Any] = json.loads((FIXTURES / "expected_chunks.json").read_text("utf-8"))
    return data


@pytest.fixture(scope="session")
def expected_links() -> dict[str, Any]:
    data: dict[str, Any] = json.loads((FIXTURES / "expected_links.json").read_text("utf-8"))
    return data
