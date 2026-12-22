"""Folder demotion (ADR-0014): hits from demoted top-level folders move down a fixed number of
places, keeping relative order within each group."""

from __future__ import annotations

from pathlib import Path

from jerry_memory.config import DEMOTE_RANKS, DEMOTED_DIRS, Config
from jerry_memory.search import Searcher

QUERY = "keeper lighthouse lamp"
WIDE = {"k": 50, "token_budget": None, "max_per_note": 100}


def _notes(vault: Path, demote_dirs: tuple[str, ...]) -> list[str]:
    with Searcher(Config.for_vault(vault), demote_dirs=demote_dirs) as searcher:
        return [h.note_id for h in searcher.search(QUERY, **WIDE).hits]


def _top_dir(note_id: str) -> str:
    return note_id.split("/", 1)[0]


def test_session_logs_are_demoted_by_default() -> None:
    assert DEMOTED_DIRS == ("06-Sessions",)
    assert DEMOTE_RANKS == 3


def test_no_demotion_and_absent_folder_leave_the_order_alone(vault_copy: Path) -> None:
    plain = _notes(vault_copy, ())
    assert len(plain) > DEMOTE_RANKS + 1
    assert _notes(vault_copy, ("06-Sessions",)) == plain  # the fixture has no such folder


def test_demoted_hits_move_down_but_keep_their_order(vault_copy: Path) -> None:
    plain = _notes(vault_copy, ())
    folder = _top_dir(plain[0])
    demoted = _notes(vault_copy, (folder,))
    assert sorted(demoted) == sorted(plain)  # nothing dropped
    assert all(_top_dir(n) != folder for n in demoted[:DEMOTE_RANKS])
    in_folder = [n for n in plain if _top_dir(n) == folder]
    others = [n for n in plain if _top_dir(n) != folder]
    assert [n for n in demoted if _top_dir(n) == folder] == in_folder
    assert [n for n in demoted if _top_dir(n) != folder] == others
    # a demoted hit is shifted exactly DEMOTE_RANKS places, not sent to the bottom
    assert demoted.index(plain[0]) == DEMOTE_RANKS
