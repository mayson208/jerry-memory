"""The single verify command: ruff, mypy, pytest. Installs nothing.

Usage: python scripts/verify.py

Runs every check that is installed, even after one fails, and exits 0 only if all of them ran and
passed.
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKS = {
    "ruff": ["check", "."],
    "mypy": ["src"],
    "pytest": ["-q"],
}


def main() -> int:
    problems = []
    for tool, args in CHECKS.items():
        if importlib.util.find_spec(tool) is None:
            print(f"== {tool}: NOT INSTALLED", flush=True)
            problems.append(f"{tool} is not installed (pip install -e .[dev])")
            continue
        print(f"== {tool} {' '.join(args)}", flush=True)
        if subprocess.run([sys.executable, "-m", tool, *args], cwd=ROOT, check=False).returncode:
            problems.append(f"{tool} failed")
    print("verify: " + ("; ".join(problems) if problems else "all checks passed"))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
