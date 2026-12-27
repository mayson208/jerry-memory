"""Collects Mason's own past messages and web searches, for scoring the brain on real ones.

Usage: python scripts/brain_messages.py

Writes them to ~/.claude/jerry-brain/, outside this repo, because the repo is public.
"""

from __future__ import annotations

import hashlib
import json
import re
import runpy
from collections.abc import Iterator
from pathlib import Path

CHATS = Path.home() / ".claude" / "projects"
PRIVATE = Path.home() / ".claude" / "jerry-brain"
KEY = re.compile(r"\b(?:sk[-_][\w-]{16,}|gh[pousr]_\w{20,}|github_pat_\w{20,}|AIza[\w-]{30,})")
SUGGEST = Path(__file__).parents[1] / "skills/jerry-brain/scripts/suggest.py"


def entries(chat: Path) -> Iterator[dict]:
    with chat.open(encoding="utf-8", errors="ignore") as lines:
        for line in lines:
            try:
                yield json.loads(line)
            except ValueError:  # a chat still being written ends in half a line
                continue


def blocks(entry: dict) -> list[dict]:
    content = (entry.get("message") or {}).get("content") or []
    if isinstance(content, str):
        return [{"type": "text", "text": content}]
    return [block for block in content if isinstance(block, dict)]


def main() -> None:
    automatic = runpy.run_path(str(SUGGEST))["AUTOMATIC"]
    messages: dict[str, dict] = {}
    searches: dict[str, dict] = {}
    for chat in CHATS.glob("*/*.jsonl"):
        for entry in entries(chat):
            about = {"when": entry.get("timestamp", ""), "folder": chat.parent.name}
            if entry.get("type") == "user" and not entry.get("isMeta"):
                parts = blocks(entry)
                text = "\n".join(b.get("text", "") for b in parts if b.get("type") == "text")
                text = KEY.sub("[key removed]", text).strip()
                if text and not automatic.match(text) and not text.startswith("/"):
                    messages.setdefault(text, about)
            elif entry.get("type") == "assistant":
                for block in blocks(entry):
                    if block.get("type") == "tool_use" and block.get("name") == "WebSearch":
                        searches.setdefault(block["input"].get("query", ""), about)
    PRIVATE.mkdir(parents=True, exist_ok=True)
    for name, found in (("messages", messages), ("searches", searches)):
        rows = [
            {"id": hashlib.sha1(text.encode()).hexdigest()[:10], **about, "text": text}
            for text, about in found.items()
        ]
        rows.sort(key=lambda row: row["when"])
        (PRIVATE / f"{name}.jsonl").write_text(
            "\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n", encoding="utf-8"
        )
        print(f"{len(rows)} {name}")


if __name__ == "__main__":
    main()
