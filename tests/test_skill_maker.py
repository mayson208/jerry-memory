import json
import re
import runpy
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
MAKER = ROOT / "scripts/skill_maker.py"
MECHANISM = ROOT / "skills/realistic-mechanical-models/scripts/check_mechanism.py"
WORDS = "ten plain words that say what has to be done here"
GOOD = f"""---
name: good-skill
description: Does a thing. Use when Mason wants the thing.
---
## Steps
1. {WORDS}
## Mistakes already made
- {WORDS}
## Check before showing it
- {WORDS}
## Notes
- `02-Research/Note.md`: {WORDS}
"""


def test_every_skill_here_is_short_and_complete():
    check = runpy.run_path(str(MAKER))["check"]
    folders = [p.parent for p in (ROOT / "skills").glob("*/SKILL.md")]
    assert folders
    assert {f.name: check(f) for f in folders if f.name != "jerry-brain" and check(f)} == {}


@pytest.mark.parametrize(
    ("old", "new", "problem"),
    [
        ("", "", None),
        ("## Steps", "extra\n" * 100 + "## Steps", "lines: at most 100"),
        ("## Check before showing it", "## Other", "'## Check before showing it' section"),
        ("Note.md", "Gone.md", "missing note: Gone.md"),
        ("Use when", "For when", "Use when"),
        ("1. ten", "1. run scripts/gone.py ten", "missing script: gone.py"),
    ],
)
def test_the_checker_refuses_a_weak_skill(tmp_path, old, new, problem):
    (tmp_path / "02-Research").mkdir()
    (tmp_path / "02-Research/Note.md").write_text("# Note")
    folder = tmp_path / "good-skill"
    folder.mkdir()
    (folder / "SKILL.md").write_text(GOOD.replace(old, new, 1) if old else GOOD)
    found = runpy.run_path(str(MAKER))["check"](folder, tmp_path)
    assert found == [] if problem is None else any(problem in line for line in found)


def sheet(**motion):
    """The engine of the GR86 as it really is, from the research note."""
    example = runpy.run_path(str(MECHANISM))["EXAMPLE"]
    return {**json.loads(json.dumps(example)), "motion": {**example["motion"], **motion}}


def test_the_mechanism_check_accepts_the_real_engine_and_refuses_the_first_model():
    check = runpy.run_path(str(MECHANISM))["check"]
    assert check(sheet()) == []

    wrong = sheet()
    wrong["sizes"][1]["model"] = 170
    assert check(wrong) == ["cylinder spacing: model 170, real 113 (+50%)"]

    # Cams set as if it fired 1-2-3-4.
    in_order = {"1": 470, "2": 650, "3": 110, "4": 290}
    assert any("intake valve" in line for line in check(sheet(intake_peak=in_order)))
    assert any("from the top" in line for line in check(sheet(firing_order=[1, 2, 3, 4])))


def test_the_mechanism_check_stops_at_a_missing_or_guessed_overall_size(tmp_path):
    missing = sheet()
    missing["sizes"][0].update(real=None)
    guessed = sheet()
    guessed["sizes"][0].update(source="guess")
    for name, bad, said in (("a", missing, "Look it up"), ("b", guessed, "cannot be a guess")):
        path = tmp_path / f"{name}.json"
        path.write_text(json.dumps(bad))
        run = subprocess.run(
            [sys.executable, str(MECHANISM), str(path)], capture_output=True, text=True
        )
        assert run.returncode == 1
        assert said in run.stdout


def test_the_prop_check_accepts_the_built_corner_and_refuses_what_does_not_belong():
    script = runpy.run_path(str(ROOT / "skills/lived-in-game-maps/scripts/check_props.py"))
    good = json.dumps(script["EXAMPLE"])
    assert script["check"](json.loads(good)) == []

    def wrong(change):
        sheet = json.loads(good)
        change(sheet)
        return " / ".join(script["check"](sheet))

    assert "no cause" in wrong(lambda s: s["props"][0].update(cause=""))
    assert "a real one is 1.83" in wrong(lambda s: s["props"][0].update(size=[1.16, 2.4, 0.78]))
    assert "sticks out 0.4 m" in wrong(lambda s: s["props"][4].update(sticks_out=0.4))
    assert "same angle" in wrong(lambda s: s["props"][3].update(yaw=2))
    assert "end is loose" in wrong(lambda s: s["lines"][0].update(to="nothing"))
    assert "nothing above it" in wrong(lambda s: s["marks"][0].update(under="a wall"))
    assert "no lamp" in wrong(lambda s: s["lights"][0].update(fixture="moon"))
    assert "0 small props" in wrong(lambda s: s.update(props=s["props"][:5]))


TUNING = ROOT / "skills/movement-that-feels-good/scripts/check_tuning.py"


def test_the_movement_numbers_are_the_ones_in_the_note():
    note = (ROOT / "02-Research/Movement-Moves-Library.md").read_text(encoding="utf-8")
    rows = {r.split("|")[1].strip(): r for r in note.split("\n") if r.startswith("| ")}
    script = runpy.run_path(str(TUNING))
    numbers = script["LIKED"] | script["BUILT"]
    places = {
        "Run": "runSpeed runAcceleration brake",
        "Jump": "jumpSpeed gravity coyoteTicks jumpBufferTicks",
        "Air steering": "airControl airDrag",
        "Dash": "dashSpeed dashTicks dashCooldown airDashes",
        "Dash down": "dashDownSpeed",
        "Slide": "slideBoost slideBoostMaxSpeed slideFriction slideBoostCooldown",
        "Wall run and climb": "wallRunSpeed wallTicksMax",
        "Wall jump": "wallJumpOut wallJumpUp",
        "Momentum": "momentumGain momentumMax",
    }
    checked = {"perfectTicks", "perfectWallTicks", "mistimeLoss", "wallBounceAngle"}
    assert "within 1 tick (" in note
    assert "Wall jumps get 3." in note
    assert "costs 35%" in note
    assert "at least 30 degrees" in note
    assert tuple(
        numbers[n] for n in ("perfectTicks", "perfectWallTicks", "mistimeLoss", "wallBounceAngle")
    ) == (1, 3, 0.35, 30)
    for row, names in places.items():
        held = {float(n) for n in re.findall(r"\d+(?:\.\d+)?", rows[row])}
        for name in names.split():
            assert numbers[name] in held, f"{name} is not in the row {row}"
            checked.add(name)
    assert checked == set(numbers)


def test_the_tuning_check_sees_a_saved_slider_that_changes_a_liked_number(tmp_path):
    code, saved = tmp_path / "Move.cs", tmp_path / "movement.json"
    code.write_text(
        "public float dashSpeed = 14f;\npublic int dashTicks = 10;\n"
        "public Act slash = new Act { windup = 4, active = 6, cancelOpen = 5 };"
    )
    saved.write_text(json.dumps({"move": {"dashSpeed": 20, "slash": {"cancelOpen": 4}}}))

    def run(*files):
        out = subprocess.run(
            [sys.executable, str(TUNING), *map(str, files)], capture_output=True, text=True
        )
        return out.returncode, out.stdout

    assert run(code)[0] == 0
    failed, said = run(code, saved)
    assert failed == 1
    assert "WRONG  dashSpeed: 20, Mason liked 14" in said
    assert "movement.json overrides 14 with 20" in said
