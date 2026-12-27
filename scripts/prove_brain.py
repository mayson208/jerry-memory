"""The old memory against the new one, by the plans in evals/proof/. Uses allowance.

Usage: python scripts/prove_brain.py WORK_FOLDER ROUND setup|questions|find|run|grade|report

WORK_FOLDER holds the copies of both versions and every raw answer. What is finished is skipped, so
each step can be repeated after a stop. ROUND is 1 (the upgrade) or 2 (after the fix of the search).
Questions, marks and results go to evals/proof/, those of round 2 to evals/proof/round-2/.
"""

from __future__ import annotations

import io
import json
import math
import random
import re
import runpy
import shutil
import statistics
import subprocess
import sys
import tarfile
import time
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FIRST = REPO / "evals/proof"
ROUND = sys.argv[2] if len(sys.argv) > 3 else "1"
PROOF = FIRST if ROUND == "1" else FIRST / f"round-{ROUND}"
PYTHON = (REPO / ".venv/Scripts/python.exe").as_posix()
# "first": the upgrade as tested in round 1. Only its search is tested again.
COMMITS = {
    "1": {"before": "9fbe975", "after": "c751408"},
    "2": {"before": "9fbe975", "first": "c751408", "after": "334d97c"},
}[ROUND]
VERSIONS = {"1": ("before", "after", "none"), "2": ("before", "after")}[ROUND]
REAL = "C:/Users/Rachel/Desktop/JERRY-MEMORY"
INSTALLED = "C:/Users/Rachel/.claude/skills/jerry-brain"
MODEL = "claude-opus-5-5"
TOOLS = "Read,Grep,Glob,Skill,WebSearch,WebFetch"
END = " Look it up if you are not sure. Answer in at most 150 words."
SAMPLE, RUNS, UNRELATED = (20 if ROUND == "1" else 30), 2, 60
NUMBERS = ("facts", "cost", "seconds", "tokens", "steps", "searches")

WRITER = """You write test questions for a search tool. Below is one research note. Imagine a
developer who works alone on games, 3D models and AI tools, and who has never seen this note.
- precise: a question this developer could type to a coding assistant while working, that this note
  answers. Two or three concrete things asked at once. It must make sense without the note.
- everyday: another message about the same subject the way people really type: short, casual, the
  problem as they see it, without the technical terms of the note.
Never mention a note, research or a document in either one.
- facts: exactly four short facts from the note that a good answer to "precise" must contain. Each
  one can be checked by itself, says one thing, and is really asked for by the question."""
STRANGER = """Write {n} different messages a developer could type to a coding assistant, some long,
some short, some casual, from everyday programming, writing, computer and life subjects. None of
them may be about a subject in this list:\n"""
AGAIN = """=== End of the note ===
These two were asked before. Ask about other parts of the note, in other words:"""
MARKER = """You mark answers to a question. For each answer and each numbered fact, decide if the
answer states that fact correctly (the same meaning; rounding and other words are fine). Partly or
vaguely is not enough. "wrong" counts the statements in the answer that contradict one of the facts.
Judge only the content, not the style, and not where the answer says it got its information."""


def obj(**fields: object) -> dict:
    return {"type": "object", "properties": fields, "required": list(fields)}


def many(of: object) -> dict:
    return {"type": "array", "items": of}


TEXT = {"type": "string"}
NUMBER = {"type": "integer"}


def claude(prompt: str, folder: Path, *more: str) -> dict:
    command = [shutil.which("claude") or "claude", "-p", "--output-format", "json"]
    command += ["--strict-mcp-config", "--setting-sources", "project", "--no-session-persistence"]
    out = subprocess.run(
        [*command, "--model", MODEL, *more],
        input=prompt,
        cwd=folder,
        capture_output=True,
        encoding="utf-8",
        timeout=900,
    )
    try:
        said = json.loads(out.stdout)
    except json.JSONDecodeError:
        raise SystemExit(f"Claude gave no answer: {out.stdout[:300]} {out.stderr[:300]}") from None
    if said["is_error"]:
        raise SystemExit(f"Claude stopped: {said.get('result')}")
    return said


def judge(prompt: str, system: str, schema: dict, saved: Path) -> dict:
    """An answer in a fixed form, from a Claude without tools, settings or memory."""
    if not saved.exists():
        empty = saved.parent / "empty"
        empty.mkdir(parents=True, exist_ok=True)
        form = json.dumps(schema)
        said = claude(
            prompt, empty, "--tools", "", "--system-prompt", system, "--json-schema", form
        )
        saved.write_text(json.dumps(said), encoding="utf-8")
    return json.loads(saved.read_text(encoding="utf-8"))["structured_output"]


def read(name: str, folder: Path = PROOF) -> list[dict]:
    text = (folder / name).read_text(encoding="utf-8")
    return [json.loads(line) for line in text.splitlines()]


def write(name: str, rows: list[dict]) -> None:
    text = "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)
    (PROOF / name).write_text(text, encoding="utf-8")


def at_once(work: Callable[..., dict], jobs: list[tuple], workers: int) -> list[dict]:
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(lambda job: work(*job), jobs))


def setup(work: Path) -> None:
    """A copy of each version, and a project folder that uses only that version."""
    for version in {**COMMITS, **dict.fromkeys(VERSIONS)}:
        place = work / "projects" / version
        (place / ".claude").mkdir(parents=True, exist_ok=True)
        subprocess.run(
            ["git", "init", "-q"], cwd=place, check=True
        )  # or it is part of another repo
        vaults = (work / "vaults").as_posix().replace("C:", "//c")
        others = [f"Read({vaults}/{other}/**)" for other in COMMITS if other != version]
        settings: dict = {
            "permissions": {"deny": [f"Read({REAL.replace('C:', '//c')}/**)", *others]}
        }
        # The instructions of this PC name the real vault. Each version may only know its own copy.
        home = Path.home().as_posix()
        settings["claudeMdExcludes"] = [
            f"{home}/.claude/**",
            f"{home}/AGENTS.md",
            f"{home}/CLAUDE.md",
        ]
        settings["autoMemoryEnabled"] = False
        if version in COMMITS:
            vault = work / "vaults" / version
            packed = subprocess.run(
                ["git", "archive", COMMITS[version], "--", ".", ":!evals"],
                cwd=REPO,
                capture_output=True,
                check=True,
            )
            shutil.rmtree(vault, ignore_errors=True)
            with tarfile.open(fileobj=io.BytesIO(packed.stdout)) as files:
                files.extractall(vault, filter="data")
            skill = place / ".claude/skills/jerry-brain"
            shutil.rmtree(skill, ignore_errors=True)
            shutil.copytree(vault / "skills/jerry-brain", skill)
            page = (skill / "SKILL.md").read_text(encoding="utf-8")
            page = page.replace(INSTALLED, skill.as_posix()).replace(REAL, vault.as_posix())
            page = page.replace(f"{vault.as_posix()}/.venv", f"{REAL}/.venv")
            (skill / "SKILL.md").write_text(page, encoding="utf-8")
            script = skill / "scripts/suggest.py"
            code, changed = re.subn(
                r"^VAULT = .*$",
                f'VAULT = Path("{vault.as_posix()}")',
                script.read_text(encoding="utf-8"),
                flags=re.M,
            )
            assert changed == 1
            script.write_text(code, encoding="utf-8")
            line = f"{PYTHON} -I -X utf8 {script.as_posix()}"
            hook = {"hooks": [{"type": "command", "command": line, "timeout": 5}]}
            settings["hooks"] = {"UserPromptSubmit": [hook]}
            if version != "before":  # the old one did not look at web searches
                settings["hooks"]["PreToolUse"] = [{"matcher": "WebSearch", **hook}]
            index = [PYTHON, "-m", "jerry_memory.cli", "--vault", str(vault), "index"]
            subprocess.run(index, check=True, cwd=REPO)
        (place / ".claude/settings.json").write_text(json.dumps(settings, indent=1), "utf-8")


def questions(work: Path) -> None:
    notes = sorted((work / "vaults/before/02-Research").glob("*.md"))
    notes = [note for note in notes if note.stem != "_INDEX"]
    form = obj(precise=TEXT, everyday=TEXT, facts=many(TEXT))
    asked = {} if ROUND == "1" else {row["note"]: row for row in read("questions.jsonl", FIRST)}

    def one(note: Path) -> dict:
        text = note.read_text(encoding="utf-8-sig")
        text = re.sub(r"^\*\*(Related|Asked as|Why):\*\*.*\n", "", text, flags=re.M)
        if ROUND != "1":
            old = asked[note.stem]
            text += f"\n\n{AGAIN}\n- {old['precise']}\n- {old['everyday']}"
        made = judge(text[-40000:], WRITER, form, work / f"questions/{note.stem}.json")
        return {"note": note.stem, **made}

    write("questions.jsonl", at_once(one, [(note,) for note in notes], 6))
    titles = "\n".join(note.stem.replace("-", " ") for note in notes)
    if ROUND != "1":
        old_ones = "\n".join(row["message"] for row in read("unrelated.jsonl", FIRST))
        titles += f"\n\nThese were written before. Write none that are like them:\n{old_ones}"
    made = judge(
        titles,
        STRANGER.format(n=UNRELATED),
        obj(messages=many(TEXT)),
        work / "questions/_unrelated.json",
    )
    write("unrelated.jsonl", [{"message": text} for text in made["messages"][:UNRELATED]])


def find(work: Path) -> None:
    """Test 1. No Claude runs."""
    rows = []
    tools = {
        version: runpy.run_path(
            str(work / f"projects/{version}/.claude/skills/jerry-brain/scripts/suggest.py")
        )
        for version in COMMITS
    }
    asked = [
        (q["note"], kind, q[kind])
        for q in read("questions.jsonl")
        for kind in ("precise", "everyday")
    ]
    asked += [("", "unrelated", q["message"]) for q in read("unrelated.jsonl")]
    for note, kind, text in asked:
        row: dict = {"note": note, "kind": kind}
        for version, tool in tools.items():
            start = time.perf_counter()
            answer = tool["suggest"](text, tool["VAULT"])
            spent = time.perf_counter() - start
            named = re.findall(r"^\[?02-Research/([\w.-]+)\.md(?:\]| L\d)", answer, flags=re.M)
            row[version] = {
                "notes": named,
                "right": note in named[:2] if note else not answer,
                "tokens": round(len(answer) / 4),
                "ms": round(spent * 1000, 1),
            }
        rows.append(row)
    write("found.jsonl", rows)


def sample() -> list[dict]:
    rows = read("questions.jsonl")
    return sorted(random.Random(int(ROUND)).sample(rows, SAMPLE), key=lambda row: row["note"])


def ask(work: Path, question: str, version: str) -> dict:
    more = ["--tools", TOOLS, "--allowedTools", TOOLS]
    if version in COMMITS:  # on this PC a line in the global instructions says this
        vault = (work / "vaults" / version).as_posix()
        more += ["--append-system-prompt", f"Full memory vault: {vault}"]
    return claude(question, work / "projects" / version, *more)


def answer(work: Path, note: str, question: str, version: str, turn: int) -> dict:
    saved = work / f"answers/{note}-{version}-{turn}.json"
    if not saved.exists():
        saved.parent.mkdir(exist_ok=True)
        said = ask(work, question + END, version)
        saved.write_text(json.dumps(said), encoding="utf-8")
        print(f"{note[:44]:44} {version:6} {turn} {said['total_cost_usd']:.3f}", flush=True)
    said = json.loads(saved.read_text(encoding="utf-8"))
    use = said["usage"]
    kinds = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")
    return {
        "note": note,
        "version": version,
        "run": turn,
        "cost": round(said["total_cost_usd"], 4),
        "seconds": round(said["duration_ms"] / 1000, 1),
        "tokens": sum(use[kind] for kind in kinds) + use["output_tokens"],
        "steps": said["num_turns"],
        "searches": sum(m["webSearchRequests"] for m in said["modelUsage"].values()),
        "answer": said["result"],
    }


def run(work: Path) -> None:
    """Test 2. The versions of one question run side by side, two questions at a time."""
    for version in VERSIONS:  # fills the cache, so that no first question pays for it
        ask(work, "Say hello.", version)
    jobs = [
        (work, row["note"], row["precise"], version, turn)
        for turn in range(1, RUNS + 1)
        for row in sample()
        for version in VERSIONS
    ]
    write("answers.jsonl", at_once(answer, jobs, 6))


def grade(work: Path) -> None:
    answers = read("answers.jsonl")
    form = obj(marks=many(obj(answer=NUMBER, facts_right=many(NUMBER), wrong=NUMBER)))

    def one(row: dict) -> dict:
        mine = [a for a in answers if a["note"] == row["note"]]
        random.Random(row["note"]).shuffle(mine)
        facts = "\n".join(f"{n}. {fact}" for n, fact in enumerate(row["facts"], 1))
        parts = [f"Question: {row['precise']}", f"Facts:\n{facts}"]
        parts += [f"=== Answer {n} ===\n{a['answer']}" for n, a in enumerate(mine, 1)]
        made = judge("\n\n".join(parts), MARKER, form, work / f"marks/{row['note']}.json")
        marks = {mark["answer"]: mark for mark in made["marks"]}
        assert sorted(marks) == list(range(1, len(mine) + 1)), row["note"]
        for n, a in enumerate(mine, 1):
            a["facts"] = len(set(marks[n]["facts_right"]) & set(range(1, len(row["facts"]) + 1)))
            a["wrong"] = marks[n]["wrong"]
        return {}

    at_once(one, [(row,) for row in sample()], 4)
    write("answers.jsonl", answers)


def compared(old: list[float], new: list[float]) -> dict:
    """Paired by question: the mean difference, its 95% interval and a sign-flip test."""
    dice = random.Random(1)
    gaps = [b - a for a, b in zip(old, new, strict=True)]
    mean = statistics.fmean(gaps)
    draws = sorted(statistics.fmean(dice.choices(gaps, k=len(gaps))) for _ in range(20000))
    flips = [abs(statistics.fmean(g * dice.choice((-1, 1)) for g in gaps)) for _ in range(20000)]
    return {
        "old": round(statistics.fmean(old), 4),
        "new": round(statistics.fmean(new), 4),
        "difference": round(mean, 4),
        "low": round(draws[499], 4),
        "high": round(draws[19499], 4),
        "p": round((1 + sum(f >= abs(mean) - 1e-12 for f in flips)) / 20001, 5),
        "new_higher": sum(g > 0 for g in gaps),
        "same": sum(g == 0 for g in gaps),
        "new_lower": sum(g < 0 for g in gaps),
    }


def mcnemar(gained: int, lost: int) -> float:
    n = gained + lost
    tail = sum(math.comb(n, k) for k in range(min(gained, lost) + 1)) / 2**n
    return min(1.0, 2 * tail)


def report(work: Path) -> None:
    out: dict = {"found": {}, "answers": {}}
    rows = read("found.jsonl")
    for kind in ("precise", "everyday", "unrelated"):
        mine = [row for row in rows if row["kind"] == kind]
        gained = sum(r["after"]["right"] and not r["before"]["right"] for r in mine)
        lost = sum(r["before"]["right"] and not r["after"]["right"] for r in mine)
        out["found"][kind] = {
            "questions": len(mine),
            **{v: sum(r[v]["right"] for r in mine) for v in ("before", "after")},
            "gained": gained,
            "lost": lost,
            "p": mcnemar(gained, lost),
        }
        if ROUND != "1":
            out["found"][kind]["first"] = sum(r["first"]["right"] for r in mine)
    for version in COMMITS:
        out["found"][f"ms_{version}"] = statistics.median(r[version]["ms"] for r in rows)
    answers = read("answers.jsonl")

    def means(version: str, what: str) -> list[float]:
        return [
            statistics.fmean(
                a[what] for a in answers if a["note"] == row["note"] and a["version"] == version
            )
            for row in sample()
        ]

    pairs = (("before", "after"), ("none", "after"), ("none", "before"))
    for old, new in pairs if "none" in VERSIONS else pairs[:1]:
        out["answers"][f"{old} -> {new}"] = {
            what: compared(means(old, what), means(new, what)) for what in (*NUMBERS, "wrong")
        }
    (PROOF / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    if ROUND != "1":
        print(json.dumps(out, indent=1))
        return
    data = {
        "mean": {
            v: {k: round(statistics.fmean(means(v, k)), 4) for k in NUMBERS} for v in VERSIONS
        },
        "found": out["found"],
        "rows": [
            {
                "name": row["note"].replace("-", " "),
                **{v: means(v, "facts")[n] for v in VERSIONS},
            }
            for n, row in enumerate(sample())
        ],
    }
    page = (PROOF / "page.html").read_text(encoding="utf-8")
    page = re.sub(r"(?m)^const D=.*$", lambda _: f"const D={json.dumps(data)};", page)
    (PROOF / "page.html").write_text(page, encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    STEPS = {s.__name__: s for s in (setup, questions, find, run, grade, report)}
    PROOF.mkdir(exist_ok=True)
    STEPS[sys.argv[3]](Path(sys.argv[1]).resolve())
