"""Compares a game's movement numbers with the ones Mason played.

Usage: python check_tuning.py FILE [FILE ...]     .cs or .json, a later file wins
       exits 1 if a number Mason liked has changed

Standard library only. Meters, seconds, and ticks of 1/60 second. The numbers come from the note
Movement-Moves-Library.md, and a test in JERRY-MEMORY checks that both still agree.
"""

import json
import re
import sys
from pathlib import Path

LIKED = {
    "dashSpeed": 14,
    "dashTicks": 10,
    "dashCooldown": 18,
    "airDashes": 2,
    "dashDownSpeed": 22,
    "momentumGain": 2,
    "momentumMax": 9,
    "perfectTicks": 1,
    "perfectWallTicks": 3,
    "mistimeLoss": 0.35,
    "wallBounceAngle": 30,
}
BUILT = {
    "runSpeed": 7,
    "runAcceleration": 90,
    "brake": 80,
    "jumpSpeed": 9,
    "gravity": 25,
    "coyoteTicks": 6,
    "jumpBufferTicks": 6,
    "airControl": 38,
    "airDrag": 3,
    "slideBoost": 3,
    "slideBoostMaxSpeed": 15,
    "slideFriction": 5,
    "slideBoostCooldown": 60,
    "wallRunSpeed": 9,
    "wallTicksMax": 50,
    "wallJumpOut": 6,
    "wallJumpUp": 8.5,
}
NUMBER = r"(\w+)\s*=\s*(-?[\d.]+)f?"


def flat(tree: dict, inside: str = "") -> dict[str, float]:
    """Every number, named like 'dashSpeed'. An action's numbers are named like 'slash.windup'."""
    found = {}
    for name, value in tree.items():
        if isinstance(value, dict):
            found |= flat(value, f"{name}." if "windup" in value else "")
        elif isinstance(value, int | float) and not isinstance(value, bool):
            found[inside + name] = value
    return found


def read(path: Path) -> dict[str, float]:
    text = path.read_text(encoding="utf-8-sig")
    if path.suffix == ".json":
        return flat(json.loads(text))
    found = {
        name: float(value)
        for name, value in re.findall(rf"public (?:float|int) {NUMBER}\s*;", text)
    }
    for action, body in re.findall(r"(\w+) = new \w+ \{([^}]*)\}", text):
        found |= {f"{action}.{name}": float(value) for name, value in re.findall(NUMBER, body)}
    return found


def check(numbers: dict[str, float]) -> tuple[list[str], list[str]]:
    """What is wrong, and what is only worth knowing."""
    wrong, notes = [], []
    if not set(numbers) & set(LIKED):
        return ["none of the known names found: rename the numbers as in this script"], []
    for table, where, about in ((LIKED, wrong, "Mason liked"), (BUILT, notes, "played with")):
        for name, value in table.items():
            if name not in numbers:
                notes.append(f"{name}: not in these files ({about} {value:g})")
            elif abs(numbers[name] - value) > 1e-4:
                where.append(f"{name}: {numbers[name]:g}, {about} {value:g}")
    for name, opens in numbers.items():
        action, _, part = name.partition(".")
        first = numbers.get(f"{action}.windup", 0)
        if part == "cancelOpen" and numbers.get(f"{action}.active") and opens <= first:
            notes.append(
                f"{action}: may be cancelled from tick {opens:g}, the first tick it can hit. "
                f"Open it at {first + 1:g}, or check that the code refuses it"
            )
    return wrong, notes


def main(args: list[str]) -> int:
    if not args or args[0].startswith("-"):
        print(__doc__)
        return 1
    numbers: dict[str, float] = {}
    notes = []
    for path in map(Path, args):
        new = read(path)
        if numbers:
            notes += [
                f"{name}: {path.name} overrides {numbers[name]:g} with {value:g}"
                for name, value in new.items()
                if name in numbers and abs(numbers[name] - value) > 1e-4
            ]
            if gone := sorted(n for n in set(new) - set(numbers) if "." not in n):
                notes.append(f"{path.name} still holds unused numbers: {', '.join(gone[:8])}")
        numbers |= new
    wrong, more = check(numbers)
    print("\n".join(f"WRONG  {line}" for line in wrong) or "the numbers Mason liked are unchanged")
    print("\n".join(f"note   {line}" for line in notes + more))
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
