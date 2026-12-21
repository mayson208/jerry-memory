"""
memory_loader.py — JERRY-MEMORY Context Loader
Reads all markdown files from the JERRY-MEMORY vault and prints a clean
context block. Run this at the start of any Claude Code session to restore full context.

Usage:
    python memory_loader.py
"""

import os
from pathlib import Path
from datetime import datetime

VAULT_PATH = Path(__file__).resolve().parent

FILES = [
    ("05-Preferences/Claude-Rules.md", "PREFERENCES & CLAUDE RULES"),
    ("05-Preferences/Tech-Stack.md",   "TECH STACK"),
    ("01-Projects/JERRY.md",           "PROJECT: JERRY AI ASSISTANT"),
    ("01-Projects/YouTube-AI-Studio.md", "PROJECT: YOUTUBE AI STUDIO"),
    ("04-Ideas/_INDEX.md",             "IDEAS & FUTURE PLANS"),
    ("06-Sessions/_INDEX.md",          "SESSION LOG INDEX"),
]

DIVIDER = "=" * 70


def load_file(filename: str) -> str:
    path = VAULT_PATH / filename
    if path.exists():
        return path.read_text(encoding="utf-8").strip()
    return f"(file not found: {filename})"


def main():
    print(DIVIDER)
    print("  JERRY-MEMORY — Claude Code Context Restore")
    print(f"  Loaded: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(DIVIDER)

    for filename, title in FILES:
        print(f"\n{'─' * 70}")
        print(f"  {title}")
        print(f"{'─' * 70}")
        content = load_file(filename)
        # Print first 80 lines to keep output manageable
        lines = content.splitlines()
        if len(lines) > 80:
            print("\n".join(lines[:80]))
            print(f"\n... ({len(lines) - 80} more lines — open {filename} for full content)")
        else:
            print(content)

    print(f"\n{DIVIDER}")
    print("  Memory loaded. JERRY is ready.")
    print(DIVIDER)


if __name__ == "__main__":
    main()
