"""Keeps what Mason corrected. A new lesson waits on this PC until Mason says yes.

Usage: lesson.py add SUBJECT WRONG WANTS "phrase · phrase"   a new lesson
       lesson.py again WORDS        Mason had to say a known lesson again; WORDS from its row
       lesson.py list               the lessons waiting for Mason's yes, numbered
       lesson.py approve 1 3        put these in the table (or: approve all)
       lesson.py drop 2             throw these away (or: drop all)

Waiting: ~/.claude/jerry-brain/lessons.jsonl, private. Beside it, corrections.jsonl keeps the date
and chat of every approved one, for scripts/brain_report.py.
Approved: 05-Preferences/Corrections.md, which is public. Only `approve` writes there.
"""

import json
import os
import re
import runpy
import sys
from datetime import UTC, date, datetime
from pathlib import Path

WAITING = Path.home() / ".claude" / "jerry-brain" / "lessons.jsonl"
VAULT = Path.home() / "Desktop" / "JERRY-MEMORY"
BRAIN = runpy.run_path(str(Path(__file__).with_name("suggest.py")))
HISTORY = "corrections.jsonl"  # beside the waiting file
LONGEST = 160  # characters of a cell: a lesson is a sentence
PRIVATE = re.compile(
    r"\b(?:sk[-_][\w-]{16,}|gh[pousr]_\w{20,}|github_pat_\w{20,}|AIza[\w-]{30,})"
    r"|[\w.+-]+@[\w-]+\.\w+|\b\d{3}[-. ]\d{3}[-. ]\d{4}\b|[A-Za-z]:[\\/]Users"
)


def read(path: Path) -> list[dict]:
    lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    return [json.loads(line) for line in lines if line.strip()]


def write(path: Path, rows: list[dict]) -> None:
    new = path.with_suffix(".new")
    new.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8"
    )
    os.replace(new, path)


def append(path: Path, row: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(row, ensure_ascii=False) + "\n")


def known(words: str, root: Path) -> list:
    """The approved lessons that hold all these words."""
    wanted = set(BRAIN["words"](words))
    return [
        one
        for one in BRAIN["read_lessons"](root)
        if wanted and wanted <= set(BRAIN["words"](f"{one.subject} {one.wrong} {one.wants}"))
    ]


def problems(cells: list[str]) -> list[str]:
    found = []
    if len(cells) != 4 or not all(cells):
        return ["give four parts: SUBJECT WRONG WANTS PHRASES"]
    if any(len(cell) > LONGEST for cell in cells):
        found.append(f"keep each part under {LONGEST} characters")
    if any(PRIVATE.search(cell) for cell in cells):
        found.append("leave out keys, addresses, phone numbers and paths: the table is public")
    if not 1 <= len(cells[3].split("\u00b7")) <= 6:
        found.append("give one to six phrases, split by \u00b7")
    if not all(BRAIN["spoken"](phrase) for phrase in cells[3].split("\u00b7")):
        found.append("a phrase holds no word that can be matched")
    return found


def picked(args: list[str], rows: list[dict]) -> list[int]:
    if args == ["all"]:
        return list(range(len(rows)))
    if not args or not all(arg.isdecimal() and 1 <= int(arg) <= len(rows) for arg in args):
        raise SystemExit(f"Give numbers from 1 to {len(rows)}, or: all")
    return sorted({int(arg) - 1 for arg in args})


def show(row: dict) -> str:
    if "again" in row:
        return f"AGAIN  {row['again']}"
    subject, wrong, wants, phrases = row["cells"]
    return f"{subject}: {wants}\n     was: {wrong}\n     comes up with: {phrases}"


def approve(rows: list[dict], table: Path) -> None:
    lines = table.read_text(encoding="utf-8").rstrip("\n").split("\n")
    last = max(n for n, line in enumerate(lines) if line.startswith("|"))
    for row in rows:
        if "cells" in row:
            subject, wrong, wants, phrases = row["cells"]
            last += 1
            lines.insert(last, f"| {subject} | {wrong} | {wants} | 1 | | {phrases} |")
            continue
        for n, line in enumerate(lines):
            cells = line.split("|")
            if len(cells) == 8 and f"{cells[1].strip()}: {cells[2].strip()}" == row["again"]:
                cells[4] = f" {int(cells[4]) + 1} "
                lines[n] = "|".join(cells)
    table.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def history(row: dict) -> dict:
    """What to keep of an approved lesson: when Mason said it and in which chat, not at approval."""
    kept = {key: row[key] for key in ("when", "at", "session") if key in row}
    if "again" in row:
        return {**kept, "kind": "again", "lesson": row["again"]}
    return {**kept, "kind": "new", "lesson": f"{row['cells'][0]}: {row['cells'][1]}"}


def main(args: list[str], waiting: Path = WAITING, root: Path = VAULT) -> int:
    action, *rest = args or ["help"]
    said = {
        "when": date.today().isoformat(),
        "at": datetime.now(UTC).isoformat(),
        "session": os.environ.get("CLAUDE_CODE_SESSION_ID", ""),
    }
    if action == "add":
        cells = [re.sub(r"\s+", " ", cell.replace("|", "/")).strip() for cell in rest]
        if found := problems(cells):
            print("Not saved: " + "; ".join(found))
            return 1
        append(waiting, {**said, "cells": cells})
        same = [one for one in BRAIN["read_lessons"](root) if one.subject == cells[0]]
        print(f"Saved. {len(read(waiting))} waiting for Mason's yes. Tell Mason in one line.")
        if same:
            print("Known on this subject. The same thing? Then use `again` next time:")
            print("\n".join(f"- {one.wrong} -> {one.wants}" for one in same))
    elif action == "again" and rest:
        found = known(" ".join(rest), root)
        if len(found) != 1:
            print(f"{len(found)} lessons hold those words. Give words that fit exactly one:")
            print("\n".join(f"- {one.subject}: {one.wrong}" for one in found))
            return 1
        append(waiting, {**said, "again": f"{found[0].subject}: {found[0].wrong}"})
        print(f"Saved: '{found[0].wrong}' came up again. It counts after Mason's yes.")
    elif action == "list":
        rows = read(waiting)
        print("\n".join(f"{n:3}. {show(row)}" for n, row in enumerate(rows, 1)) or "None waiting.")
    elif action in ("approve", "drop"):
        rows = read(waiting)
        chosen = picked(rest, rows)
        if action == "approve":
            approve([rows[n] for n in chosen], root / "05-Preferences" / "Corrections.md")
            for n in chosen:
                append(waiting.with_name(HISTORY), history(rows[n]))
        write(waiting, [row for n, row in enumerate(rows) if n not in chosen])
        print(f"{len(chosen)} {'approved' if action == 'approve' else 'dropped'}.")
        if action == "approve":
            print("Now run scripts/check_vault.py, then commit and push Corrections.md by path.")
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main(sys.argv[1:]))
