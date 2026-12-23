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
