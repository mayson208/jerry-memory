import runpy
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "skills/jerry-brain/scripts/suggest.py"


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
