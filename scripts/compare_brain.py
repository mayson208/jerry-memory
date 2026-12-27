"""The same small tasks with the brain on and off, in separate Claude runs. Uses allowance.

Usage: python scripts/compare_brain.py OUTPUT_FOLDER [task[:on|off] ...]
       python scripts/compare_brain.py OUTPUT_FOLDER skills       each skill, read and not read

The runs share one empty folder and may only look things up, not change files. "Off" silences the
hooks and closes the skill and the vault. Answers and token counts are saved in OUTPUT_FOLDER.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

END = " Look it up if you are not sure. Answer in at most 150 words."
CLOSED = " JERRY's memory cannot be reached today."  # so that no time is lost on trying
TASKS = {
    "engine": "I am modeling the Toyota GR86 engine in Blender. Give me the bore, the stroke, the "
    "distance between cylinder centers, the firing order, how the crank pins sit, and how "
    "long the engine is.",
    "alley": "I am lighting a narrow Tokyo back street at night for a game map. Which light "
    "fixtures should I use, how high do they hang, how far apart are the street lamps, "
    "and what color is each light?",
    "window": "I have a three.js page and I want it to be its own window on Windows 11, not a "
    "browser tab. Which way should I do it, what does it add in size, and what goes "
    "wrong?",
    "bounce": "In my movement shooter a wall bounce kills the player's momentum. I want a well- "
    "timed one to keep all of it. What rule and what starting numbers should I use?",
    "paint": "The metallic car paint in my Blender render looks like grains of sand. How do I make "
    "it less sparkly and glossier? Give me the shader values.",
}
SKILL_TASKS = {
    "realistic-mechanical-models": "I want to model the Honda S2000 engine (F20C) in Blender with "
    "moving parts. Give me the plan, and every number I need before I start.",
    "lived-in-game-maps": "Dress the back door of the red bar in my Tokyo back street map, for a "
    "fast 1v1 with wall running. Which props go where, why, and what light?",
    "movement-that-feels-good": "Add a new move to my movement shooter: jump right after a dash "
    "down lands and you bounce back up. Give me the rule, the numbers and the tests.",
}
VAULT = "//c/Users/Rachel/Desktop/JERRY-MEMORY/**"
TOOLS = "Read,Grep,Glob,Skill,WebSearch,WebFetch"


def ask(prompt: str, brain: str, saved: Path, closed: str = "") -> dict:
    place = saved.parent / "empty"  # the same for all, or each run pays to fill the cache again
    place.mkdir(parents=True, exist_ok=True)
    command = ["claude", "-p", "--output-format", "json", "--strict-mcp-config", "--tools", TOOLS]
    command += ["--allowedTools", TOOLS]
    if brain == "off":
        closed = f"Skill(jerry-brain),Read({VAULT})"
    if closed:
        command += ["--disallowedTools", closed]
    out = subprocess.run(
        command,
        input=prompt,
        cwd=place,
        env={**os.environ, "JERRY_BRAIN": brain},
        capture_output=True,
        encoding="utf-8",
        shell=os.name == "nt",
        check=True,
    )
    saved.write_text(out.stdout, encoding="utf-8")
    return json.loads(out.stdout)


def main() -> None:
    folder = Path(sys.argv[1])
    ask("Say hello.", "on", folder / "warm-up.json")  # or the first task pays for filling the cache
    print(
        f"{'task':8} {'brain':5} {'turns':>5} {'fresh':>7} "
        f"{'written':>8} {'cached':>8} {'out':>6} {'cost':>7}"
    )
    if sys.argv[2:] == ["skills"]:
        for name, prompt in SKILL_TASKS.items():
            page = Path(__file__).resolve().parent.parent / "skills" / name / "SKILL.md"
            first = {"with": f" First read {page.as_posix()} and follow it.", "without": ""}
            for way, more in first.items():
                closed = f"Skill({name}),Read({VAULT[:-2]}skills/**)" if way == "without" else ""
                end = END.replace("150", "250")
                said = ask(prompt + more + end, "on", folder / f"{name}-{way}.json", closed)
                print(f"{name:28} {way:8} {said['num_turns']:3} {said['total_cost_usd']:.3f}")
        return
    for wanted in sys.argv[2:] or TASKS:
        task, _, only = wanted.partition(":")
        for brain in (only,) if only else ("on", "off"):
            prompt = TASKS[task] + END + (CLOSED if brain == "off" else "")
            said = ask(prompt, brain, folder / f"{task}-{brain}.json")
            use = said["usage"]
            print(
                f"{task:8} {brain:5} {said['num_turns']:5} {use['input_tokens']:7} "
                f"{use['cache_creation_input_tokens']:8} {use['cache_read_input_tokens']:8} "
                f"{use['output_tokens']:6} {said['total_cost_usd']:7.3f}",
                flush=True,
            )


if __name__ == "__main__":
    main()
