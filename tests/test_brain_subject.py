import json
import runpy
import tempfile
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[1] / "skills/jerry-brain/scripts/suggest.py"
BRAIN = runpy.run_path(str(SCRIPT))
SEATS = "Use the seat rail, bolster, headrest and stitching sizes from the drawing. "
ABOUT = "The seat bolster and headrest are done, the stitching on the rail is next."


@pytest.fixture
def ask(tmp_path, monkeypatch):
    """Sends a message in a chat with these earlier turns, and returns what the hook adds."""
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path))
    research = tmp_path / "02-Research"
    research.mkdir()
    (research / "Recaro.md").write_text(f"# Recaro\n\n## Summary\n{SEATS * 3}\n")
    for number in range(40):
        (research / f"{number}.md").write_text("Unrelated note about roses. " * 10)

    def send(prompt, *turns, session="s", tail=None):
        lines = []
        for mine, reply in turns:
            lines.append({"type": "user", "message": {"content": mine}})
            block = {"type": "text", "text": reply}
            lines.append({"type": "assistant", "message": {"content": [block]}})
        chat = tmp_path / "chat.jsonl"
        chat.write_text("\n".join(map(json.dumps, lines)) + (tail or ""), encoding="utf-8")
        message = {"prompt": prompt, "session_id": session, "transcript_path": str(chat)}
        return BRAIN["answer"](message, tmp_path)

    return send


def test_a_short_message_gets_the_note_on_the_subject_of_the_chat_once(ask):
    turns = [("ok", ABOUT), ("nice", ABOUT), ("go on", ABOUT)]
    assert "[02-Research/Recaro.md]" in ask("run it for me", *turns)
    assert not ask("run it for me", *turns)


def test_a_passing_remark_is_not_the_subject(ask):
    other = "The weather page loads faster now."
    assert not ask("run it for me", ("ok", ABOUT), ("nice", other), ("go on", other))


def test_a_change_of_subject_stays_silent(ask):
    turns = [("ok", ABOUT)] * 3
    question = "How much money do concurrent players bring in for a developer every month?"
    assert not ask(question, *turns)


def test_a_missing_empty_or_half_written_chat_does_no_harm(ask, tmp_path):
    assert not ask("run it for me")
    assert "Recaro" in ask("run it", *[("ok", ABOUT)] * 3, tail='\n{"message": "hal')
    gone = {"prompt": "run it", "session_id": "x", "transcript_path": str(tmp_path / "gone")}
    assert not BRAIN["answer"](gone, tmp_path)


def test_only_the_end_of_a_long_chat_is_read(tmp_path):
    line = json.dumps({"type": "user", "message": {"content": "old words " * 50}})
    last = json.dumps({"type": "user", "message": {"content": "the newest message"}})
    chat = tmp_path / "long.jsonl"
    count = BRAIN["TAIL"] // len(line) + 100
    chat.write_text((line + "\n") * count + last, encoding="utf-8")
    said = BRAIN["recent"](chat, "x")
    assert len(said) == BRAIN["RECENT"]
    assert said[-1] == "the newest message"
