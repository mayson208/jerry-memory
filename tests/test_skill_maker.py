import json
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
