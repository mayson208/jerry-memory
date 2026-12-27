"""Checks a machine's numbers before it is modeled: sizes against the real ones, and the motion.

Usage: python check_mechanism.py sheet.json     exits 1 if something is wrong
       python check_mechanism.py --example      prints a sheet to fill in

Standard library only, no Blender. Angles are crank degrees, sizes are mm.
"""

import json
import sys
from pathlib import Path

EXAMPLE = {
    "sizes": [
        # "overall" marks length, width and height. "real": null means it was not found yet.
        {"name": "length", "real": 450, "model": 452, "source": "drawing", "overall": True},
        {"name": "cylinder spacing", "real": 113, "model": 113, "source": "repair manual"},
        {"name": "roller radius", "real": 8.5, "model": 8.5, "source": "guess"},
    ],
    "tolerance_percent": 1.0,
    "motion": {
        "strokes": 4,
        "firing_order": [1, 3, 2, 4],
        # Where each crank pin sits when the crank is at 0, and where its cylinder points.
        "pins": {"1": 0, "2": 180, "3": 180, "4": 0},
        "cylinders": {"1": 0, "2": 180, "3": 0, "4": 180},
        # The angle where each valve is open widest, counted from cylinder 1 firing at 0.
        "intake_peak": {"1": 470, "2": 110, "3": 650, "4": 290},
        "exhaust_peak": {"1": 250, "2": 610, "3": 430, "4": 70},
        "open_for": 255,
    },
}


def apart(a: float, b: float, turn: float) -> float:
    """The shortest way between two angles on a circle of `turn` degrees."""
    return abs((a - b + turn / 2) % turn - turn / 2)


def check_sizes(sheet: dict) -> list[str]:
    problems = []
    sizes = sheet.get("sizes", [])
    if not any(size.get("overall") for size in sizes):
        problems.append("no overall size: find the real length, width or height first")
    for size in sizes:
        name, real, model = size["name"], size.get("real"), size.get("model")
        guess = "guess" in str(size.get("source", "")).lower()
        if real is None or not size.get("source"):
            problems.append(f"{name}: no real size with a source. Look it up before modeling")
        elif size.get("overall") and guess:
            problems.append(f"{name}: an overall size cannot be a guess")
        elif model is not None:
            off = 100 * (model - real) / real
            if abs(off) > size.get("tolerance_percent", sheet.get("tolerance_percent", 1.0)):
                problems.append(f"{name}: model {model:g}, real {real:g} ({off:+.0f}%)")
    return problems


def check_motion(motion: dict) -> list[str]:
    """Turns the crank through a whole cycle: two turns for a four-stroke engine."""
    problems = []
    cycle = 720 if motion.get("strokes", 4) == 4 else 360
    order = [str(n) for n in motion["firing_order"]]
    names = list(motion["pins"])
    if sorted(order) != sorted(names) or sorted(names) != sorted(motion["cylinders"]):
        return ["firing_order, pins and cylinders must name the same cylinders"]
    default = {name: k * cycle / len(order) for k, name in enumerate(order)}
    fires = {name: motion.get("fires_at", default)[name] for name in names}

    for name in names:
        # The piston is at the outer end when its crank pin points along its cylinder.
        off = apart(fires[name] + motion["pins"][name], motion["cylinders"][name], 360)
        if off > 1:
            problems.append(
                f"cylinder {name} fires at {fires[name]:g} with its piston {off:.0f} degrees "
                "from the top: check the firing order against the crank pins"
            )
    for kind, stroke in (("exhaust", 1), ("intake", 2)) if cycle == 720 else ():
        peaks = motion.get(f"{kind}_peak", {})
        if set(peaks) != set(names):
            problems.append(f"{kind}_peak must name every cylinder")
            continue
        for name in names:
            middle = fires[name] + 180 * stroke + 90
            late = apart(peaks[name], middle, cycle)
            if late > 60:
                does = int(((peaks[name] - fires[name]) % cycle) // 180)
                problems.append(
                    f"cylinder {name}: the {kind} valve opens during "
                    f"{('power', 'exhaust', 'intake', 'compression')[does]} "
                    f"(peak at {peaks[name] % cycle:g}, should be near {middle % cycle:g})"
                )
            if apart(peaks[name], fires[name], cycle) < motion.get("open_for", 240) / 2:
                problems.append(f"cylinder {name}: the {kind} valve is open while it fires")
    return problems


def check(sheet: dict) -> list[str]:
    problems = check_sizes(sheet)
    if "motion" in sheet:
        problems += check_motion(sheet["motion"])
    return problems


def main(args: list[str]) -> int:
    if args == ["--example"]:
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    if len(args) != 1:
        print(__doc__)
        return 1
    sheet = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    problems = check(sheet)
    guesses = [s["name"] for s in sheet.get("sizes", []) if "guess" in str(s.get("source", ""))]
    print("\n".join(f"WRONG  {problem}" for problem in problems) or "sizes and motion are right")
    if guesses:
        print(f"Still guesses, tell Mason: {', '.join(guesses)}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
