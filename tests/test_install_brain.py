"""Installing the brain must keep every other tool's hooks, and be easy to undo."""

import json
import runpy
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[1] / "scripts/install_brain.py"
OLD = "python C:/x/skills/jerry-brain/scripts/suggest.py --old"
OTHERS = {
    "model": "opus",
    "hooks": {
        "Stop": [{"hooks": [{"type": "command", "command": "room idle", "async": True}]}],
        "PreToolUse": [{"matcher": "*", "hooks": [{"type": "command", "command": "orca"}]}],
    },
}


@pytest.fixture
def claude(tmp_path):
    before = json.loads(json.dumps(OTHERS))
    before["hooks"]["UserPromptSubmit"] = [{"hooks": [{"type": "command", "command": OLD}]}]
    (tmp_path / "settings.json").write_text(json.dumps(before))
    scripts = tmp_path / "skills/jerry-brain/scripts"
    scripts.mkdir(parents=True)
    (scripts / "suggest.py").write_text("old")
    (scripts / "gone.py").write_text("old")
    return tmp_path


def commands(claude):
    settings = json.loads((claude / "settings.json").read_text(encoding="utf-8"))
    hooks = [
        (event, group.get("matcher"), hook["command"])
        for event, groups in settings["hooks"].items()
        for group in groups
        for hook in group["hooks"]
    ]
    mine = [(event, matcher) for event, matcher, said in hooks if "jerry-brain" in said]
    return (
        settings,
        sorted(mine, key=str),
        [said for *_, said in hooks if "jerry-brain" not in said],
    )


def test_install_back_and_off_keep_other_hooks(claude):
    main = runpy.run_path(str(SCRIPT))["main"]
    scripts = claude / "skills/jerry-brain/scripts"

    assert main([], claude) == 0
    settings, mine, others = commands(claude)
    assert mine == [("PreToolUse", "WebSearch"), ("Stop", None), ("UserPromptSubmit", None)]
    assert (settings["model"], others) == ("opus", ["room idle", "orca"])
    assert OLD not in json.dumps(settings)
    assert (scripts / "suggest.py").read_text(encoding="utf-8") != "old"
    assert not (scripts / "gone.py").exists()

    assert main(["--back"], claude) == 0
    settings, mine, others = commands(claude)
    assert mine == [("UserPromptSubmit", None)]
    assert OLD in json.dumps(settings)
    assert others == ["room idle", "orca"]
    assert (scripts / "gone.py").read_text() == "old"

    assert main(["--off"], claude) == 0
    settings, mine, _ = commands(claude)
    assert not mine
    assert settings == OTHERS


def test_nothing_to_go_back_to(tmp_path):
    (tmp_path / "settings.json").write_text("{}")
    assert runpy.run_path(str(SCRIPT))["main"](["--back"], tmp_path) == 1
