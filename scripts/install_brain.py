"""Switches the brain on, back or off for every Claude Code chat on this PC.

Usage: python scripts/install_brain.py          install the version in this repo
       python scripts/install_brain.py --back   the version before the last install
       python scripts/install_brain.py --off    no automatic suggestions; the skill stays

Copies skills/jerry-brain to ~/.claude/skills/ and sets its hooks in ~/.claude/settings.json. Every
install first saves both in ~/.claude/backups/. Hooks of other tools are never touched.
"""

from __future__ import annotations

import json
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
CLAUDE = Path.home() / ".claude"
MINE = "jerry-brain/scripts/"  # how a hook of ours is recognised


def is_mine(hook: dict) -> bool:
    return MINE in str(hook.get("command", "")).replace("\\", "/")


def wanted(claude: Path) -> list[tuple[str, dict]]:
    python = (VAULT / ".venv/Scripts/python.exe").as_posix()

    def run(script: str) -> dict:
        path = (claude / "skills" / MINE / script).as_posix()
        return {"type": "command", "command": f"{python} -I -X utf8 {path}", "timeout": 5}

    return [
        ("UserPromptSubmit", {"hooks": [run("suggest.py")]}),
        ("PreToolUse", {"matcher": "WebSearch", "hooks": [run("suggest.py")]}),
        ("Stop", {"hooks": [run("remind.py")]}),
    ]


def ours(settings: dict) -> list[tuple[str, dict]]:
    found = []
    for event, groups in settings.get("hooks", {}).items():
        for group in groups:
            if mine := [hook for hook in group["hooks"] if is_mine(hook)]:
                found.append((event, {**group, "hooks": mine}))
    return found


def with_hooks(settings: dict, groups: list[tuple[str, dict]]) -> dict:
    """The same settings, with these groups as the only ones of ours."""
    settings = json.loads(json.dumps(settings))
    hooks = settings.setdefault("hooks", {})
    for event in list(hooks):
        rest = []
        for group in hooks[event]:
            kept = [hook for hook in group["hooks"] if not is_mine(hook)]
            if kept:
                rest.append({**group, "hooks": kept})
        hooks[event] = rest
        if not rest:
            del hooks[event]
    for event, group in groups:
        hooks.setdefault(event, []).append(group)
    return settings


def save(path: Path, settings: dict) -> None:
    text = json.dumps(settings, indent=2, ensure_ascii=False) + "\n"
    json.loads(text)
    new = path.with_suffix(".new")
    new.write_text(text, encoding="utf-8")
    os.replace(new, path)  # never a half-written settings file


def copy_skill(source: Path, claude: Path) -> None:
    target = claude / "skills/jerry-brain"
    skip = shutil.ignore_patterns("__pycache__")
    shutil.copytree(source, target, ignore=skip, dirs_exist_ok=True)
    for path in sorted(target.rglob("*"), reverse=True):
        if not (source / path.relative_to(target)).exists():
            shutil.rmtree(path) if path.is_dir() else path.unlink()


def main(args: list[str], claude: Path = CLAUDE) -> int:
    path = claude / "settings.json"
    settings = json.loads(path.read_text(encoding="utf-8"))
    backups = claude / "backups"
    if "--off" in args:
        save(path, with_hooks(settings, []))
        print("Off. Turn on again: python scripts/install_brain.py")
        return 0
    if "--back" in args:
        saved = sorted(backups.glob("jerry-brain-2*"))
        if not saved:
            print(f"No earlier version in {backups}")
            return 1
        old = json.loads((saved[-1] / "settings.json").read_text(encoding="utf-8"))
        copy_skill(saved[-1] / "skill", claude)
        save(path, with_hooks(settings, ours(old)))
        print(f"Back to the version saved in {saved[-1]}")
        return 0
    backup = backups / f"jerry-brain-{datetime.now():%Y%m%d-%H%M%S}"
    backup.mkdir(parents=True)
    shutil.copy2(path, backup / "settings.json")
    if (claude / "skills/jerry-brain").exists():
        shutil.copytree(claude / "skills/jerry-brain", backup / "skill")
    copy_skill(VAULT / "skills/jerry-brain", claude)
    save(path, with_hooks(settings, wanted(claude)))
    print(f"On. The version before is saved in {backup}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
