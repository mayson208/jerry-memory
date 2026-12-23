"""Claude Code UserPromptSubmit. Return research references only, with no network or prompt log."""

import json
import re
import sys
from pathlib import Path

from jerry_memory.config import JERRY_MEMORY_MIN_FTS_SCORE, Config
from jerry_memory.search import Searcher

VAULT = Path.home() / "Desktop" / "JERRY-MEMORY"
STOP = set(
    [
        "about",
        "above",
        "after",
        "again",
        "also",
        "already",
        "another",
        "around",
        "before",
        "build",
        "change",
        "check",
        "could",
        "create",
        "doing",
        "everything",
        "first",
        "from",
        "give",
        "have",
        "help",
        "here",
        "into",
        "just",
        "know",
        "like",
        "look",
        "make",
        "more",
        "need",
        "next",
        "please",
        "project",
        "really",
        "should",
        "some",
        "start",
        "still",
        "that",
        "their",
        "them",
        "then",
        "there",
        "these",
        "thing",
        "think",
        "this",
        "those",
        "want",
        "what",
        "when",
        "where",
        "which",
        "will",
        "with",
        "work",
        "would",
        "your",
    ]
)


def suggest(prompt: str, root: Path) -> str:
    if not root.is_dir() or prompt.lstrip().startswith("/"):
        return ""
    words = dict.fromkeys(re.findall(r"[^\W_]{4,32}\b", prompt[:4096].lower()))
    terms = [w for w in words if w not in STOP and not w.isdecimal()][:40]
    if len(terms) < 2:
        return ""
    with Searcher(Config.for_vault(root), min_fts_score=3) as engine:
        result = engine.search(" ".join(terms), mode="fts", k=10, token_budget=3000, max_per_note=1)
    refs = []
    for hit in result.hits:
        if not hit.note_id.startswith("02-Research/") or hit.note_id.endswith("/_INDEX"):
            continue
        title = set(re.findall(r"[^\W_]+", hit.note_id.split("/")[-1].lower()))
        if hit.score < JERRY_MEMORY_MIN_FTS_SCORE and len(title.intersection(terms)) < 2:
            continue
        found = set(re.findall(r"[^\W_]+", (hit.note_id + " " + hit.text).lower()))
        if len(found.intersection(terms)) < 2:
            continue
        c = hit.citation
        refs.append(f"{c.note_path} L{c.start_line}-{c.end_line}")
        if len(refs) == 2:
            break
    if not refs:
        return ""
    return "Local /jerry-brain research candidates. Use only if relevant.\n" + "\n".join(refs)


if __name__ == "__main__":
    try:
        text = suggest(json.load(sys.stdin)["prompt"], VAULT)
        if text:
            print(
                json.dumps(
                    {
                        "hookSpecificOutput": {
                            "hookEventName": "UserPromptSubmit",
                            "additionalContext": text,
                        }
                    }
                )
            )
    except Exception:
        # A locked index or malformed input must not block the user's prompt.
        pass
