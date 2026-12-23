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


def queries(prompt: str) -> list[list[str]]:
    """Search terms for each sentence, so a long message cannot bury the real question."""
    text = re.sub(
        r"```.*?(```|$)|`[^`\n]*`|<[^<>\n]*>|https?://\S+", " ", prompt[:16384], flags=re.S
    )
    text = re.sub(r"\b[A-Za-z]:[\\/]\S*|\S*[\\/]\S*[\\/]\S*", " ", text).lower()

    def terms(part: str) -> list[str]:
        words = dict.fromkeys(re.findall(r"[^\W_]{4,32}\b", part))
        return [w for w in words if w not in STOP and not w.isdecimal()][:40]

    everything = terms(text)
    # A short message is one topic, even when it is spread over two sentences.
    parts = [everything] if len(everything) <= 12 else map(terms, re.split(r"[.!?;]\s|\n", text))
    return [part for part in parts if len(part) >= 2][:40]


def suggest(prompt: str, root: Path) -> str:
    if not root.is_dir() or prompt.lstrip().startswith("/"):
        return ""
    searches = queries(prompt)
    if not searches:
        return ""
    best = {}
    with Searcher(Config.for_vault(root), min_fts_score=3) as engine:
        for terms in searches:
            result = engine.search(
                " ".join(terms), mode="fts", k=10, token_budget=3000, max_per_note=1
            )
            for hit in result.hits:
                if not hit.note_id.startswith("02-Research/") or hit.note_id.endswith("/_INDEX"):
                    continue
                title = set(re.findall(r"[^\W_]+", hit.note_id.split("/")[-1].lower()))
                if hit.score < JERRY_MEMORY_MIN_FTS_SCORE and len(title.intersection(terms)) < 2:
                    continue
                found = set(re.findall(r"[^\W_]+", (hit.note_id + " " + hit.text).lower()))
                if len(found.intersection(terms)) < 2:
                    continue
                if hit.note_id not in best or hit.score > best[hit.note_id].score:
                    best[hit.note_id] = hit
    if not best:
        return ""
    top = sorted(best.values(), key=lambda hit: -hit.score)[:2]
    refs = [f"{h.citation.note_path} L{h.citation.start_line}-{h.citation.end_line}" for h in top]
    return "Local /jerry-brain research candidates. Use only if relevant.\n" + "\n".join(refs)


if __name__ == "__main__" and len(sys.argv) > 1:  # direct lookup from the skill
    print(suggest(" ".join(sys.argv[1:]), VAULT) or "No saved research found.")
elif __name__ == "__main__":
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
