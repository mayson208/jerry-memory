"""Claude Code UserPromptSubmit. Return research references only, with no network or prompt log."""

import json
import re
import sys
import tempfile
from collections import Counter
from pathlib import Path

from jerry_memory.config import Config
from jerry_memory.search import Searcher

VAULT = Path.home() / "Desktop" / "JERRY-MEMORY"
# Everyday words, and words in nearly every message to an agent. They never say which note is meant.
STOP = frozenset(
    """
    able about above add adding after again against agent all already also and another any are
    around back before best build but can change check claude code could create did does doing
    don done down equal even everything false first fit five for free from get give going good
    got had has have help her here high him his hit how image into its jerry just keep key know
    let like line look make many math may measured model more much need new next nine normal not
    now off often okay once one only option order our out over page part pass past please plu
    project prompt question mason rachel really reference right run running say saying see several she
    should show showing size small some start state still sure take test than that the their
    them then there these thing think this those too two use used using very want was way week
    well what when where which who why will with word work worth would write yes you your zero
    """.split()  # noqa: SIM905 (easier to read than 200 quoted words)
)


# Written by a program or another agent, not by Mason: whoever sent it has its own context already.
AUTOMATIC = re.compile(
    r"\[T3 Code|\[SYSTEM|\[Orca|<|\W*From: |From the coordinating thread|Update on pull request"
    r"|The thread you launched|This session is being continued|\[Your memory/|Context handoff"
    r"|Note: the T3 server restarted|Continue where you left off"
)
SHARE = 0.25  # of the words in a sentence, how many must be about the note
DISTINCT = 4  # a topic word shared by more notes than this does not say which one is meant


def words(text: str) -> list[str]:
    """Lower case, and without a plural s, so that "hallucinations" finds "hallucination"."""
    found = re.findall(r"[^\W_]{3,32}\b", text)
    return [re.sub(r"(?<=\w{2}[^\Ws])s$", "", w.lower()) for w in found]


def queries(prompt: str, names: frozenset[str], least: int = 2) -> list[list[str]]:
    """Search terms for each sentence, so a long message cannot bury the real question.

    Three letters are enough for an abbreviation (RAG, MCP) and for a word in the name of a note.
    """
    text = re.sub(
        r"```.*?(```|$)|`[^`\n]*`|<[^<>\n]*>|https?://\S+", " ", prompt[:16384], flags=re.S
    )
    text = re.sub(r"\b[A-Za-z]:[\\/]\S*|\S*[\\/]\S*[\\/]\S*", " ", text)
    short = names | {w.lower() for w in re.findall(r"\b[A-Z]{3}\b", text)}

    def terms(part: str) -> list[str]:
        kept = [w for w in dict.fromkeys(words(part)) if len(w) > 3 or w in short]
        return [w for w in kept if w not in STOP and not w.isdecimal()][:40]

    everything = terms(text)
    # A short message is one topic, even when it is spread over two sentences.
    parts = [everything] if len(everything) <= 12 else map(terms, re.split(r"[.!?;]\s|\n", text))
    return [part for part in parts if len(part) >= least][:40]


def topics(root: Path) -> dict[str, set[str]]:
    """What each research note is about: the words of its name, its title and its line in the index.

    Not the words of its text: nearly every message shares a few words with some long note.
    """
    folder = root / "02-Research"
    index = folder / "_INDEX.md"
    lines = index.read_text(encoding="utf-8", errors="ignore") if index.exists() else ""
    about = dict(re.findall(r"^- \[\[([^\]|]+)[^\]]*\]\](.*)$", lines, flags=re.M))
    notes = {}
    for path in folder.glob("*.md"):
        if path.stem != "_INDEX":
            text = path.read_text(encoding="utf-8", errors="ignore")
            title = re.search(r"^# (.+)$", text, flags=re.M)
            said = f"{path.stem} {title[1] if title else ''} {about.get(path.stem, '')}"
            notes[f"02-Research/{path.stem}"] = set(words(said))
    return notes


def suggest(
    prompt: str, root: Path, shown: frozenset[str] = frozenset(), asked: bool = False
) -> str:
    """At most two places to read, or nothing.

    `shown`: notes this session was pointed to before. `asked`: someone is looking something up, so
    a weaker match is still worth showing.
    """
    if not root.is_dir() or prompt.lstrip().startswith("/") or AUTOMATIC.match(prompt.lstrip()):
        return ""
    notes = topics(root)
    searches = queries(prompt, frozenset().union(*notes.values()), 1 if asked else 2)
    if not searches:
        return ""
    count = Counter(word for about in notes.values() for word in about)
    best = {}
    with Searcher(Config.for_vault(root), min_fts_score=3) as engine:
        for terms in searches:
            matched = {note: about.intersection(terms) for note, about in notes.items()}
            result = engine.search(
                " ".join(terms), mode="fts", k=30, token_budget=12000, max_per_note=2
            )
            for hit in result.hits:
                about = matched.get(hit.note_id, set())
                if hit.note_id not in notes or hit.note_id in shown:
                    continue
                telling = [word for word in about if count[word] <= DISTINCT]
                enough = max(2, SHARE * len(terms))
                if not asked and (len(about) < enough or not telling):
                    continue
                if asked and not about and not set(terms) <= set(words(hit.text)):
                    continue
                score = sum(1 / count[word] for word in about) + len(about) + hit.score / 100
                if hit.note_id not in best or score > best[hit.note_id][0]:
                    best[hit.note_id] = (score, hit)
    top = [hit for _, hit in sorted(best.values(), key=lambda pair: -pair[0])[:2]]
    if not top:
        return ""
    refs = [f"{h.citation.note_path} L{h.citation.start_line}-{h.citation.end_line}" for h in top]
    return "Local /jerry-brain research candidates. Use only if relevant.\n" + "\n".join(refs)


def once(prompt: str, session: str, root: Path) -> str:
    """As suggest(), but a session hears of each note one time only."""
    name = re.sub(r"\W", "", session)[:64]
    memo = Path(tempfile.gettempdir()) / f"jerry-brain-{name}.txt"
    shown = memo.read_text(encoding="utf-8").split("\n") if name and memo.exists() else []
    text = suggest(prompt, root, frozenset(shown))
    if text and name:
        new = re.findall(r"^(.+)\.md L\d", text, flags=re.M)
        memo.write_text("\n".join([*shown, *new]), encoding="utf-8")
    return text


if __name__ == "__main__" and len(sys.argv) > 1:  # direct lookup from the skill
    print(suggest(" ".join(sys.argv[1:]), VAULT, asked=True) or "No saved research found.")
elif __name__ == "__main__":
    try:
        message = json.load(sys.stdin)
        text = once(message["prompt"], message.get("session_id", ""), VAULT)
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
