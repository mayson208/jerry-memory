"""Packages `roblox-sao-mmo` and its 4 Roblox research notes into a standalone zip for a teammate.

Rewrites vault-specific paths into relative `./references/` and `./scripts/` paths so the bundle
works out of the box on another developer's computer with zero access to Mason's vault.

Usage:
  python package_buddy.py [--out-dir PATH]
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
VAULT_ROOT = SKILL_DIR.parent.parent
DEFAULT_OUT = VAULT_ROOT / "build"

BUNDLED_NOTES = (
    "Roblox-SAO-MMO-Stats-Classes-and-Systems.md",
    "Roblox-Weapon-and-Armor-3D-Modeling.md",
    "Roblox-MMO-Map-Creation-and-Streaming.md",
    "Roblox-Design-Prompting.md",
)

WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|([^\]]+))?\]\]")

INSTALL_GUIDE = """# Roblox SAO 3-Class MMO Skill - Teammate Install Guide

This folder is 100% self-contained. It needs zero external files from Mason's PC.

## 1. Where to drop the `roblox-sao-mmo` folder
Copy the `roblox-sao-mmo/` folder into whichever AI coding agent you use:

- **Claude Code (all projects):** `~/.claude/skills/roblox-sao-mmo/`
  (On Windows: `%USERPROFILE%\\.claude\\skills\\roblox-sao-mmo\\`)
- **Codex CLI / App (all projects):** `~/.codex/skills/roblox-sao-mmo/`
  (On Windows: `%USERPROFILE%\\.codex\\skills\\roblox-sao-mmo\\`)
- **Inside your Roblox repo only (shared via Git):** `<your-repo>/.claude/skills/roblox-sao-mmo/`

## 2. What is inside `roblox-sao-mmo/`
- `SKILL.md` - Step-by-step workflow, hard budgets and common Roblox MMO traps.
- `scripts/check_mmo_spec.py` - Zero-dependency Python validator (Python 3.10+) that checks:
  - 3-class SAO solo DPS balance (`>= 75%` floor), parry windows and `Switch` synergy
  - Weapon & armor 3D specs + exported Blender `.obj` meshes (triangles, N-gons, `0.28 m` stud
    scale, blade spine thickness, UV `0..1` bounds, watertight open edges) before Studio import
  - Multi-Place floor caps, `StreamingEnabled`, `Atomic` NPCs, `CollisionFidelity` & `CanQuery`
  - Server-authoritative `Blockcast` hitboxes, `< 1000 B` `UnreliableRemoteEvent`, `UpdateAsync`
- `references/` - Deep research notes + `sao_floor1_example.json` starter spec:
  - `Roblox-SAO-MMO-Stats-Classes-and-Systems.md`
  - `Roblox-Weapon-and-Armor-3D-Modeling.md`
  - `Roblox-MMO-Map-Creation-and-Streaming.md`
  - `Roblox-Design-Prompting.md`

## 3. Quick test commands
```bash
python roblox-sao-mmo/scripts/check_mmo_spec.py roblox-sao-mmo/references/sao_floor1_example.json
python roblox-sao-mmo/scripts/check_mmo_spec.py --obj my_sword.obj --kind weapon_1h
```
"""


def clean_wikilinks(markdown: str) -> str:
    """Converts vault [[Note]] links into portable relative links or plain titles."""
    bundled_stems = {name.removesuffix(".md"): name for name in BUNDLED_NOTES}

    def repl(match: re.Match[str]) -> str:
        target = match.group(1).strip().split("/")[-1].removesuffix(".md")
        label = (match.group(2) or target.replace("-", " ")).strip()
        if target in bundled_stems:
            return f"[{label}](./{bundled_stems[target]})"
        return f"*{label}*"

    return WIKILINK_RE.sub(repl, markdown)


def make_portable_skill_md(raw_skill: str) -> str:
    text = raw_skill.replace(
        '"C:/Users/Rachel/Desktop/JERRY-MEMORY/skills/roblox-sao-mmo/scripts/check_mmo_spec.py"',
        '"./scripts/check_mmo_spec.py"',
    )
    text = text.replace("`02-Research/", "`./references/")
    text = text.replace(
        "Export a self-contained `.zip` of this skill (with bundled reference notes and zero "
        "local PC paths) for a teammate anytime with `scripts/package_buddy.py`. ",
        "",
    )
    text = text.replace(
        "All in `C:/Users/Rachel/Desktop/JERRY-MEMORY/`.",
        "Bundled in `./references/` inside this skill folder.",
    )
    return text


def build_package(out_dir: Path = DEFAULT_OUT) -> Path:
    staging = out_dir / "roblox-sao-mmo-buddy-kit"
    skill_out = staging / "roblox-sao-mmo"
    refs_out = skill_out / "references"
    scripts_out = skill_out / "scripts"

    if staging.exists():
        shutil.rmtree(staging)
    refs_out.mkdir(parents=True, exist_ok=True)
    scripts_out.mkdir(parents=True, exist_ok=True)

    raw_skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    portable_skill = make_portable_skill_md(raw_skill)
    (skill_out / "SKILL.md").write_text(portable_skill, encoding="utf-8")

    shutil.copy2(SKILL_DIR / "scripts" / "check_mmo_spec.py", scripts_out / "check_mmo_spec.py")

    for note_name in BUNDLED_NOTES:
        src = VAULT_ROOT / "02-Research" / note_name
        cleaned = clean_wikilinks(src.read_text(encoding="utf-8"))
        (refs_out / note_name).write_text(cleaned, encoding="utf-8")

    # Bundle a ready-to-run example spec JSON alongside the references.
    sys.path.insert(0, str(SKILL_DIR / "scripts"))
    import check_mmo_spec  # type: ignore[import-not-found]

    (refs_out / "sao_floor1_example.json").write_text(
        json.dumps(check_mmo_spec.EXAMPLE, indent=2) + "\n",
        encoding="utf-8",
    )
    (staging / "INSTALL-FOR-BUDDY.md").write_text(INSTALL_GUIDE, encoding="utf-8")

    # Guardrail: verify zero local machine paths leaked into any packaged file.
    for packaged in staging.rglob("*"):
        if packaged.is_file():
            body = packaged.read_text(encoding="utf-8")
            if "Users/Rachel" in body or "Users\\Rachel" in body or "JERRY-MEMORY" in body:
                raise RuntimeError(f"Local PC path leaked into {packaged}")

    zip_path = out_dir / "roblox-sao-mmo-buddy-kit.zip"
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(staging.rglob("*")):
            if file_path.is_file():
                zf.write(file_path, file_path.relative_to(staging).as_posix())
    return zip_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args(argv)
    zip_path = build_package(args.out_dir)
    print(f"Packaged portable buddy skill kit: {zip_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
