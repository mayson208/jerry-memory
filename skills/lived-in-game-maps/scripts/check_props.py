"""Checks a list of props before they are built: does each belong, and does it leave room to play?

Usage: python check_props.py sheet.json     exits 1 if something is wrong
       python check_props.py --example      prints a sheet to fill in

Standard library only. Meters and degrees. "at" is x, y, z with y up, at the prop's lowest point.
"""

import json
import math
import sys
from pathlib import Path

EXAMPLE = {  # the vending corner of the Tokyo map, as it stands in the game
    "keep_clear": [0.3, 2.7],  # heights where walls and streets stay clean for the fight
    "may_stick_out": 0.1,
    "props": [
        {
            "name": "vending machine",
            "group": "big",
            "cause": "the shop owner sells drinks at night",
            "at": [1.32, 0.07, 0.39],
            "yaw": 0,
            "size": [1.16, 1.83, 0.78],
            "real": [1.16, 1.83, 0.78],
            "sticks_out": 0,  # it stands in a recess; "cover": true would allow it in the open
        },
        {
            "name": "recycling bin",
            "group": "medium",
            "cause": "people finish their drink here",
            "at": [2.78, 0, 0.3],
            "size": [0.4, 0.93, 0.37],
            "sticks_out": 0,
        },
        *(
            {
                "name": "bottle crate",
                "group": "medium",
                "cause": "empties waiting for the brewery's truck",
                "at": [3.34, up, 0.29],
                "yaw": yaw,
                "size": [0.54, 0.29, 0.38],
                "sticks_out": 0,
            }
            for up, yaw in ((0, 2), (0.3, -4))
        ),
        {
            "name": "gas meter",
            "group": "medium",
            "cause": "the shop's kitchen",
            "at": [3.38, 1.18, 0.46],
            "size": [0.28, 0.38, 0.2],
            "sticks_out": 0,
        },
        *(
            {"name": name, "group": "small", "cause": why, "at": at, "yaw": yaw}
            for name, why, at, yaw in (
                ("can", "left on the bin", [2.67, 0.93, 0.25], 0),
                ("can", "left on the bin", [2.76, 0.93, 0.22], 130),
                ("can", "missed the bin", [2.18, 0, -0.3], 40),
                ("umbrella", "forgotten after rain", [3.02, 0, 0.5], 0),
                ("curfew notice", "the city glued it there", [2.26, 1.35, 0], 0),
            )
        ),
    ],
    # An end may also be a place in the building.
    "lines": [{"name": "gas pipe", "from": "street main", "to": "gas meter"}],
    "places": ["street main"],
    "marks": [{"name": "drip stain", "under": "gas meter"}],
    "lights": [{"name": "machine glow", "fixture": "vending machine"}],
}
AMOUNTS = {"big": (1, 1), "medium": (2, 4), "small": (5, 10)}


def check(sheet: dict) -> list[str]:
    problems = []
    props = sheet.get("props", [])
    low, high = sheet.get("keep_clear", EXAMPLE["keep_clear"])
    most = sheet.get("may_stick_out", EXAMPLE["may_stick_out"])
    known = {prop["name"] for prop in props} | set(sheet.get("places", []))

    for prop in props:
        name, size = prop["name"], prop.get("size")
        if len(prop.get("cause", "").split()) < 2:
            problems.append(f"{name}: no cause. Say who or what put it there, or drop it")
        for axis, made, real in zip(
            ("wide", "high", "deep"), size or (), prop.get("real", ()), strict=False
        ):
            if abs(made - real) > 0.05 * real:
                problems.append(f"{name}: {made:g} m {axis}, a real one is {real:g}")
        bottom = prop["at"][1]
        top = bottom + (size[1] if size else 0)
        out = prop.get("sticks_out", size[2] if size else 0)
        if top > low and bottom < high and out > most and not prop.get("cover"):
            problems.append(
                f"{name}: sticks out {out:g} m between {low:g} and {high:g} m high. "
                "Move it, sink it in, or make it real cover"
            )

    for i, one in enumerate(props):
        for two in props[i + 1 :]:
            near = math.dist(one["at"], two["at"]) < 1.5
            turned = abs((one.get("yaw", 0) - two.get("yaw", 0) + 180) % 360 - 180)
            if one["name"] == two["name"] and near and turned < 5:
                problems.append(f"{one['name']}: two side by side at the same angle")

    for group, (least, limit) in AMOUNTS.items():
        count = sum(prop.get("group") == group for prop in props)
        if not least <= count <= limit:
            problems.append(f"{count} {group} props in this spot: {least} to {limit} reads best")

    for line in sheet.get("lines", []):
        for end in ("from", "to"):
            if line.get(end) not in known:
                problems.append(f"{line['name']}: its '{end}' end is loose ({line.get(end)})")
    for mark in sheet.get("marks", []):
        if mark.get("under") not in known:
            problems.append(f"{mark['name']}: a stain with nothing above it")
    for light in sheet.get("lights", []):
        if light.get("fixture") not in known:
            problems.append(f"{light['name']}: light with no lamp to see")
    return problems


def main(args: list[str]) -> int:
    if args == ["--example"]:
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    if len(args) != 1:
        print(__doc__)
        return 1
    problems = check(json.loads(Path(args[0]).read_text(encoding="utf-8")))
    print("\n".join(f"WRONG  {problem}" for problem in problems) or "every prop belongs")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
