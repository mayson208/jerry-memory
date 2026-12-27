"""The same small tasks with the brain on and off, in separate Claude runs. Uses allowance.

Usage: python scripts/compare_brain.py OUTPUT_FOLDER [task[:on|off] ...]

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
VAULT = "//c/Users/Rachel/Desktop/JERRY-MEMORY/**"
TOOLS = "Read,Grep,Glob,Skill,WebSearch,WebFetch"


def ask(prompt: str, brain: str, saved: Path) -> dict:
    place = saved.parent / "empty"  # the same for all, or each run pays to fill the cache again
    place.mkdir(parents=True, exist_ok=True)
    command = ["claude", "-p", "--output-format", "json", "--strict-mcp-config", "--tools", TOOLS]
    command += ["--allowedTools", TOOLS]
    if brain == "off":
        command += ["--disallowedTools", f"Skill(jerry-brain),Read({VAULT})"]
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
