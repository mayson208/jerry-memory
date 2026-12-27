import json
import os
import re
import runpy
import subprocess
import sys
import tempfile
from pathlib import Path

VAULT = Path(__file__).parents[1]
SCRIPT = VAULT / "skills/jerry-brain/scripts/suggest.py"


def test_a_suggestion_is_the_summary_of_a_research_note(tmp_path):
    suggest = runpy.run_path(str(SCRIPT))["suggest"]
    research = tmp_path / "02-Research"
    research.mkdir()
    (research / "Blender-Lighting.md").write_text(
        "# Blender lighting\n**Why:** a reason\n\n## Summary\nUse one big lamp.\n\n"
        "## Findings\nUnasked details.\n\n## Sources\n- Blender lighting manual\n"
    )
    (tmp_path / "private.md").write_text("Blender lighting")
    for number in range(40):
        (research / f"{number}.md").write_text("Unrelated note about roses.")
    found = suggest("Blender lighting", tmp_path)
    assert "[02-Research/Blender-Lighting.md] Use one big lamp." in found
    assert "Unasked details" not in found
    assert "a reason" not in found
    assert "private.md" not in found
    assert not suggest("please keep going", tmp_path)
    assert not suggest("/jerry-brain Blender lighting", tmp_path)
    assert not suggest("Blender lighting", tmp_path / "missing")


def test_it_points_at_a_section_with_an_answer_never_at_sources_or_bare_headings(tmp_path):
    suggest = runpy.run_path(str(SCRIPT))["suggest"]
    vault = small_vault(tmp_path)
    detail = "Hallucination drops when the model may say that the notes hold no answer. " * 3
    (vault / "02-Research/RAG-Abstention.md").write_text(
        "# RAG Abstention\n\n## Summary\nLet it stay silent.\n\n## RAG hallucination\n\n"
        f"### Rules that work\n{detail}\n\n## Sources\n" + "- RAG hallucination paper\n" * 20
    )
    lines = (vault / "02-Research/RAG-Abstention.md").read_text().split("\n")
    more = re.search(r'More: "(.+)", lines (\d+)-(\d+)', suggest("RAG hallucination", vault))
    assert more[1] == "Rules that work"
    assert lines[int(more[2]) - 1] == "### Rules that work"
    assert "Sources" not in lines[int(more[3]) - 1]


def test_two_summaries_stay_within_the_token_limit(tmp_path):
    suggest = runpy.run_path(str(SCRIPT))["suggest"]
    research = tmp_path / "02-Research"
    research.mkdir()
    long = "This sentence about lamps goes on for quite a while. " * 100
    for name in ("Alpha", "Beta", "Gamma"):
        text = f"# {name}\n**Asked as:** dramatic lamps\n\n## Summary\n{long}\n\n## Lamps\n{long}"
        (research / f"{name}.md").write_text(text)
    found = suggest("I need dramatic lamps", tmp_path)
    assert found.count("[02-Research/") == 2
    assert len(found) / 4 <= 350
    assert "while.\n" in found  # cut at the end of a sentence


def test_everyday_words_find_a_note_only_when_they_stand_together(tmp_path):
    suggest = runpy.run_path(str(SCRIPT))["suggest"]
    vault = small_vault(tmp_path)
    (vault / "02-Research/Studio.md").write_text(
        "# Studio\n**Asked as:** car looks fake \u00b7 M4\n\n## Summary\nReflect big panels.",
        encoding="utf-8",
    )
    assert "Studio.md" in suggest("ok so why does my car still look so fake", vault)
    assert "Studio.md" in suggest("start on the M4 next", vault)
    apart = "The car is done and saved. " + "Now something else entirely. " * 5 + "It looks fake."
    assert not suggest(apart, vault)


def test_short_words_are_not_cut_into_everyday_ones():
    stem = runpy.run_path(str(SCRIPT))["stem"]
    assert stem("notes") == stem("note") != stem("not")
    assert stem("models") == stem("modeling") == stem("modelling")


def test_the_hook_answers_messages_and_web_searches_and_survives_bad_input(tmp_path, monkeypatch):
    script = runpy.run_path(str(SCRIPT))
    vault = small_vault(tmp_path)
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path))
    search = {
        "hook_event_name": "PreToolUse",
        "session_id": "one",
        "tool_name": "WebSearch",
        "tool_input": {"query": "RAG abstention"},
    }
    said = json.loads(script["answer"](search, vault))["hookSpecificOutput"]
    assert said["hookEventName"] == "PreToolUse"
    assert "When to answer" in said["additionalContext"]
    assert "permissionDecision" not in said  # the search still runs
    assert not script["answer"]({"prompt": "RAG abstention", "session_id": "one"}, vault)
    for bad in ("", "not json", "{}", '{"prompt": null}', '{"tool_input": {}}'):
        run = subprocess.run(
            [sys.executable, str(SCRIPT)], input=bad, capture_output=True, text=True
        )
        assert (run.returncode, run.stdout, run.stderr) == (0, "", "")


def test_a_long_message_does_not_bury_the_question(tmp_path):
    suggest = runpy.run_path(str(SCRIPT))["suggest"]
    research = tmp_path / "02-Research"
    research.mkdir()
    (research / "Blender-Lighting.md").write_text("# Blender lighting\nArea lamps.")
    for number in range(40):
        (research / f"{number}.md").write_text("Unrelated note about roses.")
    filler = ". ".join(f"Filler{n}abc sentence{n}abc talks{n}abc" for n in range(20))
    question = ". How does Blender lighting work?"
    assert "Blender-Lighting.md" in suggest(filler + question, tmp_path)
    code = ". See `Blender lighting` in C:/Blender/lighting.txt"
    assert not suggest(filler + code, tmp_path)


def small_vault(tmp_path):
    research = tmp_path / "02-Research"
    research.mkdir()
    (research / "RAG-Abstention.md").write_text("# RAG Abstention\nWhen to answer.")
    (research / "Neon-Terms.md").write_text("# Neon terms\nThe chatbot glow of a sofa carpet.")
    (research / "_INDEX.md").write_text(
        "- [[RAG-Abstention]] \u2014 hallucinations\n- [[Neon-Terms]] \u2014 signs\n",
        encoding="utf-8",
    )
    for number in range(40):
        (research / f"{number}.md").write_text("Unrelated note about roses.")
    return tmp_path


def test_a_note_is_found_by_an_abbreviation_and_by_its_index_line(tmp_path):
    suggest = runpy.run_path(str(SCRIPT))["suggest"]
    vault = small_vault(tmp_path)
    assert "RAG-Abstention.md" in suggest("RAG abstention", vault)
    assert "RAG-Abstention.md" in suggest("RAG hallucination", vault)  # index has the plural


def test_words_in_the_text_alone_suggest_nothing(tmp_path):
    suggest = runpy.run_path(str(SCRIPT))["suggest"]
    vault = small_vault(tmp_path)
    assert not suggest("move the sofa off the carpet", vault)
    # Someone looking it up on purpose does get it, but not on half a match.
    assert "Neon-Terms.md" in suggest("sofa carpet", vault, asked=True)
    assert not suggest("sofa pancakes", vault, asked=True)


def test_a_note_is_found_by_its_text_when_no_phrase_or_title_says_it(tmp_path):
    suggest = runpy.run_path(str(SCRIPT))["suggest"]
    vault = small_vault(tmp_path)
    (vault / "02-Research/Studio.md").write_text(
        "# Studio\n**Asked as:** car looks fake\n\n## Summary\nReflect big panels.\n\n"
        "## Paint\nMetallic flakes turn grainy when the noise scale is tiny; raise the roughness."
    )
    # Real notes are long. Among notes of five words, this one would count as rambling.
    (vault / "02-Research/Roses.md").write_text("# Roses\n" + "Prune them in early spring. " * 200)
    grainy = "why do metallic flakes turn grainy, should I raise the roughness or the noise scale?"
    assert "Studio.md" in suggest(grainy, vault)
    # The same words, but most of the message is about something else.
    other = "the grainy scale of our kitchen shows wrong grams for flour, sugar, butter and yeast"
    assert not suggest(other, vault)


def test_messages_written_by_a_program_are_ignored(tmp_path):
    suggest = runpy.run_path(str(SCRIPT))["suggest"]
    vault = small_vault(tmp_path)
    for start in ["[SYSTEM NOTIFICATION] ", "<task> ", "From the coordinating thread. "]:
        assert not suggest(start + "RAG abstention", vault)


def test_a_session_hears_of_a_note_once(tmp_path, monkeypatch):
    once = runpy.run_path(str(SCRIPT))["once"]
    vault = small_vault(tmp_path)
    memos = tmp_path / "memos"
    memos.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(memos))
    assert "RAG-Abstention.md" in once("RAG abstention", "one", vault)
    assert not once("RAG abstention", "one", vault)
    assert "RAG-Abstention.md" in once("RAG abstention", "two", vault)


def test_every_research_note_has_a_line_in_the_index():
    # Only notes in Git: a note someone is still writing must not break the checks.
    command = ["git", "-c", "core.quotepath=off", "ls-files", "02-Research/*.md"]
    listing = subprocess.run(command, cwd=VAULT, capture_output=True, encoding="utf-8", check=True)
    notes = {Path(line).stem for line in listing.stdout.splitlines()} - {"_INDEX"}
    index = (VAULT / "02-Research/_INDEX.md").read_text(encoding="utf-8")
    listed = set(re.findall(r"^- \[\[([^\]|]+)", index, flags=re.M))
    assert notes
    assert not notes - listed


def test_the_brain_can_be_switched_off_for_a_comparison():
    message = json.dumps({"prompt": "fix z fighting on decals"})
    said = [
        subprocess.run(
            [sys.executable, "-X", "utf8", str(SCRIPT)],
            input=message,
            capture_output=True,
            encoding="utf-8",
            env={**os.environ, "JERRY_BRAIN": switch},
        ).stdout
        for switch in ("on", "off")
    ]
    assert "Blender-Model-QA" in said[0] or not (Path.home() / "Desktop/JERRY-MEMORY").exists()
    assert said[1] == ""
