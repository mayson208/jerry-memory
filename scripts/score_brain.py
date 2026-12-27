"""Scores the brain's automatic suggestions on Mason's real past messages. Changes nothing.

Usage: python scripts/score_brain.py [--script PATH] [--misses] [--test]

--script: another suggest.py, to compare versions. --misses: name the failures of the dev half.
The messages and the right answers are private: `scripts/brain_messages.py` collects the messages in
~/.claude/jerry-brain/, and labels.jsonl beside them says which notes are right for 40 of them and
that 20 want no note. Tune on the dev half. The test half is only for a final score: --test.
"""

from __future__ import annotations

import argparse
import io
import json
import re
import runpy
import statistics
import sys
import time
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
PRIVATE = Path.home() / ".claude" / "jerry-brain"
SCRIPT = VAULT / "skills/jerry-brain/scripts/suggest.py"
POINTER = re.compile(r"^02-Research/([\w.-]+)\.md L(\d+)-(\d+)$", re.M)
HANDED = re.compile(r"^\[02-Research/([\w.-]+)\.md\] (.*(?:\n(?!\[02-Research/|More: ).*)*)", re.M)
HEAD = r"^(#|\*\*(Topic|Researched|Why|Related|Asked as|Status):\*\*|---).*$"
NOT_ANSWERS = re.compile(r"^#+ .*\b(sources?|related|links|references|further reading)\b", re.I)


def useful_words(text: str) -> int:
    """Words that say something: not headings, links, addresses or the lines under a title."""
    text = re.sub(HEAD, "", text, flags=re.M)
    text = re.sub(r"\[\[[^\]]*\]\]|\[[^\]]*\]\([^)]*\)|https?://\S+", "", text)
    return len(re.findall(r"[A-Za-z]{2,}", text))


def places(answer: str) -> list[tuple[str, str]]:
    """The notes an answer names, best first, each with the text it leads to."""
    found = [(note, text) for note, text in HANDED.findall(answer)]
    for note, first, last in POINTER.findall(answer):
        lines = (VAULT / f"02-Research/{note}.md").read_text(encoding="utf-8").split("\n")
        above = [line for line in lines[: int(first)] if line.startswith("#")]
        text = "\n".join(lines[int(first) - 1 : int(last)])
        found.append((note, "" if above and NOT_ANSWERS.match(above[-1]) else text))
    return found


def rows(name: str) -> list[dict]:
    text = (PRIVATE / name).read_text(encoding="utf-8")
    return [json.loads(line) for line in text.splitlines()]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--script", type=Path, default=SCRIPT)
    parser.add_argument("--misses", action="store_true")
    parser.add_argument("--test", action="store_true")
    options = parser.parse_args()
    if not (PRIVATE / "labels.jsonl").exists():
        print(f"No labelled messages in {PRIVATE}. They are private and stay on Mason's PC.")
        return 1
    suggest = runpy.run_path(str(options.script))["suggest"]
    messages = {row["id"]: row["text"] for row in rows("messages.jsonl")}

    for split in ("dev", "test") if options.test else ("dev",):
        right = first = silent = 0
        labels = [row for row in rows("labels.jsonl") if row["split"] == split]
        for row in labels:
            answer = suggest(messages[row["id"]], VAULT)
            notes = [note for note, _ in places(answer)][:2]
            good = bool(set(notes) & set(row["notes"])) if row["notes"] else not answer
            right += good and bool(row["notes"])
            first += bool(notes) and notes[0] in row["notes"]
            silent += good and not row["notes"]
            if options.misses and split == "dev" and not good:
                said = " ".join(messages[row["id"]].split())[:110]
                print(f"  MISS {said!r}\n    wanted {row['notes'] or 'silence'}, got {notes}")
        wanted = sum(bool(row["notes"]) for row in labels)
        print(
            f"{split}: right note in the top two {right}/{wanted} (first {first}/{wanted}), "
            f"silent on unrelated {silent}/{len(labels) - wanted}"
        )

    fired, dead, sizes, times = 0, 0, [], []
    shown = 0
    for text in messages.values():
        start = time.perf_counter()
        answer = suggest(text, VAULT)
        times.append(time.perf_counter() - start)
        if answer:
            fired += 1
            sizes.append(len(answer) / 4)
            texts = [text for _, text in places(answer)]
            shown += len(texts)
            dead += sum(useful_words(text) < 15 for text in texts)
    print(
        f"all {len(messages)} messages: {fired} got an answer, {shown} places, "
        f"{dead} dead ends ({dead / max(shown, 1):.0%})"
    )
    print(
        f"size: median {statistics.median(sizes or [0]):.0f} tokens, "
        f"largest {max(sizes or [0]):.0f} · time: median {statistics.median(times) * 1000:.0f} ms, "
        f"slowest {max(times) * 1000:.0f} ms"
    )
    return 0


if __name__ == "__main__":
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
