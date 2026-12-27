"""The notes follow 05-Preferences/Vault-Rules.md, and the checker notices when they do not."""

import runpy
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[1] / "scripts/check_vault.py"
CV = runpy.run_path(str(SCRIPT))

NOTE = """# Wall jumps

**Topic:** Games
**Researched:** 2030-01-02
**Related:** [[Dashes]]
**Asked as:** how far to jump off a wall · wall jump feels short

## Answer first
Six meters a second out and eight and a half up, then lock the steering for half a second.

## Sources
- https://example.com
"""
GOOD = {
    "00-HOME.md": "# Home\n[[Jerry]]\n",
    "03-People/Jerry.md": "# Jerry\n",
    "02-Research/_INDEX.md": (
        "# Index\n| [[#Games]] | 2 | x |\n\n## Games\n"
        "- [[Wall-Jumps]] — how far a wall jump goes\n- [[Dashes]] — how fast a dash is\n"
    ),
    "02-Research/Wall-Jumps.md": NOTE,
    "02-Research/Dashes.md": (
        NOTE.replace("Wall jumps", "Dashes")
        .replace("[[D", "[[Wall-Jumps|D")
        .replace("how far to jump off a wall · wall jump feels short", "how fast is a dash")
    ),
    "06-Sessions/_INDEX.md": "# Log\n| [[2030-01-02]] | Not summarized yet |\n",
    "06-Sessions/2030-01-02.md": "# Session\n",
}


def problems(changes=None, files=()):
    texts = {p: t for p, t in (GOOD | (changes or {})).items() if t is not None}
    return CV["check"](CV["Vault"](texts, set(texts) | set(files)))


def test_the_real_vault_follows_the_rules():
    assert CV["check"](CV["load"]()) == []


def test_a_tidy_vault_has_no_problems():
    assert problems() == []


WALL = "02-Research/Wall-Jumps.md"
INDEX = "02-Research/_INDEX.md"
JERRY = "03-People/Jerry.md"


@pytest.mark.parametrize(
    ("path", "text", "expected"),
    [
        ("Loose.md", "# Loose\n", "loose note"),
        ("09-New/Thing.md", "# Thing\n", "not one of the vault's folders"),
        ("03-People/Two Words.md", "# Two\n", "spaces"),
        ("06-Sessions/Monday.md", "# Monday\n", "YYYY-MM-DD"),
        (JERRY, "\n# Jerry\n", "first line"),
        (JERRY, "# Jerry (2030-01-02)\n", "date belongs"),
        (JERRY, "# Jerry\n[[Nobody]]\n", "leads nowhere"),
        (JERRY, "# Jerry\n[x](gone.png)\n", "leads nowhere"),
        (JERRY, "# Jerry\n[x](file:///C:/x.md)\n", "only works on one PC"),
        (JERRY, "# Jerry\njerry" + "@" + "mail.com\n", "email address"),
        (JERRY, "# Jerry\n(203) 555" + "-0100\n", "phone number"),
        (JERRY, "# Jerry\nghp" + "_" + "a" * 36 + "\n", "key or token"),
        ("00-HOME.md", "# Home\n", "has no line in 00-HOME.md"),
        (WALL, NOTE.replace("** Games", "** Cars"), "**Topic:** Games"),
        (WALL, NOTE.replace("2030-01-02", "last week"), "Researched"),
        (WALL, NOTE.replace("[[Dashes]]", "none"), "Related"),
        (WALL, NOTE.replace("**Asked as:**", "**Said:**"), "Asked as"),
        (WALL, NOTE.replace("## Answer first", "## Notes"), "Answer first"),
        (WALL, NOTE.replace("Six meters", "## Table\nSix meters"), "Answer first"),
        (WALL, NOTE.replace("## Sources", "## More"), "Sources"),
        (WALL, NOTE.replace("- https://example.com", "None saved."), "names no source"),
        (WALL, NOTE.replace("half a second.", "half a second. " * 60), "answer is too long"),
        (WALL, NOTE + "more words " * 1300, "over 2500 words"),
        (WALL, NOTE.replace("wall jump feels short", "How fast is a dash"), "also asked of"),
        (INDEX, GOOD[INDEX].replace("| 2 |", "| 3 |"), "table says 3"),
        (INDEX, GOOD[INDEX].replace("how far a wall jump goes", "jumps"), "say what it answers"),
        (
            "06-Sessions/_INDEX.md",
            GOOD["06-Sessions/_INDEX.md"].replace("| [[", "| [[2030-01-02]] | Busy |\n| [["),
            "past day has no summary",
        ),
    ],
)
def test_each_broken_rule_is_reported(path, text, expected):
    found = problems({path: text})
    assert any(expected in problem for _, problem in found), found


def test_a_name_shared_by_two_notes_needs_its_folder():
    twin = {"04-Ideas/Jerry.md": "# Jerry\n", "04-Ideas/_INDEX.md": "# Ideas\n[[04-Ideas/Jerry]]\n"}
    assert any("fits 2 notes" in p for _, p in problems(twin))
    assert problems(twin | {"00-HOME.md": "# Home\n[[03-People/Jerry]]\n"}) == []


def test_code_is_not_read_as_links():
    assert problems({JERRY: "# Jerry\n`[[Nobody]]`\n```\n[x](gone.md)\n```\n"}) == []
