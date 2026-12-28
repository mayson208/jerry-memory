from __future__ import annotations

import copy
import importlib.util
import zipfile
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "roblox-sao-mmo"


def _load_script(name: str) -> ModuleType:
    path = SKILL_DIR / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _cube_obj(
    sx: float, sy: float, sz: float, *, open_top: bool = False, ngon: bool = False
) -> str:
    hx, hy, hz = sx / 2, sy / 2, sz / 2
    verts = [
        (-hx, -hy, -hz),
        (hx, -hy, -hz),
        (hx, hy, -hz),
        (-hx, hy, -hz),
        (-hx, -hy, hz),
        (hx, -hy, hz),
        (hx, hy, hz),
        (-hx, hy, hz),
    ]
    lines = [f"v {x:.4f} {y:.4f} {z:.4f}" for x, y, z in verts]
    lines += ["vt 0.1 0.1", "vt 0.9 0.1", "vt 0.9 0.9", "vt 0.1 0.9"]
    faces = [
        "f 1/1 4/4 3/3 2/2",
        "f 5/1 6/2 7/3 8/4",
        "f 1/1 2/2 6/3 5/4",
        "f 2/1 3/2 7/3 6/4",
        "f 4/1 1/2 5/3 8/4",
    ]
    if not open_top:
        faces.append("f 3/1 4/2 8/3 7/4")
    if ngon:
        lines.append(f"v 0.0 {hy:.4f} 0.0")
        faces[-1] = "f 3/1 9/2 4/2 8/3 7/4"
    return "\n".join(lines + faces) + "\n"


def test_skill_maker_accepts_roblox_sao_mmo() -> None:
    import scripts.skill_maker as sm

    assert sm.check(SKILL_DIR, ROOT) == []


def test_example_spec_passes() -> None:
    checker = _load_script("check_mmo_spec")
    assert checker.check_spec(copy.deepcopy(checker.EXAMPLE)) == []


def test_spec_catches_sao_mmo_traps() -> None:
    checker = _load_script("check_mmo_spec")
    bad = copy.deepcopy(checker.EXAMPLE)
    bad["classes"][0]["solo_dps_ratio"] = 0.40
    bad["hud"]["active_skill_slots"] = 10
    bad["weapons"][0]["active_joint"] = "WeldConstraint"
    bad["weapons"][0]["massless"] = False
    bad["weapons"][0]["hitbox_mode"] = ".Touched"
    bad["armor_sets"][0]["pieces"][0]["mode"] = "wrap_layer"
    bad["map"]["floors_in_place"] = 5
    bad["map"]["foliage_can_query"] = True
    bad["quests"].append({"name": "Kill 20 Boars", "kind": "bandit_beater"})
    bad["netcode_and_economy"]["unreliable_remote_max_bytes"] = 1400
    bad["netcode_and_economy"]["sells_combat_power"] = True

    problems = "\n".join(checker.check_spec(bad))
    for expected in (
        "under 75% of top class",
        "active_skill_slots=10",
        "Motor6D",
        "massless must be true",
        "hitbox_mode='.Touched'",
        "wrap_layer",
        "floors_in_place must be 1",
        "foliage_can_query must be false",
        "bandit-beater",
        "1000-byte",
        "selling combat power",
    ):
        assert expected in problems, f"missing expected failure '{expected}' in:\n{problems}"


def test_obj_checker_validates_scale_watertight_and_ngons(tmp_path: Path) -> None:
    checker = _load_script("check_mmo_spec")

    good_sword = tmp_path / "good_sword.obj"
    good_sword.write_text(_cube_obj(0.08, 4.2, 0.35), encoding="utf-8")
    probs, stats = checker.check_obj(good_sword, "weapon_1h")
    assert probs == []
    assert stats["triangles"] == 12

    bad_sword = tmp_path / "bad_sword.obj"
    bad_sword.write_text(_cube_obj(0.01, 45.0, 0.4, open_top=True, ngon=True), encoding="utf-8")
    probs_bad, _ = checker.check_obj(bad_sword, "weapon_1h")
    joined = "\n".join(probs_bad)
    assert "N-gon" in joined
    assert "open boundary edge" in joined
    assert "blade has no volume" in joined
    assert "export scale" in joined


def test_buddy_packager_builds_self_contained_zip(tmp_path: Path) -> None:
    packager = _load_script("package_buddy")
    zip_path = packager.build_package(tmp_path)
    assert zip_path.is_file()

    with zipfile.ZipFile(zip_path) as zf:
        names = set(zf.namelist())
        assert "INSTALL-FOR-BUDDY.md" in names
        assert "roblox-sao-mmo/SKILL.md" in names
        assert "roblox-sao-mmo/scripts/check_mmo_spec.py" in names
        assert "roblox-sao-mmo/references/sao_floor1_example.json" in names
        for note in packager.BUNDLED_NOTES:
            assert f"roblox-sao-mmo/references/{note}" in names
        for member in names:
            content = zf.read(member).decode("utf-8")
            assert "Users/Rachel" not in content
            assert "JERRY-MEMORY" not in content
