import re
import runpy
import subprocess
import tempfile
from pathlib import Path

VAULT = Path(__file__).parents[1]
SCRIPT = VAULT / "skills/jerry-brain/scripts/suggest.py"


def test_suggestions_are_research_locations_only(tmp_path):
    suggest = runpy.run_path(str(SCRIPT))["suggest"]
    research = tmp_path / "02-Research"
    research.mkdir()
    (research / "Blender-Lighting.md").write_text("# Blender lighting\nPrivate note text.")
    (tmp_path / "private.md").write_text("Blender lighting")
    for number in range(40):
        (research / f"{number}.md").write_text("Unrelated note about roses.")
    found = suggest("Blender lighting", tmp_path)
    assert "02-Research/Blender-Lighting.md L" in found
    assert "Private note text" not in found
    assert "private.md" not in found
    assert not suggest("please keep going", tmp_path)
    assert not suggest("/jerry-brain Blender lighting", tmp_path)
    assert not suggest("Blender lighting", tmp_path / "missing")


def test_a_long_message_does_not_bury_the_question(tmp_path):
    suggest = runpy.run_path(str(SCRIPT))["suggest"]
    research = tmp_path / "02-Research"
    research.mkdir()
    (research / "Blender-Lighting.md").write_text("# Blender lighting\nArea lamps.")
    for number in range(40):
        (research / f"{number}.md").write_text("Unrelated note about roses.")
    filler = ". ".join(f"Filler{n}abc sentence{n}abc talks{n}abc" for n in range(20))
    question = ". How does Blender lighting behave?"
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
