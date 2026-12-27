"""Claude Code Stop hook. After real web research with no note saved, asks for one, once a session.

Reads the session's own transcript. No network, no log. Not switched on by installing the skill.
"""

import contextlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path

ENOUGH = 3  # web lookups; fewer is checking a fact, not research
REASON = (
    "This session looked things up on the web, and no note was saved in JERRY-MEMORY. If a finding "
    "would save another project from looking it up again, write a short note in "
    "C:/Users/Rachel/Desktop/JERRY-MEMORY/02-Research/ by the rules in its "
    "05-Preferences/Vault-Rules.md (or update the note that covers it), add its line to _INDEX.md, "
    "run scripts/check_vault.py, and commit and push those files by path. Leave out private "
    "details and anything a connector returned. If nothing is worth keeping, say so in a few words "
    "and stop."
)


def unsaved(transcript: Path) -> bool:
    """Whether the session did research and never touched the research folder."""
    lookups = set()  # by id: a transcript can hold the same call on two lines
    with transcript.open(encoding="utf-8", errors="ignore") as lines:
        for line in lines:
            if '"tool_use"' not in line:
                continue
            for block in (json.loads(line).get("message") or {}).get("content") or []:
                if not isinstance(block, dict) or block.get("type") != "tool_use":
                    continue
                if block["name"] in ("WebSearch", "WebFetch"):
                    lookups.add(block.get("id") or len(lookups))
                writes = block["name"] in ("Write", "Edit") or re.search(
                    r"git (add|commit)|>\s*\S*02-Research", str(block.get("input"))
                )
                if writes and "02-Research" in str(block.get("input")):
                    return False
    return len(lookups) >= ENOUGH


def remind(message: dict) -> str:
    session = re.sub(r"\W", "", message.get("session_id", ""))[:64]
    memo = Path(tempfile.gettempdir()) / f"jerry-brain-reminded-{session}.txt"
    if not session or message.get("stop_hook_active") or memo.exists():
        return ""
    if not unsaved(Path(message["transcript_path"])):
        return ""
    memo.touch()
    return json.dumps({"decision": "block", "reason": REASON})


if __name__ == "__main__" and os.environ.get("JERRY_BRAIN") != "off":
    # A half-written transcript must not keep a session from ending.
    with contextlib.suppress(Exception):
        print(remind(json.load(sys.stdin)), end="")
