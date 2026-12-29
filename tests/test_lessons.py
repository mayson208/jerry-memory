import json
import runpy
import tempfile
from pathlib import Path

import pytest

VAULT = Path(__file__).parents[1]
SCRIPTS = VAULT / "skills/jerry-brain/scripts"
BRAIN = runpy.run_path(str(SCRIPTS / "suggest.py"))
LESSON = runpy.run_path(str(SCRIPTS / "lesson.py"))
TABLE = (
    "# Corrections\n\n"
    "| Subject | What was wrong | What Mason wants | Times | Skill | Comes up with |\n"
    "|---|---|---|---:|---|---|\n"
    "| Cars | Lamps look flat | Depth behind a clear cover | 4 | | headlights · car lights |\n"
    "| Cars | Paint is hazy | Deep and glossy | 2 | | car paint |\n"
)


@pytest.fixture
def vault(tmp_path, monkeypatch):
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path))
    (tmp_path / "05-Preferences").mkdir()
    (tmp_path / "05-Preferences/Corrections.md").write_text(TABLE, encoding="utf-8")
    return tmp_path


def said(vault, prompt, session="s", **extra):
    out = BRAIN["answer"]({"prompt": prompt, "session_id": session, **extra}, vault)
    return json.loads(out)["hookSpecificOutput"]["additionalContext"] if out else ""


def run(vault, *args):
    return LESSON["main"](list(args), vault / "waiting.jsonl", vault)


def table(vault):
    return (vault / "05-Preferences/Corrections.md").read_text(encoding="utf-8")


def test_a_matching_message_is_handed_the_lesson_once_a_session(vault):
    first = said(vault, "Give the Supra new headlights")
    assert "[Cars] Depth behind a clear cover (was: Lamps look flat)" in first
    assert "glossy" not in first
    assert not said(vault, "Now the headlights of the GT-R")
    assert said(vault, "Now the headlights of the GT-R", session="other")


def test_an_unrelated_message_and_a_web_search_get_no_lesson(vault):
    assert not said(vault, "Write a poem about the sea")
    search = {"tool_input": {"query": "headlights"}, "hook_event_name": "PreToolUse"}
    assert not BRAIN["answer"]({**search, "session_id": "s"}, vault)


def test_a_correction_asks_for_a_lesson_once_a_session(vault):
    assert BRAIN["LEARN"] in said(vault, "The scope just doesn't look right")
    assert not said(vault, "It still looks off")


@pytest.mark.parametrize(
    "text",
    [
        "this is no where near what I want",
        "the jump timing is a little too generous",
        "I don't like the grip",
        "it doesn\u2019t quite look accurate",
    ],
)
def test_it_hears_a_correction(text):
    assert BRAIN["corrects"](text)


@pytest.mark.parametrize(
    "text",
    [
        "looks great, commit it",
        "what should we do next?",
        "I don't really feel too strongly about it",
        "```\nthis is wrong and looks bad\n```",
        "it looks wrong " + "and more brief " * 300,
    ],
)
def test_it_leaves_other_messages_alone(text):
    assert not BRAIN["corrects"](text)


def test_a_new_lesson_reaches_the_public_table_only_after_approval(vault):
    assert run(vault, "add", "Guns", "Scope too big", "A small sight", "scope · gun sight") == 0
    assert run(vault, "add", "Maps", "Too dark", "Readable at night", "night map") == 0
    assert table(vault) == TABLE
    assert "Guns" not in said(vault, "Add a scope to the rifle")
    assert run(vault, "approve", "1") == 0
    assert table(vault) == TABLE + (
        "| Guns | Scope too big | A small sight | 1 | | scope · gun sight |\n"
    )
    assert "A small sight" in said(vault, "Add a scope to the rifle")
    assert run(vault, "drop", "all") == 0
    assert "Too dark" not in table(vault)
    assert (vault / "waiting.jsonl").read_text() == ""


def test_a_repeated_lesson_counts_up_after_approval(vault):
    assert run(vault, "again", "Cars") == 1  # fits two lessons
    assert run(vault, "again", "lamps flat") == 0
    assert "| 4 |" in table(vault)
    run(vault, "approve", "all")
    assert "| Lamps look flat | Depth behind a clear cover | 5 |" in table(vault)
    assert "| Paint is hazy | Deep and glossy | 2 |" in table(vault)


def test_the_history_keeps_the_day_mason_said_it_and_no_dropped_ones(vault, monkeypatch):
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "chat-1")
    run(vault, "add", "Guns", "Scope too big", "A small sight", "gun scope")
    run(vault, "add", "Maps", "Too dark", "Readable at night", "night map")
    run(vault, "again", "lamps flat")
    waiting = vault / "waiting.jsonl"
    rows = [json.loads(line) for line in waiting.read_text("utf-8").splitlines()]
    waiting.write_text(
        "".join(json.dumps({**row, "when": "2026-12-01"}) + "\n" for row in rows), "utf-8"
    )
    assert not (vault / "corrections.jsonl").exists()
    run(vault, "drop", "2")
    run(vault, "approve", "all")
    kept = [json.loads(x) for x in (vault / "corrections.jsonl").read_text("utf-8").splitlines()]
    assert [(row["when"], row["session"], row["kind"], row["lesson"]) for row in kept] == [
        ("2026-12-01", "chat-1", "new", "Guns: Scope too big"),
        ("2026-12-01", "chat-1", "again", "Cars: Lamps look flat"),
    ]
    assert all(row["at"] for row in kept)


@pytest.mark.parametrize(
    "cells",
    [
        ("Cars", "Flat", "Deep"),
        ("Cars", "Flat", "x" * 200, "car lamps"),
        ("Cars", "Flat", "mail someone@example.com", "car lamps"),
        ("Cars", "Flat", "see C:/Users/Someone/x", "car lamps"),
        ("Cars", "Flat", "Deep", "the · car lamps"),
    ],
)
def test_a_bad_or_private_lesson_is_refused(vault, cells):
    assert run(vault, "add", *cells) == 1
    assert not (vault / "waiting.jsonl").exists()


def test_a_wrong_number_changes_nothing(vault):
    run(vault, "add", "Guns", "Scope too big", "A small sight", "gun scope")
    with pytest.raises(SystemExit):
        run(vault, "approve", "2")
    assert table(vault) == TABLE


def test_every_row_of_the_real_table_can_come_up():
    text = (VAULT / "05-Preferences/Corrections.md").read_text(encoding="utf-8")
    rows = [line for line in text.split("\n") if line.startswith("| ")][1:]
    lessons = BRAIN["read_lessons"](VAULT)
    assert len(lessons) == len(rows)
    assert all(lesson.asked for lesson in lessons)
