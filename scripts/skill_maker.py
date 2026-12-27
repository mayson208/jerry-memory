"""Turns a topic Mason's notes cover into a short skill. Claude writes the draft, Mason approves it.

Usage: python scripts/skill_maker.py gather "TOPIC"      what the notes and corrections hold on it
       python scripts/skill_maker.py corrections [DATE]  past messages that look like a correction
       python scripts/skill_maker.py check [NAME]        is each skill short and complete?
       python scripts/skill_maker.py install NAME        for every chat, after Mason's yes
       python scripts/skill_maker.py remove NAME         take it out again

The rule for when a topic deserves a skill is in 05-Preferences/Vault-Rules.md.
"""

from __future__ import annotations

import io
import json
import re
import runpy
import shutil
import sys
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
SKILLS = VAULT / "skills"
INSTALLED = Path.home() / ".claude/skills"
MESSAGES = Path.home() / ".claude/jerry-brain/messages.jsonl"
SUGGEST = SKILLS / "jerry-brain/scripts/suggest.py"
LONGEST = 100  # lines
DESCRIPTION = 350  # characters: it loads in every chat, used or not
PARTS = ("Steps", "Mistakes already made", "Check before showing it", "Notes")
CORRECTION = re.compile(
    r"n[o']t (?:quite )?look (?:right|accurate|real)|does ?n[o']t look|look(?:s|ing)? off"
    r"|no ?where near|should(?:n't| not)|too (?:often|big|small|short|much|generous|bright|dark)"
    r"|not (?:quite )?accurate|more accurate|fix the|messed up|i do ?n[o']t (?:want|need|like)"
    r"|less \w+|instead of|wrong|kills|needs to be|can be better|stop (?:doing|making)",
    re.I,
)


def frontmatter(text: str) -> dict[str, str]:
    head = re.match(r"---\n(.*?)\n---\n", text, flags=re.S)
    return dict(re.findall(r"^(\w+): (.+)$", head[1], flags=re.M)) if head else {}


def check(folder: Path, vault: Path = VAULT) -> list[str]:
    """What is wrong with a skill. Our own rules, on top of what Claude Code needs to load it."""
    path = folder / "SKILL.md"
    if not path.exists():
        return ["has no SKILL.md"]
    text = path.read_text(encoding="utf-8")
    problems = []
    said = frontmatter(text)
    if said.get("name") != folder.name:
        problems.append(f"'name:' must be {folder.name}")
    about = said.get("description", "")
    if "Use when" not in about:
        problems.append("the description must say 'Use when ...'")
    if len(about) > DESCRIPTION:
        problems.append(f"description of {len(about)} characters: at most {DESCRIPTION}")
    if (lines := text.count("\n")) > LONGEST:
        problems.append(f"{lines} lines: at most {LONGEST}")
    for part in PARTS:
        body = re.search(rf"^## {part}\n(.*?)(?=^## |\Z)", text, flags=re.M | re.S)
        if not body or len(body[1].split()) < 10:
            problems.append(f"needs a '## {part}' section")
    if not re.search(r"^1\. ", text, flags=re.M):
        problems.append("the steps must be numbered, because their order matters")
    notes = re.findall(r"`02-Research/([\w.-]+\.md)`", text)
    if not notes:
        problems.append("must name at least one note, as `02-Research/Note.md`")
    problems += [
        f"names a missing note: {n}" for n in notes if not (vault / "02-Research" / n).exists()
    ]
    for script in re.findall(r"scripts/([\w.-]+\.py)", text):
        if not (folder / "scripts" / script).exists():
            problems.append(f"names a missing script: {script}")
    return problems


def gather(topic: str) -> str:
    brain = runpy.run_path(str(SUGGEST))
    ranked = brain["rank"](topic, brain["read_notes"](VAULT), asked=True)[:6]
    out = [f"# Material for a skill on: {topic}", "", "## Notes, best match first"]
    for _, note in ranked:
        out.append(f"- `{note.path}`: {brain['summary'](note)[:200]}")
        names = [part.heading for part in brain["sections"](note.text)]
        out.append(f"  sections: {' · '.join(n for n in names if n != 'Sources')[:400]}")
    out += ["", "## Corrections (05-Preferences/Corrections.md)"]
    table = (VAULT / "05-Preferences/Corrections.md").read_text(encoding="utf-8")
    terms = set(brain["words"](topic))
    out += [r for r in table.split("\n") if r.startswith("| ") and terms & set(brain["words"](r))]
    out += ["", "## Skills that exist already (add to one of these if it fits)"]
    for path in sorted(INSTALLED.glob("*/SKILL.md")):
        about = frontmatter(path.read_text(encoding="utf-8", errors="ignore")).get(
            "description", ""
        )
        if terms & set(brain["words"](f"{path.parent.name} {about}")):
            out.append(f"- {path.parent.name}: {about[:150]}")
    out += [
        "",
        "## Now write skills/NAME/SKILL.md",
        f"At most {LONGEST} lines. Facts stay in the notes: name them. The parts:",
        "frontmatter (name, description with 'Use when' in Mason's everyday words), then",
        *(f"- ## {part}" for part in PARTS),
        "Every step says when it is done. The check is a script if numbers can decide it.",
        "Then: check NAME, try it with and without, show Mason, install after their yes.",
    ]
    return "\n".join(out)


def corrections(since: str) -> list[str]:
    rows = [json.loads(line) for line in MESSAGES.read_text(encoding="utf-8").splitlines()]
    found = []
    for row in rows:
        for part in re.split(r"(?<=[.!?])\s+|\n", row["text"][:6000]):
            if row["when"] > since and CORRECTION.search(part) and 20 < len(part) < 400:
                found.append(f"{row['when'][:10]} {row['folder'][-20:]}: {part.strip()}")
    return found


def main(args: list[str]) -> int:
    action, *rest = args or ["help"]
    if action == "gather" and rest:
        print(gather(" ".join(rest)))
    elif action == "corrections":
        print("\n".join(corrections(rest[0] if rest else "")))
    elif action == "check":
        folders = [SKILLS / rest[0]] if rest else sorted(p for p in SKILLS.iterdir() if p.is_dir())
        bad = {f.name: found for f in folders if f.name != "jerry-brain" and (found := check(f))}
        for name, problems in bad.items():
            print("\n".join(f"{name}: {problem}" for problem in problems))
        print("skills: " + ("fix the lines above" if bad else "all short and complete"))
        return 1 if bad else 0
    elif action == "install" and rest:
        if problems := check(SKILLS / rest[0]):
            print("\n".join(problems))
            return 1
        shutil.copytree(
            SKILLS / rest[0],
            INSTALLED / rest[0],
            dirs_exist_ok=True,
            ignore=shutil.ignore_patterns("__pycache__"),
        )
        print(f"Installed for every chat: {INSTALLED / rest[0]}")
    elif action == "remove" and rest and (SKILLS / rest[0]).is_dir():
        shutil.rmtree(INSTALLED / rest[0], ignore_errors=True)
        print("Removed from every chat. The source stays in skills/.")
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main(sys.argv[1:]))
