"""Embedding, storage and sync by example (ADR-0001, ADR-0002, ADR-0006)."""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path
from typing import Any

import numpy as np
import pytest

from jerry_memory.config import Config
from jerry_memory.embed import HashingEmbedder, get_embedder
from jerry_memory.indexer import discover_notes, sync_index
from jerry_memory.search import Searcher
from jerry_memory.store import Store
from jerry_memory.tokens import ApproxTokenCounter
from jerry_memory.types import EmbedderUnavailableError, SyncReport

pytestmark = pytest.mark.xfail(strict=False, reason="awaiting P1 implementation")


def open_store(vault: Path, dim: int = 64) -> Store:
    return Store(Config.for_vault(vault).db_path, f"hashing-v1-{dim}", dim)


def sync(vault: Path, store: Store, *, force: bool = False) -> SyncReport:
    return sync_index(vault, store, HashingEmbedder(64), ApproxTokenCounter(), force=force)


def snapshot(store: Store) -> tuple[Any, ...]:
    ids, matrix = store.vectors()
    return store.chunks(), store.links(), ids, matrix.tolist()


# Embedder


def test_hashing_embedder_is_frozen() -> None:
    embedder = HashingEmbedder(8)
    assert (embedder.embedder_id, embedder.dim) == ("hashing-v1-8", 8)
    vector = embedder.embed_query("Lamp keeper, LAMP!")
    assert vector.dtype == np.float32
    assert vector.shape == (8,)
    expected = [0.0, -0.2132007, 0.8528029, 0.0, 0.0, 0.0, 0.4264014, -0.2132007]
    np.testing.assert_allclose(vector, expected, atol=1e-6)


def test_hashing_embedder_shapes_and_zero_vector() -> None:
    embedder = HashingEmbedder()
    assert embedder.embedder_id == "hashing-v1-512"
    assert embedder.embed_documents([]).shape == (0, 512)
    docs = embedder.embed_documents(["lamp", "?!"])
    assert docs.dtype == np.float32
    np.testing.assert_array_equal(docs[0], embedder.embed_query("lamp"))
    assert not docs[1].any()
    with pytest.raises(ValueError):
        HashingEmbedder(0)


def test_get_embedder() -> None:
    assert get_embedder("hashing").embedder_id == "hashing-v1-512"
    with pytest.raises(ValueError):
        get_embedder("nope")


@pytest.mark.skipif(importlib.util.find_spec("fastembed") is not None, reason="extra installed")
def test_missing_extra_is_named() -> None:
    with pytest.raises(EmbedderUnavailableError, match=r"\[semantic\]"):
        get_embedder("fastembed")


# Discovery


def test_discovery(mini_vault: Path, expected_links: dict[str, Any]) -> None:
    found = discover_notes(mini_vault)
    assert list(found.included) == expected_links["included"]
    assert list(found.excluded) == expected_links["excluded"]


def test_discovery_skips_hidden_and_out_of_scope(tmp_path: Path) -> None:
    for name in ("A.md", "a.txt", ".b.md", "08-T/x/B.md", "08-T/.x/C.md", "09-N/D.md", "src/E.md"):
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text("x", encoding="utf-8")
    assert discover_notes(tmp_path).included == ("08-T/x/B", "A")


# Store


def test_store_rebuilds_on_embedder_change_or_corruption(vault_copy: Path) -> None:
    with open_store(vault_copy) as store:
        assert store.rebuilt
        sync(vault_copy, store)
    with open_store(vault_copy) as store:
        assert not store.rebuilt
        assert store.chunks()
    with open_store(vault_copy, dim=32) as store:
        assert store.rebuilt
        assert store.chunks() == []
        assert store.file_states() == {}
    Config.for_vault(vault_copy).db_path.write_bytes(b"not a database, " * 100)
    with open_store(vault_copy) as store:
        assert store.rebuilt


def test_transaction_rolls_back(vault_copy: Path) -> None:
    with open_store(vault_copy) as store:
        sync(vault_copy, store)
        before = snapshot(store)
        with pytest.raises(KeyError), store.transaction():
            store.delete_note("Home")
            raise KeyError
        assert snapshot(store) == before


def test_index_holds_the_expected_rows(
    vault_copy: Path, expected_chunks: dict[str, Any], expected_links: dict[str, Any]
) -> None:
    with open_store(vault_copy) as store:
        report = sync(vault_copy, store)
        assert list(report.added) == expected_links["included"]
        assert [c.chunk_id for c in store.chunks()] == [
            c["chunk_id"] for c in expected_chunks["chunks"]
        ]
        assert [(x.link.raw, x.target, x.status) for x in store.links()] == [
            (x["raw"], x["target"], x["status"]) for x in expected_links["links"]
        ]
        ids, matrix = store.vectors()
        assert ids == sorted(c["chunk_id"] for c in expected_chunks["chunks"])
        assert matrix.shape == (len(ids), 64)
        assert matrix.dtype == np.float32
        assert {x.link.source for x in store.links(target="01-Projects/Boat-Shed")} == {
            "01-Projects/Index",
            "01-Projects/Lighthouse",
            "02-Research/Tide-Tables",
            "Home",
        }
        first = store.chunks("Home")[0]
        assert store.get_chunks([first.chunk_id, "missing"]) == {first.chunk_id: first}


# Sync


def test_second_sync_changes_nothing(vault_copy: Path) -> None:
    with open_store(vault_copy) as store:
        count = len(sync(vault_copy, store).added)
        assert sync(vault_copy, store) == SyncReport((), (), (), count, ())
        assert sync(vault_copy, store, force=True) == SyncReport((), (), (), count, ())


def test_touched_but_equal_file_is_unchanged(vault_copy: Path) -> None:
    with open_store(vault_copy) as store:
        sync(vault_copy, store)
        os.utime(vault_copy / "Home.md", ns=(1, 1))
        assert sync(vault_copy, store).updated == ()
        assert store.file_states()["Home"].mtime_ns == (vault_copy / "Home.md").stat().st_mtime_ns


def test_incremental_sync_equals_a_rebuild(vault_copy: Path, tmp_path: Path) -> None:
    """Edits in one note must also fix links that live in untouched notes."""
    with open_store(vault_copy) as store:
        sync(vault_copy, store)
        (vault_copy / "Home.md").write_bytes(b"# New Home\n\n[[Tide-Tables]]\n")
        (vault_copy / "02-Research/Index.md").unlink()
        (vault_copy / "05-New").mkdir()
        (vault_copy / "05-New/Beacon.md").write_bytes(b"# Beacon\n\n[[Index]]\n")
        ignore = vault_copy / ".memoryignore"
        ignore.write_bytes(ignore.read_bytes() + b"01-Projects/KEEPER.md\n")

        report = sync(vault_copy, store)

        assert report.added == ("05-New/Beacon",)
        assert report.updated == ("Home",)
        assert report.removed == ("01-Projects/KEEPER", "02-Research/Index")
        keeper = {x.link.path: (x.target, x.status) for x in store.links(source="03-People/Keeper")}
        assert keeper == {"Beacon": ("05-New/Beacon", "resolved"), "KEEPER": (None, "excluded")}
        with Store(tmp_path / "fresh.db", "hashing-v1-64", 64) as fresh:
            sync(vault_copy, fresh)
            assert snapshot(store) == snapshot(fresh)


def test_default_index_location(vault_copy: Path) -> None:
    with Searcher(Config.for_vault(vault_copy)) as searcher:
        searcher.sync()
    assert (vault_copy / ".memory" / "index.db").is_file()
