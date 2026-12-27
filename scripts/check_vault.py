"""Checks the notes against 05-Preferences/Vault-Rules.md. Standard library only, changes nothing.

Usage: python scripts/check_vault.py [--staged]

Looks at notes Git knows about, so a note someone is still writing does not count yet.
--staged reports only the files in the coming commit (the pre-commit hook uses it).
"""

from __future__ import annotations

import io
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
HOME = "00-HOME.md"
ROOT_NOTES = {HOME, "README.md", "AGENTS.md", "CLAUDE.md"}
NOTE_FOLDERS = {
    "01-Projects", "02-Research", "03-People", "04-Ideas",
    "05-Preferences", "06-Sessions", "07-Reference", "08-Templates",
}  # fmt: skip
OTHER_FOLDERS = {
    ".githooks", ".github", ".obsidian", "assets", "docs", "evals", "scripts", "skills", "src",
    "tests",
}  # fmt: skip
STARTER = "08-Templates/Project-Starter/"  # files to copy into other repos, not notes
RESEARCH_INDEX = "02-Research/_INDEX.md"
SESSION_INDEX = "06-Sessions/_INDEX.md"

CODE = re.compile(r"```.*?(?:```|\Z)|`[^`\n]*`", re.S)
WIKILINK = re.compile(r"\[\[([^\]]+)\]\]")
MD_LINK = re.compile(r"\]\(([^)\s]+)\)")
DATE = r"20\d\d-\d\d-\d\d"
LONGEST_ANSWER = 650  # characters; other chats are handed the first 500
LONGEST_NOTE = 2500  # words; the longest note was 2,373 when this was set
OWN_WORK = re.compile(r"Mason|`[^`\n]+`")  # tested here, or in a file someone can open
PRIVATE = {
    "an email address": re.compile(
        r"\b(?!git@|noreply@)[\w.+-]+@(?!example\.|users\.noreply\.)[\w-]+\.[a-z]{2,}\b", re.I
    ),
    "a phone number": re.compile(r"(?<![\w.-])(?:\(\d{3}\) ?|\d{3}[-.])\d{3}[-.]\d{4}(?![\w.-])"),
    "a key or token": re.compile(
        r"\b(?:sk-[\w-]{16,}|gh[pousr]_\w{20,}|github_pat_\w{20,}|AKIA[A-Z0-9]{16}|AIza[\w-]{30,}"
        r"|xox[abprs]-[\w-]{10,})|-----BEGIN [A-Z ]*PRIVATE KEY-----"
    ),
}


def targets(text: str) -> list[str]:
    """What the [[links]] of a note point at, without heading and label."""
    found = (re.split(r"\\?\||#", link)[0] for link in WIKILINK.findall(CODE.sub("", text)))
    return [t.strip().removesuffix(".md") for t in found if t.strip()]


class Vault:
    def __init__(self, texts: dict[str, str], files: set[str]) -> None:
        self.texts = texts  # every Markdown file: path -> text
        self.files = files  # every file, for links to pictures and scripts
        self.by_name: dict[str, list[str]] = {}
        for path in texts:
            self.by_name.setdefault(PurePosixPath(path).stem.lower(), []).append(path)
        self.by_path = {path.removesuffix(".md").lower(): path for path in texts}

    def resolve(self, target: str) -> list[str]:
        target = target.lower()
        if target in self.by_path:
            return [self.by_path[target]]
        return [] if "/" in target else self.by_name.get(target, [])

    def linked_from(self, path: str) -> set[str]:
        return {p for t in targets(self.texts.get(path, "")) for p in self.resolve(t)}


def is_note(path: str) -> bool:
    return path.split("/")[0] in NOTE_FOLDERS | {HOME} and not path.startswith(STARTER)


def check_place(vault: Vault) -> list[tuple[str, str]]:
    problems = []
    for path in sorted(vault.files):
        top, _, rest = path.partition("/")
        if rest and top not in NOTE_FOLDERS | OTHER_FOLDERS:
            problems.append((path, f"'{top}/' is not one of the vault's folders"))
        elif not rest and path.endswith(".md") and path not in ROOT_NOTES:
            problems.append((path, "loose note in the root: put it in a folder"))
    return problems


def check_note(vault: Vault, path: str, text: str) -> list[str]:
    problems = []
    name = PurePosixPath(path).stem
    if not re.fullmatch(r"[\w.-]+", name):
        problems.append("file name has spaces or odd characters: use Words-With-Hyphens")
    if path.startswith("06-Sessions/") and name != "_INDEX" and not re.match(DATE, name):
        problems.append("a session note's name starts with YYYY-MM-DD")
    first = text.split("\n", 1)[0]
    if not re.match(r"# \S", first):
        problems.append("the first line is not a '# Title'")
    elif not path.startswith("06-Sessions/") and re.search(DATE, first):
        problems.append("the date belongs in the lines under the title, not in it")

    plain = CODE.sub("", text)
    if not path.startswith("08-Templates/"):  # their links are examples
        for target in targets(text):
            hits = vault.resolve(target)
            if not hits:
                problems.append(f"[[{target}]] leads nowhere")
            elif len(hits) > 1:
                problems.append(f"[[{target}]] fits {len(hits)} notes: write the folder too")
    for link in MD_LINK.findall(plain):
        if link.startswith("file:"):
            problems.append(f"{link} only works on one PC: use [[a link]] or `a path`")
        elif not re.match(r"[a-z]+:|#", link):
            goal = (ROOT / path).parent.joinpath(link.split("#")[0]).resolve()
            if not goal.exists():
                problems.append(f"({link}) leads nowhere")
    problems += [f"contains {what}" for what, rule in PRIVATE.items() if rule.search(text)]
    return problems


def check_listed(vault: Vault, notes: list[str]) -> list[tuple[str, str]]:
    """Every note can be reached from its folder's index, or from the home page."""
    problems = []
    for path in notes:
        folder = path.rpartition("/")[0]
        lists = [f"{folder}/_INDEX.md", f"{folder}/README.md"]
        if path == HOME or path in lists:
            continue
        places = [p for p in lists if p in vault.texts] or [HOME]
        if not any(path in vault.linked_from(place) for place in places):
            problems.append((path, f"has no line in {places[0]}"))
    return problems


def check_research(vault: Vault, notes: list[str]) -> list[tuple[str, str]]:
    problems = []
    topic_of: dict[str, str] = {}
    topic = ""
    topics = []
    index = vault.texts.get(RESEARCH_INDEX, "")
    for line in index.split("\n"):
        if line.startswith("## "):
            topic = line[3:].strip()
            topics.append(topic)
        elif entry := re.match(r"- \[\[([^\]|#]+)[^\]]*\]\](.*)", line):
            if entry[1] in topic_of:
                problems.append((RESEARCH_INDEX, f"{entry[1]} is listed twice"))
            topic_of[entry[1]] = topic
            if len(entry[2].split()) < 4:
                problems.append((RESEARCH_INDEX, f"{entry[1]}: say what it answers"))
    counts = Counter(topic_of.values())
    said = dict(re.findall(r"^\| \[\[#([^\]]+)\]\] \| *(\d+) *\|", index, flags=re.M))
    for topic in topics:
        if said.get(topic) != str(counts[topic]):
            problems.append(
                (RESEARCH_INDEX, f"table says {said.get(topic)} for '{topic}', not {counts[topic]}")
            )

    first_with: dict[str, str] = {}  # an "Asked as" phrase -> the note that has it
    for path in notes:
        name = PurePosixPath(path).stem
        if not path.startswith("02-Research/") or name == "_INDEX":
            continue
        text = vault.texts[path]
        head = "\n".join(text.split("\n")[:10])
        given = re.search(r"^\*\*Topic:\*\* (.+)$", head, flags=re.M)
        if not given or given[1].strip() != topic_of.get(name):
            want = topic_of.get(name, "a heading of _INDEX.md")
            problems.append((path, f"needs '**Topic:** {want}' under the title"))
        if not re.search(rf"^\*\*Researched:\*\* {DATE}\b", head, flags=re.M):
            problems.append((path, "needs '**Researched:** YYYY-MM-DD' under the title"))
        if not re.search(r"^\*\*Related:\*\* .*\[\[", head, flags=re.M):
            problems.append((path, "needs '**Related:**' with a link under the title"))
        asked = re.search(r"^\*\*Asked as:\*\* (.+)$", head, flags=re.M)
        if not asked or len(asked[1].split()) < 2:
            problems.append(
                (path, "needs '**Asked as:**' with everyday ways to ask, split by ' · '")
            )
        answer = re.search(
            r"^## (?:Answer first|Summary)$\n(.*?)(?=^## |\Z)", text, flags=re.M | re.S
        )
        if not answer or len(answer[1].split()) < 15:
            problems.append(
                (path, "needs '## Answer first' with the answer in two or three sentences")
            )
        elif len(re.sub(r"\s+", " ", answer[1]).strip()) > LONGEST_ANSWER:
            problems.append(
                (path, "the answer is too long: about 500 characters, details below it")
            )
        sources = re.search(r"^## Sources$\n(.*)", text, flags=re.M | re.S)
        if not sources:
            problems.append((path, "needs a '## Sources' section"))
        elif not re.search(r"https?://", text) and not OWN_WORK.search(sources[1]):
            problems.append((path, "names no source: a link, a file, or a test on Mason's PC"))
        if len(text.split()) > LONGEST_NOTE:
            problems.append((path, f"over {LONGEST_NOTE} words: cut it or split off a subject"))
        for phrase in {p.strip().lower() for p in asked[1].split("\u00b7")} if asked else ():
            if phrase in first_with:
                other = PurePosixPath(first_with[phrase]).stem
                problems.append((path, f"'{phrase}' is also asked of {other}: merge or reword"))
            first_with.setdefault(phrase, path)
    return problems


def check_sessions(vault: Vault) -> list[tuple[str, str]]:
    rows = [r for r in vault.texts.get(SESSION_INDEX, "").split("\n") if r.startswith("| [[")]
    return [
        (SESSION_INDEX, f"a past day has no summary: {row[:20]}")
        for row in rows[1:]  # the first row is the current day
        if "Not summarized yet" in row
    ]


def check(vault: Vault) -> list[tuple[str, str]]:
    notes = sorted(filter(is_note, vault.texts))
    problems = check_place(vault)
    for path in notes:
        problems += [(path, p) for p in check_note(vault, path, vault.texts[path])]
    return (
        problems + check_listed(vault, notes) + check_research(vault, notes) + check_sessions(vault)
    )


def git(*args: str) -> list[str]:
    out = subprocess.run(
        ["git", *args, "-z"], cwd=ROOT, capture_output=True, encoding="utf-8", check=True
    )
    return [name for name in out.stdout.split("\0") if name]


def load() -> Vault:
    files = {f for f in git("ls-files") if (ROOT / f).is_file()}
    # utf-8-sig: a byte order mark would hide the title.
    texts = {f: (ROOT / f).read_text(encoding="utf-8-sig") for f in files if f.endswith(".md")}
    return Vault(texts, files)


def main(args: list[str]) -> int:
    problems = check(load())
    if "--staged" in args and not git("diff", "--cached", "--name-only", "--diff-filter=DR"):
        # A removed or renamed note can break any other note, so then everything counts.
        staged = set(git("diff", "--cached", "--name-only"))
        problems = [p for p in problems if p[0] in staged]
    for path, problem in problems:
        print(f"{path}: {problem}")
    print(f"vault: {len(problems)} problem(s). Rules: 05-Preferences/Vault-Rules.md"
          if problems else "vault: all notes follow the rules")  # fmt: skip
    return 1 if problems else 0


if __name__ == "__main__":
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main(sys.argv[1:]))
