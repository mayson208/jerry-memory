"""Shows whether the brain helps: which notes were handed over, used, never used, or missing.

Usage: python scripts/brain_report.py [--days 30] [--all]

Reads the chats Claude Code saves on this PC, so messages wait for nothing. What it finds is kept in
~/.claude/jerry-brain/usage.jsonl, outside this public repo, because old chats get deleted. It holds
note names, web searches and counts, not messages. --all: every line instead of the top ten.

"Used" is a sign, not proof: later in that chat the note was opened or named, or at least two exact
details of the summary (a number with a unit, a code word) turned up that nobody had said before.
Corrections count when a chat saved them (`lesson.py`) and Mason approved them, by the day Mason
said it. One that no chat saved is not counted.
Left out: test chats, chats that work on the vault itself, and copies of a chat.
"""

from __future__ import annotations

import argparse
import io
import json
import re
import runpy
import sys
from collections import Counter
from collections.abc import Iterable
from datetime import UTC, datetime, timedelta
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
PRIVATE = Path.home() / ".claude" / "jerry-brain"
CHATS = Path.home() / ".claude" / "projects"
HANDED = re.compile(r"^\[02-Research/([\w.-]+)\.md\] (.*(?:\n(?!\[02-Research/|More: ).*)*)", re.M)
NAMED = re.compile(r"02-Research[\\/]+([\w.-]+)\.md")
LESSON = re.compile(r"^- \[([^\]]+)\] .* \(was: (.+)\)$", re.M)
LOOKUP = re.compile(r"jerry-brain[\\/]+scripts[\\/]+suggest\.py")
READS = ("Read", "Bash", "PowerShell", "Grep")
WRITES = ("Write", "Edit")
DETAIL = re.compile(r"`([^`\n]{3,40})`|\b(\d+\.\d+|\d{3,}|[A-Za-z]+\d[\w.]*|\d+[a-z]{1,4})\b")
FROM = "2026-12-27T08"  # the brain hands over summaries since then, so earlier counts differ
LESSONS_LIVE = "2026-12-29"  # before that day no chat was handed a lesson
TEST = "scratchpad"  # in the folder name of a test chat
UPKEEP = 10  # a chat that names this many notes is working on the vault, not using it
PROOF = 2  # exact details of a summary that must turn up


def details(text: str) -> set[str]:
    return {(a or b).lower() for a, b in DETAIL.findall(text)}


def handed_text(entry: dict) -> str:
    about = entry.get("attachment") or {}
    if about.get("type") != "hook_additional_context":
        return ""
    content = about.get("content") or ""
    return content if isinstance(content, str) else "\n".join(map(str, content))


def read_chat(entries: Iterable[dict], automatic: re.Pattern[str]) -> dict:
    """What one chat was handed, used, opened by itself, and searched for in vain."""
    chat: dict = {
        "start": "",
        "when": "",
        "messages": 0,
        "helped": 0,
        "handed": {},
        "lessons": [],
        "told": {},  # each lesson, with the time of the message it came with
        "said": [],  # the times of Mason's messages
        "found_alone": [],
        "named": 0,
        "web": [],
        "web_helped": 0,
        "lookups": 0,
        "empty_lookups": 0,
    }
    facts: dict[str, set[str]] = {}  # of each note handed over, the details nobody said before
    seen: dict[str, set[str]] = {}
    said = ""  # everything so far, to know which details were already there
    lookups: set[str] = set()
    named: set[str] = set()

    def used(note: str, how: str) -> None:
        if chat["handed"][note] == "":
            chat["handed"][note] = how

    for entry in entries:
        kind = entry.get("type")
        if text := handed_text(entry):
            event = (entry.get("attachment") or {}).get("hookEvent")
            notes = HANDED.findall(text)
            if notes:
                chat["helped" if event == "UserPromptSubmit" else "web_helped"] += 1
            for note, body in notes:
                if note not in chat["handed"]:
                    chat["handed"][note] = ""
                    facts[note] = {word for word in details(body) if word not in said}
                    seen[note] = set()
            for lesson in (f"{subject}: {wrong}" for subject, wrong in LESSON.findall(text)):
                chat["lessons"].append(lesson)
                chat["told"].setdefault(lesson, chat["said"][-1] if chat["said"] else "")
            continue
        if kind not in ("user", "assistant") or entry.get("isMeta"):
            continue
        chat["start"] = chat["start"] or entry.get("timestamp", "")
        chat["when"] = max(chat["when"], entry.get("timestamp", ""))
        content = (entry.get("message") or {}).get("content") or []
        blocks = [{"type": "text", "text": content}] if isinstance(content, str) else content
        for block in blocks:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_result":
                if block.get("tool_use_id") in lookups and "No saved research found." in str(
                    block.get("content")
                ):
                    chat["empty_lookups"] += 1
                continue
            if kind == "user":
                text = str(block.get("text") or "")
                if text.strip() and not automatic.match(text.lstrip()):
                    chat["messages"] += 1
                    chat["said"].append(entry.get("timestamp", ""))
                said += text.lower()
                continue
            name = block.get("name", "")
            mine = str(block.get("input") if block.get("type") == "tool_use" else block.get("text"))
            named.update(NAMED.findall(mine))
            for note in dict.fromkeys(NAMED.findall(mine)):
                if note in chat["handed"]:
                    used(note, "opened" if name in READS else "named")
                elif name in READS and note != "_INDEX" and note not in chat["found_alone"]:
                    chat["found_alone"].append(note)
            if LOOKUP.search(mine) and name in ("Bash", "PowerShell"):
                chat["lookups"] += 1
                lookups.add(block.get("id", ""))
            if name == "WebSearch":
                chat["web"].append(str(block["input"].get("query", ""))[:120])
            low = mine.lower()
            for note, words in facts.items():
                seen[note] |= {word for word in words if word in low}
                if len(seen[note]) >= PROOF:
                    used(note, "details")
            said += low
    chat["named"] = len(named)
    return chat


def entries(path: Path) -> Iterable[dict]:
    with path.open(encoding="utf-8", errors="ignore") as lines:
        for line in lines:
            if '"message"' not in line and '"attachment"' not in line:
                continue
            try:
                entry = json.loads(line)
                if entry.get("timestamp", FROM) >= FROM:
                    yield entry
            except ValueError:  # a chat still being written ends in half a line
                continue


def collect(log: Path, chats: Path, automatic: re.Pattern[str]) -> list[dict]:
    """The log, brought up to date with every chat that changed since."""
    rows = {}
    if log.exists():
        rows = {row["chat"]: row for row in map(json.loads, log.read_text("utf-8").splitlines())}
    for path in chats.glob("*/*.jsonl"):
        size = path.stat().st_size
        known = rows.get(path.stem, {})
        if known.get("size") != size or "said" not in known:
            about = {"chat": path.stem, "size": size, "folder": path.parent.name}
            rows[path.stem] = {**about, **read_chat(entries(path), automatic)}
    log.parent.mkdir(parents=True, exist_ok=True)
    new = log.with_suffix(".new")
    new.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows.values()), "utf-8"
    )
    new.replace(log)
    return list(rows.values())


def real_work(rows: list[dict]) -> list[dict]:
    """Each chat of real work once: a continued or forked chat starts with a copy of the first."""
    longest: dict[str, dict] = {}
    for row in sorted(rows, key=lambda row: row["size"]):
        if row["messages"] and TEST not in row["folder"] and row["named"] < UPKEEP:
            longest[row["start"]] = row
    return list(longest.values())


def failed(repeat: dict, chats: dict[str, dict]) -> bool | None:
    """Whether the chat had the lesson before the message that repeated it. None: cannot be told.

    A lesson that only arrived together with that message had no chance to help, so it did not fail.
    """
    if repeat["when"] < LESSONS_LIVE:
        return False
    chat = chats.get(repeat.get("session", ""), {})
    before = [when for when in chat.get("said", []) if when <= repeat.get("at", "")]
    if not before:
        return None
    told = chat["told"].get(repeat["lesson"])
    return told is not None and told < before[-1]


def corrections(history: list[dict], chats: dict[str, dict]) -> list[str]:
    """`history`: the approved corrections of the period. `chats`: every chat, by id."""
    repeats = [row for row in history if row["kind"] == "again"]
    verdicts = [failed(row, chats) for row in repeats]
    out = [
        f"Corrections from Mason: {len(history) - len(repeats)} new, {len(repeats)} repeats",
        f"Repeats although that chat already had the lesson: {verdicts.count(True)}"
        + (f" ({verdicts.count(None)} more cannot be told)" if None in verdicts else ""),
    ]
    if late := sum(bool(row.get("backfilled")) for row in history):
        out.append(f"  ({late} of these dates were filled in afterwards)")
    marks = {True: " (had the lesson)", None: " (cannot be told)", False: ""}
    return out + [
        f"  {row['when']} {row['lesson']}{marks[verdict]}"
        for row, verdict in zip(repeats, verdicts, strict=True)
    ]


def share(part: int, whole: int) -> str:
    return f"{part} of {whole}" + (f" ({part / whole:.0%})" if whole else "")


def report(rows: list[dict], notes: list[str], waiting: int, most: int | None) -> str:
    """`rows`: the chats of the period. `notes`: every research note there is now."""
    handed: Counter[str] = Counter()
    used: Counter[str] = Counter()
    alone: Counter[str] = Counter()
    lessons: Counter[str] = Counter()
    for row in rows:
        handed.update(row["handed"].keys())
        used.update(note for note, how in row["handed"].items() if how)
        lessons.update(row["lessons"])
        alone.update(note for note in row["found_alone"] if note in notes)

    def total(key: str) -> int:
        return sum(row[key] for row in rows)

    searches = [query for row in rows for query in row["web"]]
    out = [
        f"Messages that got a note: {share(total('helped'), total('messages'))}",
        f"Web searches that got a note: {share(total('web_helped'), len(searches))}",
        f"Notes handed over that show a sign of use: {share(used.total(), handed.total())}",
        f"Lookups by hand that found nothing: {share(total('empty_lookups'), total('lookups'))}",
        f"Lessons handed over: {lessons.total()}, waiting for Mason's yes: {waiting}",
    ]

    def block(title: str, lines: list[str]) -> None:
        out.extend(["", title, *(f"  {line}" for line in lines[:most])])
        if most is not None and len(lines) > most:
            out.append(f"  and {len(lines) - most} more (--all)")

    gone = [note for note in handed if note not in notes]
    here = sorted((n for n in handed if n in notes), key=lambda n: (-used[n], -handed[n], n))
    block("Notes that came up (used / handed over)", [f"{used[n]}/{handed[n]} {n}" for n in here])
    block(
        "Opened without being handed over: a miss, or a skill named it",
        [f"{count}x {note}" for note, count in alone.most_common()],
    )
    block("Never came up", sorted(set(notes) - set(handed) - set(alone)))
    if gone:
        out += ["", f"{len(gone)} other notes came up that are deleted since."]
    if lessons:
        block("Lessons handed over", [f"{count}x {what}" for what, count in lessons.most_common()])
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", type=int, default=30)
    parser.add_argument("--all", action="store_true")
    options = parser.parse_args()
    brain = runpy.run_path(str(VAULT / "skills/jerry-brain/scripts/suggest.py"))
    every = collect(PRIVATE / "usage.jsonl", CHATS, brain["AUTOMATIC"])
    since = (datetime.now(UTC) - timedelta(days=options.days)).isoformat()
    rows = [row for row in real_work(every) if row["when"] >= since]
    notes = [p.stem for p in (VAULT / "02-Research").glob("*.md") if p.stem != "_INDEX"]
    lessons = PRIVATE / "lessons.jsonl"
    waiting = len(lessons.read_text("utf-8").splitlines()) if lessons.exists() else 0
    print(
        f"The last {options.days} days, {len(rows)} chats of real work (counted from {FROM[:10]})\n"
    )
    kept = PRIVATE / "corrections.jsonl"
    history = (
        [json.loads(line) for line in kept.read_text("utf-8").splitlines()]
        if (kept.exists())
        else []
    )
    history = [row for row in history if row["when"] >= since[:10]]
    print("\n".join(corrections(history, {row["chat"]: row for row in every})) + "\n")
    print(report(rows, notes, waiting, None if options.all else 10))
    return 0


if __name__ == "__main__":
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
