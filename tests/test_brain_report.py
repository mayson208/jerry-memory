import json
import re

from scripts import brain_report as brain

NOTE = "[02-Research/Car-Paint.md] Use `Coat 1.0` and roughness 0.03 over 531 flakes.\nMore: x"
NEVER = re.compile(r"\[SYSTEM")


def user(text):
    return {"type": "user", "timestamp": "2026-12-29T10", "message": {"content": text}}


def reply(**block):
    return {"type": "assistant", "timestamp": "2026-12-29T11", "message": {"content": [block]}}


def tool(name, **given):
    return reply(type="tool_use", id="t", name=name, input=given)


def handed(text, event="UserPromptSubmit"):
    about = {"type": "hook_additional_context", "hookEvent": event, "content": [text]}
    return {"type": "attachment", "attachment": about}


def test_a_note_is_used_when_opened_or_when_its_details_turn_up():
    ask = user("paint the car")
    opened = tool("Read", file_path="C:/x/02-Research/Car-Paint.md")
    for later, how in (
        ([], ""),
        ([opened], "opened"),
        ([reply(type="text", text="I set roughness 0.03 and 531 flakes")], "details"),
        ([reply(type="text", text="I set roughness 0.03")], ""),
    ):
        chat = brain.read_chat([ask, handed(NOTE), *later], NEVER)
        assert chat["handed"] == {"Car-Paint": how}
    known = user("roughness 0.03 and 531 flakes, please")
    echo = reply(type="text", text="roughness 0.03 and 531 flakes")
    assert brain.read_chat([known, handed(NOTE), echo], NEVER)["handed"] == {"Car-Paint": ""}


def test_it_counts_messages_misses_searches_and_lessons():
    lesson = "Mason corrected this before.\n- [Cars] Deep (was: Lamps look flat)"
    script = "python C:/x/skills/jerry-brain/scripts/suggest.py paint"
    result = {"type": "tool_result", "tool_use_id": "t", "content": "No saved research found."}
    chat = brain.read_chat(
        [
            user("hello"),
            user("[SYSTEM] ping"),
            handed(lesson),
            tool("WebSearch", query="car wax"),
            tool("Read", file_path="02-Research/Car-Wax.md"),
            tool("Bash", command=script),
            {"type": "user", "message": {"content": [result]}},
        ],
        NEVER,
    )
    assert (chat["messages"], chat["helped"], chat["web"]) == (1, 0, ["car wax"])
    assert (chat["lookups"], chat["empty_lookups"]) == (1, 1)
    assert chat["found_alone"] == ["Car-Wax"]
    assert chat["lessons"] == ["Cars: Lamps look flat"]


def test_tests_the_vault_and_copies_are_not_real_work():
    row = {"messages": 1, "size": 1, "start": "a", "named": 0, "folder": "game"}
    rows = [
        row,
        {**row, "size": 2},
        {**row, "start": "b", "folder": "x-scratchpad-ab"},
        {**row, "start": "c", "named": 30},
        {**row, "start": "d", "messages": 0},
    ]
    assert brain.real_work(rows) == [{**row, "size": 2}]


def test_the_log_keeps_deleted_chats_and_holds_no_messages(tmp_path):
    folder = tmp_path / "chats" / "game"
    folder.mkdir(parents=True)
    lines = [user("my secret plan"), handed(NOTE)]
    chat = folder / "one.jsonl"
    chat.write_text("\n".join(map(json.dumps, lines)) + "\n{half", encoding="utf-8")
    log = tmp_path / "private" / "usage.jsonl"
    assert brain.collect(log, tmp_path / "chats", NEVER)[0]["handed"] == {"Car-Paint": ""}
    assert "secret" not in log.read_text(encoding="utf-8")
    chat.unlink()
    rows = brain.collect(log, tmp_path / "chats", NEVER)
    assert len(rows) == 1
    text = brain.report(rows, ["Car-Paint", "Car-Wax"], 2, 10)
    assert "0/1 Car-Paint" in text
    assert "Never came up\n  Car-Wax" in text


def test_a_lesson_failed_only_if_the_chat_had_it_before_the_message_that_repeats_it():
    lesson = "Mason corrected this before.\n- [Cars] Deep (was: Lamps look flat)"

    def at(minute, text):
        stamp = f"2026-12-30T10:{minute}:00.000Z"
        return {"type": "user", "timestamp": stamp, "message": {"content": text}}

    chat = brain.read_chat([at(10, "headlights"), handed(lesson), at(20, "still flat")], NEVER)
    row = {"when": "2026-12-30", "kind": "again", "lesson": "Cars: Lamps look flat"}
    first = {**row, "session": "c", "at": "2026-12-30T10:11:00.000000+00:00"}
    later = {**first, "at": "2026-12-30T10:21:00.000000+00:00"}
    chats = {"c": chat}
    assert brain.failed(first, chats) is False  # it came with the correction itself
    assert brain.failed(later, chats) is True
    assert brain.failed({**later, "lesson": "Cars: Paint"}, chats) is False
    assert brain.failed({**later, "session": "gone"}, chats) is None
    assert brain.failed({**row, "when": "2026-12-28"}, chats) is False
    new = {"when": "2026-12-28", "kind": "new", "lesson": "Guns: x", "backfilled": True}
    text = "\n".join(brain.corrections([new, later, {**later, "session": "gone"}], chats))
    assert "1 new, 2 repeats" in text
    assert "already had the lesson: 1 (1 more cannot be told)" in text
    assert "1 of these dates were filled in" in text
