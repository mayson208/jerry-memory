"""Hands a research note's summary, and what Mason corrected before, to Claude when a message needs
it. No network, no prompt log.

Run by Claude Code with a message (UserPromptSubmit) or a web search (PreToolUse) on standard input,
or by the skill with search words as arguments. Says nothing when unsure.
"""

import contextlib
import json
import math
import os
import re
import sys
import tempfile
from collections import Counter
from functools import cache
from pathlib import Path
from typing import NamedTuple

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
    project prompt question mason really reference right run running say saying see several she
    should show showing size small some start state still sure take test than that the their
    them then there these thing think this those too two use used using very want was way week
    well what when where which who why will with word work worth would write yes you your zero
    """.split()  # noqa: SIM905 (easier to read than 200 quoted words)
)
FILLER = frozenset("a an and are be for in is it my of on our or so that the this to with".split())  # noqa: SIM905

# Written by a program or another agent, not by Mason: whoever sent it has its own context already.
AUTOMATIC = re.compile(
    r"\[T3 Code|\[SYSTEM|\[Orca|<|\W*From: |From the coordinating thread|Update on pull request"
    r"|The thread you launched|This session is being continued|\[Your memory/|Context handoff"
    r"|Note: the T3 server restarted|Continue where you left off|You are in a side chat"
    r"|Delegated task node:|You are working inside Orca"
)
# A note's text fits when it is strong, covers the message, and stands out from the third best note.
STRONG = 12.0
COVERED = 0.55  # of the weight of the message's words, a rare word weighing more than a common one
AHEAD = 3.0
SIMILAR = 0.8  # a second note that fits less than this share of the best one is left out
# Nothing found that way: its name, title or index line may still say what the message is about.
LEAST = 3  # words about the note a sentence needs if it matches no phrase, or all of a shorter one
SHARE = 0.4  # of the words in that sentence, how many must be about the note
DISTINCT = 4  # a topic word shared by more notes than this does not say which one is meant
SLACK = 5  # other words allowed between the words of an "Asked as" phrase
CLOSE = 0.5  # a second note this much weaker than the best one is left out
LONGEST = 500  # characters of one summary
SKIPPED = re.compile(
    r"\b(sources?|related|links|references|reading|summary|answer first|adding to this note)\b",
    re.I,
)
INTRO = "From JERRY's saved research. Skip it if it does not fit the task."

# A short message ("run it for me") names no subject, so the chat's own words say what it is about.
RECENT = 6  # of the last messages and replies
REPEATED = 3  # of those must hold a word before it counts: a passing remark is not the subject
SUBJECT = 12  # words, the most repeated first
TAIL = 4_000_000  # bytes from the end of the chat file: a chat can be 700 MB

# Lessons: rows of 05-Preferences/Corrections.md that Mason approved.
LESSONS = 4  # at most this many with one message; the next message brings the rest
LESSON_INTRO = "Mason corrected this before. Get it right the first time, where it applies:"
LONG = 3000  # a message this long is a brief or a paste, not a remark on a result
WRONG = re.compile(
    r"\b(?:look|feel|sound|seem)(?:s|ing)? (?:\w+ ){0,2}(?:off|wrong|weird|bad|plain|flat|fake"
    r"|stiff|messed|blurry|empty|random|cheap|boring|ugly|lumpy|hazy)\b"
    r"|\b(?:does|did|is|are|was)(?:n'?t| not) (?:\w+ ){0,2}(?:look|feel|sound|work|match|fit|seem"
    r"|right|accurate|connect\w*|what i)\b"
    r"|\bnot (?:\w+ )?(?:accurate|right|what i (?:asked|want\w*|meant)|supposed to)\b"
    r"|\bno,? no\b|\bwrong idea\b|\bnot up to par\b"
    r"|\bno ?where near\b|\bmessed up\b|\bi (?:already |just )?(?:told you|asked (?:you )?for)\b"
    r"|\byou (?:forgot|missed|ignored|didn'?t|did not|still)\b"
    r"|\bstill (?:not|isn'?t|doesn'?t|wrong|broken|looks?)\b"
    r"|\btoo (?:often|big|small|short|long|fast|slow|generous|bright|dark|loud|easy|hard|low|high"
    r"|close|far|wide|thin|thick|\w+ive)\b"
    r"|\bi (?:really )?(?:don'?t|do not|didn'?t) (?:really )?like\b"
    r"|\bshould(?:n'?t| not) (?:be|have|look|go|do)\b|\bmore (?:accurate|realistic)\b"
    r"|\bneeds? to be (?:more|less|way|a (?:lot|little|bit)|smaller|bigger)\b"
    r"|\b(?:stop|quit) (?:doing|making|using|adding|putting)\b",
    re.I,
)
LEARN = (
    "Mason may be correcting a result here. If so, fix it first. Then, if the lesson would help "
    "next time too, save it as the jerry-brain skill says under 'Mason corrects something'. The "
    "same goes for later corrections in this chat. If it is not a correction, ignore this."
)


class Section(NamedTuple):
    heading: str
    first: int  # line numbers in the file
    last: int
    text: str


class Note(NamedTuple):
    path: str
    about: frozenset[str]  # words of its name, title and index line
    asked: list[list[str]]  # the everyday phrases of its "Asked as" line
    text: str
    count: Counter[str]  # how often each word is in it


@cache  # the notes repeat the same few thousand words
def stem(word: str) -> str:
    """So that "modeling" finds "models" and "hallucinations" finds "hallucination"."""
    word = re.sub(r"(?<=\w{2}[^\Ws])s$", "", word.lower())
    short = re.sub(r"(?:ing|ed)$", "", word)
    if len(short) >= 4 and short != word:
        word = re.sub(r"([^\Wlsz])\1$", r"\1", short)
    # Four letters stay whole, or "note" would become "not".
    return re.sub(r"(?<=\w{4})e$", "", re.sub(r"ll$", "l", word))


def words(text: str) -> list[str]:
    return [stem(word) for word in re.findall(r"[^\W_]{3,32}\b", text)]


def spoken(text: str) -> list[str]:
    """Every word but the filler, for phrases: "M4" and "how many" count here."""
    found = re.findall(r"[^\W_]+", text.replace("'", "").replace("\u2019", ""))
    return [stem(word) for word in found if word.lower() not in FILLER]


STOPPED = frozenset(map(stem, STOP)) | STOP


def plain(prompt: str) -> str:
    """The message without code, tags, addresses and paths."""
    code = r"```.*?(```|$)|`[^`\n]*`|<[^<>\n]*>|https?://\S+"
    text = re.sub(code, " ", prompt[:16384], flags=re.S)
    return re.sub(r"\b[A-Za-z]:[\\/]\S*|\S*[\\/]\S*[\\/]\S*", " ", text)


def queries(text: str, names: frozenset[str], least: int = 2) -> list[list[str]]:
    """Search terms for each sentence, so a long message cannot bury the real question.

    Three letters are enough for an abbreviation (RAG, MCP) and for a word in the name of a note.
    """
    short = names | {w.lower() for w in re.findall(r"\b[A-Z]{3}\b", text)}

    def terms(part: str) -> list[str]:
        kept = [w for w in dict.fromkeys(words(part)) if len(w) > 3 or w in short]
        return [w for w in kept if w not in STOPPED and not w.isdecimal()][:40]

    everything = terms(text)
    # A short message is one topic, even when it is spread over two sentences.
    parts = [everything] if len(everything) <= 12 else map(terms, re.split(r"[.!?;]\s|\n", text))
    return [part for part in parts if len(part) >= least][:40]


def read_notes(root: Path) -> list[Note]:
    folder = root / "02-Research"
    index = folder / "_INDEX.md"
    lines = index.read_text(encoding="utf-8", errors="ignore") if index.exists() else ""
    listed = dict(re.findall(r"^- \[\[([^\]|]+)[^\]]*\]\](.*)$", lines, flags=re.M))
    notes = []
    for path in sorted(folder.glob("*.md")):
        if path.stem != "_INDEX":
            text = path.read_text(encoding="utf-8-sig", errors="ignore")
            title = re.search(r"^# (.+)$", text, flags=re.M)
            asked = re.search(r"^\*\*Asked as:\*\* (.+)$", text, flags=re.M)
            phrases = asked[1].split("\u00b7") if asked else []
            said = f"{path.stem} {title[1] if title else ''} {listed.get(path.stem, '')}"
            notes.append(
                Note(
                    f"02-Research/{path.name}",
                    frozenset(words(said)),
                    [phrase for phrase in map(spoken, phrases) if phrase],
                    text,
                    Counter(words(f"{path.stem} {text}")),
                )
            )
    return notes


def said_in(phrase: list[str], message: list[str], places: dict[str, list[int]]) -> bool:
    """Whether the words of a phrase stand close together in the message, in any order."""
    if any(word not in places for word in phrase):
        return False
    reach = len(phrase) + (SLACK if len(phrase) > 1 else 0)
    rarest = min(phrase, key=lambda word: len(places[word]))
    return any(
        set(phrase) <= set(message[start : start + reach])
        for at in places[rarest]
        for start in range(max(0, at - reach + 1), at + 1)
    )


def by_phrase(prompt: str, notes: list[Note]) -> list[Note]:
    """The notes whose "Asked as" phrases are in the message, best first.

    Someone wrote these down as ways to ask for this very note, so one phrase is enough.
    """
    message = spoken(plain(prompt))
    places: dict[str, list[int]] = {}
    for at, word in enumerate(message):
        places.setdefault(word, []).append(at)
    found = []
    for note in notes:
        hits = [phrase for phrase in note.asked if said_in(phrase, message, places)]
        if hits:
            found.append((sum(1 + max(1.5, 0.5 * len(phrase)) for phrase in hits), note))
    return [note for _, note in sorted(found, key=lambda pair: -pair[0])]


def by_fit(prompt: str, notes: list[Note]) -> list[Note]:
    """The notes whose text fits the message best (BM25), at most two, or none when unsure."""
    terms = [w for w in dict.fromkeys(words(plain(prompt))) if w not in STOPPED]
    terms = [word for word in terms if not word.isdecimal()]
    holding = {word: sum(word in note.count for note in notes) for word in terms}
    weight = {w: math.log(1 + (len(notes) - n + 0.5) / (n + 0.5)) for w, n in holding.items()}
    sizes = [note.count.total() for note in notes]
    usual = sum(sizes) / max(len(notes), 1)
    found = []
    for note, size in zip(notes, sizes, strict=True):
        length = 1.2 * (0.25 + 0.75 * size / max(usual, 1))
        score = sum(
            weight[word] * 2.2 * note.count[word] / (note.count[word] + length)
            for word in terms
            if word in note.count
        )
        if score:
            found.append((score, note))
    found.sort(key=lambda pair: -pair[0])
    if not found:
        return []
    best = found[0][0]
    third = found[2][0] if len(found) > 2 else 0
    sure = best >= max(STRONG, COVERED * sum(weight.values())) and best - third >= AHEAD
    return [note for score, note in found[:2] if score >= SIMILAR * best] if sure else []


def rank(prompt: str, notes: list[Note], asked: bool = False) -> list[tuple[float, Note]]:
    """The notes whose name, title or index line a message is about, best first.

    `asked`: a weaker match is worth showing too.
    """
    text = plain(prompt)
    count = Counter(word for note in notes for word in note.about)
    searches = queries(text, frozenset(count), 1 if asked else 2)
    found = []
    for note in notes:
        score = 0.0
        for terms in searches:
            match = note.about.intersection(terms)
            telling = [word for word in match if count[word] <= DISTINCT]
            if asked or (telling and len(match) >= max(min(LEAST, len(terms)), SHARE * len(terms))):
                score = max(score, sum(1 / count[word] + 0.5 for word in match))
        if score:
            found.append((score, note))
    return sorted(found, key=lambda pair: -pair[0])


def sections(text: str) -> list[Section]:
    lines = re.sub(r"```.*?(```|\Z)", lambda m: "\n" * m[0].count("\n"), text, flags=re.S)
    starts = [
        (n, line.lstrip("# ").strip())
        for n, line in enumerate(lines.split("\n"), start=1)
        if re.match(r"#{2,3} \S", line)
    ]
    whole = text.split("\n")
    ends = [*(n - 1 for n, _ in starts[1:]), len(whole)][: len(starts)]
    return [
        Section(name, first, last, "\n".join(whole[first:last]))
        for (first, name), last in zip(starts, ends, strict=True)
    ]


def summary(note: Note) -> str:
    """The note's own summary as one short paragraph, cut at the end of a sentence."""
    parts = sections(note.text)
    chosen = [
        part.text for part in parts if re.match(r"(answer first|summary)\b", part.heading, re.I)
    ]
    body = (
        chosen[0] if chosen else re.sub(r"^(#|\*\*[A-Z][\w ]+:\*\*).*$", "", note.text, flags=re.M)
    )
    kept = [line.strip() for line in body.split("\n") if not re.match(r"\s*(\||---|```|#)", line)]
    text = re.sub(r"\s+", " ", " ".join(kept)).replace("**", "").strip()
    if len(text) <= LONGEST:
        return text
    cut = text[:LONGEST]
    end = max(cut.rfind(mark) for mark in (". ", "; ", ") "))
    return cut[: end + 1].rstrip("; ") if end > LONGEST // 3 else cut.rsplit(" ", 1)[0] + " ..."


def best_section(note: Note, prompt: str) -> Section | None:
    """Where the rest of the answer is. Never the sources, links or a bare heading."""
    terms = {word for word in words(plain(prompt)) if word not in STOPPED}
    best, most = None, 0.0
    for part in sections(note.text):
        if SKIPPED.search(part.heading) or len(words(part.text)) < 15:
            continue
        inside = Counter(words(part.text))
        score = 3 * len(terms.intersection(words(part.heading)))
        score += sum(math.log1p(inside[word]) for word in terms) / math.log(20 + len(inside))
        if score > most:
            best, most = part, score
    return best


def by_text(prompt: str, notes: list[Note]) -> list[tuple[float, Note]]:
    """For a direct lookup: notes that hold every search word somewhere in their text."""
    terms = {word for word in words(prompt) if word not in STOPPED}
    found = []
    for note in notes:
        inside = Counter(words(note.text))
        if terms and all(inside[word] for word in terms):
            found.append((sum(math.log1p(inside[word]) for word in terms), note))
    return sorted(found, key=lambda pair: -pair[0])


def recent(transcript: Path, prompt: str) -> list[str]:
    """Mason's last messages and the replies that ended each turn, oldest first."""
    with transcript.open("rb") as file:
        start = max(0, file.seek(0, os.SEEK_END) - TAIL)
        file.seek(start)
        lines = file.read().split(b"\n")[1 if start else 0 :]  # the first one may be cut in half
    said: list[str] = []
    reply = ""
    for line in lines:
        if b'"message"' not in line or b'"tool_result"' in line:
            continue
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        kind = entry.get("type")
        if kind not in ("user", "assistant") or entry.get("isMeta") or entry.get("isSidechain"):
            continue
        content = (entry.get("message") or {}).get("content") or []
        blocks = [{"type": "text", "text": content}] if isinstance(content, str) else content
        text = "\n".join(
            block.get("text", "")
            for block in blocks
            if isinstance(block, dict) and block.get("type") == "text"
        ).strip()
        if not text:
            continue
        if kind == "assistant":
            reply = text
        elif not (AUTOMATIC.match(text) or text.startswith(("/", "[Request"))):
            said += [part for part in (reply, text[:LONG]) if part]
            reply = ""
    said += [reply] if reply else []
    if said and said[-1] == prompt.strip():
        said.pop()
    return said[-RECENT:]


def by_subject(prompt: str, notes: list[Note], said: list[str]) -> list[Note]:
    """The note on what the chat keeps coming back to, if the new message fits that too."""

    def terms(text: str) -> list[str]:
        found = dict.fromkeys(words(plain(text)))
        return [word for word in found if word not in STOPPED and not word.isdecimal()]

    count = Counter(word for text in said for word in terms(text))
    holding = {word: sum(word in note.count for note in notes) for word in count}
    repeated = [w for w in count if count[w] >= REPEATED and 0 < holding[w] <= 0.4 * len(notes)]
    repeated.sort(key=lambda word: (-count[word], holding[word]))
    if len(repeated) < LEAST:
        return []
    mine = terms(prompt)[:40]
    # The words of the message count too, so one that leads elsewhere gets nothing.
    found = by_fit(" ".join([*repeated[:SUBJECT], *mine]), notes)[:1]
    new = [word for word in mine if word not in count and found and word not in found[0].count]
    return [] if len(mine) > LEAST and len(new) > len(mine) / 2 else found


def suggest(
    prompt: str,
    root: Path,
    shown: frozenset[str] = frozenset(),
    asked: bool = False,
    transcript: Path | None = None,
) -> str:
    """At most two summaries, each with the place to read more, or nothing.

    `shown`: notes this session was given before. `asked`: someone is looking something up.
    `transcript`: the chat so far, for a message that matches nothing by itself.
    """
    if not root.is_dir() or prompt.lstrip().startswith("/") or AUTOMATIC.match(prompt.lstrip()):
        return ""
    notes = read_notes(root)
    phrased = by_phrase(prompt, notes)
    top = [*phrased[:1], *by_fit(prompt, notes), *phrased[1:]]
    top = list({note.path: note for note in top}.values())[:2]
    if not top:
        ranked = rank(prompt, notes, asked) or (by_text(prompt, notes) if asked else [])
        top = [note for score, note in ranked[:2] if score >= CLOSE * ranked[0][0]]
    if not top and transcript and transcript.is_file():
        top = by_subject(prompt, notes, recent(transcript, prompt))
    parts = []
    for note in top:
        if note.path not in shown and (text := summary(note)):
            more = best_section(note, prompt)
            place = f'\nMore: "{more.heading[:80]}", lines {more.first}-{more.last}' if more else ""
            parts.append(f"[{note.path}] {text}{place}")
    return "\n".join([INTRO, *parts]) if parts else ""


class Lesson(NamedTuple):
    subject: str
    wrong: str
    wants: str
    times: int
    asked: list[list[str]]  # the phrases in a message that bring it up


def read_lessons(root: Path) -> list[Lesson]:
    path = root / "05-Preferences" / "Corrections.md"
    text = path.read_text(encoding="utf-8-sig", errors="ignore") if path.exists() else ""
    found = []
    for line in text.split("\n"):
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(cells) == 6 and cells[3].isdecimal():
            phrases = [phrase for phrase in map(spoken, cells[5].split("\u00b7")) if phrase]
            found.append(Lesson(cells[0], cells[1], cells[2], int(cells[3]), phrases))
    return found


def by_lesson(prompt: str, lessons: list[Lesson]) -> list[Lesson]:
    """The lessons whose phrases are in the message, best match first, then the most repeated."""
    message = spoken(plain(prompt))
    places: dict[str, list[int]] = {}
    for at, word in enumerate(message):
        places.setdefault(word, []).append(at)
    found = []
    for lesson in lessons:
        hits = sum(said_in(phrase, message, places) for phrase in lesson.asked)
        if hits:
            found.append((-hits, -lesson.times, lesson))
    return [lesson for *_, lesson in sorted(found, key=lambda row: row[:2])]


def corrects(prompt: str) -> bool:
    """Whether a message sounds like Mason saying a result is wrong. Claude makes the real call."""
    text = plain(prompt).replace("\u2019", "'")
    return len(prompt) <= LONG and bool(WRONG.search(re.sub(r"\s+", " ", text)))


def teach(prompt: str, root: Path, shown: frozenset[str]) -> tuple[str, list[str]]:
    """The lessons for a message, and the request to save a new one. Also what to remember."""
    if not root.is_dir() or prompt.lstrip().startswith("/") or AUTOMATIC.match(prompt.lstrip()):
        return "", []
    found = {
        f"lesson:{one.subject}: {one.wrong}": one for one in by_lesson(prompt, read_lessons(root))
    }
    new = [key for key in found if key not in shown][:LESSONS]
    parts = [LESSON_INTRO] if new else []
    parts += [f"- [{found[k].subject}] {found[k].wants} (was: {found[k].wrong})" for k in new]
    if "learn" not in shown and corrects(prompt):
        parts.append(LEARN)
        new.append("learn")
    return "\n".join(parts), new


def once(
    prompt: str,
    session: str,
    root: Path,
    lessons: bool = False,
    transcript: Path | None = None,
) -> str:
    """As suggest(), but a session hears of each note and each lesson one time only."""
    name = re.sub(r"\W", "", session)[:64]
    memo = Path(tempfile.gettempdir()) / f"jerry-brain-{name}.txt"
    shown = memo.read_text(encoding="utf-8").split("\n") if name and memo.exists() else []
    text = suggest(prompt, root, frozenset(shown), transcript=transcript)
    new = re.findall(r"^\[(02-Research/[^\]]+)\]", text, flags=re.M)
    if lessons:
        lesson, keys = teach(prompt, root, frozenset(shown))
        text = "\n\n".join(part for part in (lesson, text) if part)
        new += keys
    if text and name:
        memo.write_text("\n".join([*shown, *new]), encoding="utf-8")
    return text


def answer(message: dict, root: Path) -> str:
    """What a hook prints for a message, or for a web search about to run."""
    event = message.get("hook_event_name", "UserPromptSubmit")
    prompt = message["prompt"] if "prompt" in message else message["tool_input"]["query"]
    # A web search is Claude's own wording and names its subject: no lessons, no look at the chat.
    mine = "prompt" in message
    chat = Path(message["transcript_path"]) if mine and message.get("transcript_path") else None
    text = once(prompt, message.get("session_id", ""), root, lessons=mine, transcript=chat)
    if not text:
        return ""
    return json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}})


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) > 1:  # direct lookup from the skill
        print(suggest(" ".join(sys.argv[1:]), VAULT, asked=True) or "No saved research found.")
    elif os.environ.get("JERRY_BRAIN") != "off":  # off: for a comparison without the brain
        # A missing note or malformed input must not block the message.
        with contextlib.suppress(Exception):
            print(answer(json.load(sys.stdin), VAULT), end="")
