import json
import runpy
import tempfile
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[1] / "skills/jerry-brain/scripts/remind.py"


@pytest.fixture
def ask(tmp_path, monkeypatch):
    """Ends a session that used these tools, and returns what the hook says."""
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path))
    remind = runpy.run_path(str(SCRIPT))["remind"]

    def end(session, *uses, **extra):
        transcript = tmp_path / f"{session}.jsonl"
        blocks = [
            {"type": "tool_use", "id": f"call{k}", "name": n, "input": i}
            for k, (n, i) in enumerate(uses)
        ]
        lines = [
            {"message": {"content": "hello"}},
            *({"message": {"content": [b]}} for b in blocks),
        ]
        transcript.write_text("\n".join(json.dumps(line) for line in lines), encoding="utf-8")
        return remind({"session_id": session, "transcript_path": str(transcript), **extra})

    return end


SEARCH = ("WebSearch", {"query": "WebView2"})


def test_research_without_a_note_is_asked_for_once(ask):
    assert json.loads(ask("one", SEARCH, SEARCH, SEARCH))["decision"] == "block"
    assert not ask("one", SEARCH, SEARCH, SEARCH)


def test_nothing_is_asked_after_a_quick_check_or_a_saved_note(ask):
    assert not ask("quick", SEARCH, SEARCH)
    note = ("Write", {"file_path": "C:\\vault\\02-Research\\Windows.md", "content": "x"})
    assert not ask("saved", SEARCH, SEARCH, SEARCH, note)
    # Reading a note is not saving one.
    read = ("Read", {"file_path": "C:\\vault\\02-Research\\Windows.md"})
    assert ask("read", SEARCH, SEARCH, SEARCH, read)


def test_a_session_already_held_open_may_end(ask):
    assert not ask("held", SEARCH, SEARCH, SEARCH, stop_hook_active=True)


def test_a_call_written_twice_in_the_transcript_counts_once(ask, tmp_path):
    ask("twice", SEARCH, SEARCH)
    transcript = tmp_path / "twice.jsonl"
    text = transcript.read_text(encoding="utf-8")
    transcript.write_text(text + "\n" + text, encoding="utf-8")
    unsaved = runpy.run_path(str(SCRIPT))["unsaved"]
    assert not unsaved(transcript)
    transcript.write_text(text + "\n" + text.replace("call1", "call2"), encoding="utf-8")
    assert unsaved(transcript)
