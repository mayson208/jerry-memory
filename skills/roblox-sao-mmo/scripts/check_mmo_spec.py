"""Checks a 3-class Roblox SAO MMO spec JSON or exported Blender .obj mesh before Studio import.

Usage:
  python check_mmo_spec.py spec.json
  python check_mmo_spec.py --example
  python check_mmo_spec.py --obj sword.obj --kind weapon_1h

Standard library only. Studs use Roblox standard scale (1 stud = 0.28 m).
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

STUD_METERS = 0.28
ENGINE_MESH_TRI_CAP = 20_000
LAYERED_TRI_CAP = 4_000
UNRELIABLE_REMOTE_BYTE_CAP = 1_000

OBJ_TRI_BUDGETS: dict[str, int] = {
    "weapon_1h": 2_000,
    "weapon_2h": 3_500,
    "armor_plate": 1_200,
    "coat": 3_200,
    "prop": 3_500,
    "boss": 14_000,
}

PLACE_PLAYER_CAPS: dict[str, int] = {
    "hub": 40,
    "floor": 30,
    "boss_dungeon": 6,
}

RIGID_ARMOR_SLOTS = {"helmet", "chestplate", "pauldron", "bracer", "tasset", "greave", "scabbard"}
SKINNED_ARMOR_SLOTS = {"coat", "cape", "cloak", "trenchcoat"}
REQUIRED_WEAPON_ATTACHMENTS = {"GripAttachment", "TrailBase", "TrailTip", "HitboxCenter"}

EXAMPLE: dict[str, Any] = {
    "project": "Aincrad Floor 1 Milestone",
    "hud": {
        "active_skill_slots": 4,
        "has_switch_button": True,
        "panels_closable": True,
        "uses_preferred_input": True,
    },
    "classes": [
        {
            "name": "Vanguard",
            "weapon_style": "Heavy Bastard Sword",
            "role": "frontline_posture_breaker",
            "solo_dps_ratio": 0.88,
            "hp_ratio": 1.30,
            "threat_multiplier": 2.5,
            "stagger_multiplier": 1.6,
            "parry_window_ms": 220,
            "switch_bonus": "Exposes target for +25% party stagger/damage for 2.0s after parry",
        },
        {
            "name": "Duelist",
            "weapon_style": "1H Straight Sword / Rapier",
            "role": "burst_switch_finisher",
            "solo_dps_ratio": 1.15,
            "hp_ratio": 1.00,
            "threat_multiplier": 1.0,
            "stagger_multiplier": 1.0,
            "parry_window_ms": 180,
            "dash_iframes_ms": 200,
            "switch_bonus": "+30% execution damage on Staggered or Switch-tagged targets",
        },
        {
            "name": "Striker",
            "weapon_style": "Mid-Range Spear / Scythe",
            "role": "control_and_hit_sustain",
            "solo_dps_ratio": 0.95,
            "hp_ratio": 0.95,
            "threat_multiplier": 0.9,
            "stagger_multiplier": 1.2,
            "parry_window_ms": 190,
            "reach_studs": 20.0,
            "switch_bonus": "18-stud pull + 10% max HP party barrier on combo finisher hit",
        },
    ],
    "weapons": [
        {
            "name": "Anneal Blade",
            "slot": "weapon_1h",
            "triangles": 1450,
            "blade_thickness_studs": 0.06,
            "texture_size": 512,
            "active_joint": "Motor6D",
            "sheath_joint": "RigidConstraint",
            "massless": True,
            "can_collide": False,
            "can_query": False,
            "can_touch": False,
            "watertight": True,
            "transforms_frozen": True,
            "attachments": ["GripAttachment", "TrailBase", "TrailTip", "HitboxCenter"],
            "hitbox_mode": "server_blockcast",
        }
    ],
    "armor_sets": [
        {
            "name": "Floor 1 Midnight Coat Set",
            "pieces": [
                {
                    "name": "Iron Pauldrons",
                    "slot": "pauldron",
                    "mode": "rigid_r15_attachment",
                    "triangles": 780,
                    "texture_size": 512,
                    "massless": True,
                    "can_collide": False,
                    "can_query": False,
                    "can_touch": False,
                },
                {
                    "name": "Light Breastplate",
                    "slot": "chestplate",
                    "mode": "rigid_r15_attachment",
                    "triangles": 920,
                    "texture_size": 512,
                    "massless": True,
                    "can_collide": False,
                    "can_query": False,
                    "can_touch": False,
                },
                {
                    "name": "Blackwyrm Trenchcoat",
                    "slot": "coat",
                    "mode": "r15_skinned",
                    "triangles": 2400,
                    "texture_size": 1024,
                    "max_bone_influences": 4,
                    "root_bone_weight": 0.0,
                    "transforms_frozen": True,
                    "massless": True,
                    "can_collide": False,
                    "can_query": False,
                    "can_touch": False,
                },
            ],
        }
    ],
    "map": {
        "place_tier": "floor",
        "floors_in_place": 1,
        "max_players": 24,
        "boss_uses_reserve_server": True,
        "footprint_studs": [2400, 2400],
        "streaming_enabled": True,
        "streaming_min_radius": 96,
        "streaming_target_radius": 640,
        "npc_streaming_mode": "Atomic",
        "uses_csg_unions_for_kits": False,
        "foliage_collision_fidelity": "Box",
        "foliage_can_collide": False,
        "foliage_can_query": False,
        "foliage_can_touch": False,
        "foliage_cast_shadow": False,
        "shadow_lights_in_view": 8,
        "town_service_loop_studs": 160,
        "mob_camp_spacing_studs": 85,
        "mob_leash_studs": 90,
        "boss_ceiling_studs": 42,
        "enemy_telegraph_ms": 520,
        "border_style": "atmosphere_haze_and_aincrad_rim",
    },
    "quests": [
        {
            "name": "Shatter the Labyrinth Watchtower Seal",
            "kind": "milestone",
            "objective": "Break 2 rune pylons and parry the Cobalt Sentinel to drop the boss key",
        }
    ],
    "netcode_and_economy": {
        "combat_authority": "server_blockcast_with_ping_rewind",
        "max_ping_rewind_ms": 200,
        "unreliable_remote_max_bytes": 48,
        "datastore_write_method": "UpdateAsync",
        "monetization_grant_hook": "ProcessReceipt",
        "sells_combat_power": False,
        "two_phase_locked_trading": True,
        "currency_sinks": ["blacksmith_enhancement", "teleport_gate_fee", "repair_kit"],
    },
}


def check_classes(spec: dict[str, Any]) -> list[str]:
    problems: list[str] = []
    classes = spec.get("classes", [])
    if len(classes) != 3:
        problems.append(f"classes: expected 3 SAO classes, found {len(classes)}")
        return problems

    dps_values: list[float] = []
    roles: set[str] = set()
    for cls in classes:
        name = cls.get("name", "<unnamed class>")
        dps = float(cls.get("solo_dps_ratio", 0))
        dps_values.append(dps)
        role = str(cls.get("role", "")).strip()
        if not role:
            problems.append(f"class '{name}': missing distinct party role")
        roles.add(role)
        parry = int(cls.get("parry_window_ms", 0))
        if not (130 <= parry <= 280):
            problems.append(f"class '{name}': parry_window_ms={parry} outside 130-280 ms")
        if len(str(cls.get("switch_bonus", "")).split()) < 4:
            problems.append(f"class '{name}': define a concrete SAO Switch synergy bonus")

    if len(roles) < 3:
        problems.append("classes: all 3 classes must have distinct Switch/party roles")
    top_dps = max(dps_values) if dps_values else 0.0
    for cls, dps in zip(classes, dps_values, strict=True):
        if top_dps <= 0 or dps < 0.75 * top_dps:
            name = cls.get("name", "<unnamed>")
            problems.append(
                f"class '{name}': solo_dps_ratio={dps:.2f} is under 75% of top class "
                f"({top_dps:.2f}); weak solo classes cause early Roblox churn"
            )

    hud = spec.get("hud", {})
    slots = int(hud.get("active_skill_slots", 0))
    if not (2 <= slots <= 5):
        problems.append(
            f"hud: active_skill_slots={slots}; keep 2-5 skill buttons (+ Switch) for 80% mobile"
        )
    if not hud.get("has_switch_button"):
        problems.append("hud: missing SAO Switch action button")
    if not hud.get("panels_closable"):
        problems.append("hud: every MMO menu/panel must be compact and closable")
    if not hud.get("uses_preferred_input"):
        problems.append("hud: must read UserInputService.PreferredInput for mobile/PC/gamepad")
    return problems


def check_weapons(spec: dict[str, Any]) -> list[str]:
    problems: list[str] = []
    for weapon in spec.get("weapons", []):
        name = weapon.get("name", "<unnamed weapon>")
        slot = str(weapon.get("slot", "weapon_1h"))
        budget = OBJ_TRI_BUDGETS.get(slot, 3_500)
        tris = int(weapon.get("triangles", 0))
        if tris <= 0 or tris > ENGINE_MESH_TRI_CAP:
            problems.append(f"weapon '{name}': triangles={tris} invalid or > 20,000 Studio cap")
        elif tris > budget:
            problems.append(
                f"weapon '{name}': triangles={tris} exceeds MMO {slot} budget ({budget})"
            )
        spine = float(weapon.get("blade_thickness_studs", 0))
        if spine < 0.04:
            problems.append(
                f"weapon '{name}': blade_thickness_studs={spine} < 0.04 (zero-thickness look)"
            )
        tex = int(weapon.get("texture_size", 0))
        if tex not in {256, 512, 1024}:
            problems.append(f"weapon '{name}': texture_size={tex}; use 256, 512 or 1024")
        if weapon.get("active_joint") != "Motor6D":
            problems.append(
                f"weapon '{name}': active_joint must be 'Motor6D' (WeldConstraint blocks spins)"
            )
        if not weapon.get("massless"):
            problems.append(f"weapon '{name}': massless must be true (1 RMU = 21.952 kg torque)")
        for flag in ("can_collide", "can_query", "can_touch"):
            if weapon.get(flag) is not False:
                problems.append(f"weapon '{name}': {flag} must be false")
        if not weapon.get("watertight") or not weapon.get("transforms_frozen"):
            problems.append(f"weapon '{name}': mesh must be watertight with frozen transforms")
        missing = REQUIRED_WEAPON_ATTACHMENTS - set(weapon.get("attachments", []))
        if missing:
            problems.append(f"weapon '{name}': missing attachments {sorted(missing)}")
        hitbox = str(weapon.get("hitbox_mode", ""))
        if hitbox in {"touched", ".Touched", "client_trusted"} or "server" not in hitbox:
            problems.append(
                f"weapon '{name}': hitbox_mode='{hitbox}' unsafe; use server_blockcast/box query"
            )
    return problems


def check_armor(spec: dict[str, Any]) -> list[str]:
    problems: list[str] = []
    for armor in spec.get("armor_sets", []):
        set_name = armor.get("name", "<unnamed set>")
        total_tris = 0
        skinned_count = 0
        for piece in armor.get("pieces", []):
            pname = f"{set_name}/{piece.get('name', '<piece>')}"
            slot = str(piece.get("slot", "")).lower()
            mode = str(piece.get("mode", ""))
            tris = int(piece.get("triangles", 0))
            total_tris += tris

            if slot in RIGID_ARMOR_SLOTS:
                if mode == "wrap_layer":
                    problems.append(
                        f"armor '{pname}': hard plate '{slot}' uses wrap_layer; "
                        "use rigid_r15_attachment so metal plates do not stretch"
                    )
                if tris > OBJ_TRI_BUDGETS["armor_plate"]:
                    problems.append(
                        f"armor '{pname}': triangles={tris} > {OBJ_TRI_BUDGETS['armor_plate']}"
                    )
            elif slot in SKINNED_ARMOR_SLOTS:
                skinned_count += 1
                if tris > OBJ_TRI_BUDGETS["coat"] or tris > LAYERED_TRI_CAP:
                    problems.append(
                        f"armor '{pname}': triangles={tris} exceeds coat budget "
                        f"({OBJ_TRI_BUDGETS['coat']}, hard layered cap {LAYERED_TRI_CAP})"
                    )
                if int(piece.get("max_bone_influences", 99)) > 4:
                    problems.append(f"armor '{pname}': max_bone_influences > 4 Roblox rig limit")
                if float(piece.get("root_bone_weight", 0.0)) != 0.0:
                    problems.append(f"armor '{pname}': root_bone_weight must be 0.0")
                if not piece.get("transforms_frozen"):
                    problems.append(f"armor '{pname}': skinned rig needs transforms_frozen=true")

            if not piece.get("massless"):
                problems.append(f"armor '{pname}': massless must be true")
            for flag in ("can_collide", "can_query", "can_touch"):
                if piece.get(flag) is not False:
                    problems.append(f"armor '{pname}': {flag} must be false")
            if int(piece.get("texture_size", 0)) not in {256, 512, 1024}:
                problems.append(f"armor '{pname}': texture_size must be 256, 512 or 1024")

        if total_tris > 6_000:
            problems.append(
                f"armor set '{set_name}': total triangles={total_tris} > 6,000 set budget "
                "(25 players in town would exceed 150k armor triangles)"
            )
        if skinned_count > 1:
            problems.append(
                f"armor set '{set_name}': {skinned_count} skinned garments; cap at 1 outer coat"
            )
    return problems


def check_map_and_systems(spec: dict[str, Any]) -> list[str]:
    problems: list[str] = []
    m = spec.get("map", {})
    tier = str(m.get("place_tier", "floor"))
    if int(m.get("floors_in_place", 0)) != 1:
        problems.append("map: floors_in_place must be 1 (split SAO floors into separate Places)")
    cap = PLACE_PLAYER_CAPS.get(tier, 30)
    players = int(m.get("max_players", 999))
    if players <= 0 or players > cap:
        problems.append(f"map: max_players={players} exceeds '{tier}' cap ({cap})")
    if not m.get("boss_uses_reserve_server"):
        problems.append("map: boss rooms must use TeleportService:ReserveServer instances")
    if not m.get("streaming_enabled"):
        problems.append("map: streaming_enabled must be true")
    target_r = int(m.get("streaming_target_radius", 0))
    if not (384 <= target_r <= 1024):
        problems.append(f"map: streaming_target_radius={target_r} outside 384-1024 studs")
    if m.get("npc_streaming_mode") != "Atomic":
        problems.append("map: npc_streaming_mode must be 'Atomic' so scripts see whole rigs")
    if m.get("uses_csg_unions_for_kits"):
        problems.append("map: replace repeated CSG Unions with instanced MeshPart kits")
    if m.get("foliage_collision_fidelity") != "Box":
        problems.append("map: foliage_collision_fidelity must be 'Box'")
    for flag in (
        "foliage_can_collide",
        "foliage_can_query",
        "foliage_can_touch",
        "foliage_cast_shadow",
    ):
        if m.get(flag) is not False:
            problems.append(f"map: {flag} must be false (saves raycasts and PopperCam snaps)")
    if int(m.get("shadow_lights_in_view", 99)) > 10:
        problems.append("map: shadow_lights_in_view > 10 will tank mobile GPU frame time")
    if float(m.get("town_service_loop_studs", 999)) > 200:
        problems.append("map: town_service_loop_studs > 200 breaks the 30-second town rule")
    if float(m.get("boss_ceiling_studs", 0)) < 35:
        problems.append("map: boss_ceiling_studs < 35 causes camera ceiling collisions")
    if int(m.get("enemy_telegraph_ms", 0)) < 400:
        problems.append("map: enemy_telegraph_ms < 400 leaves too little reaction time on mobile")
    if "low_wall" in str(m.get("border_style", "")).lower():
        problems.append("map: never end the border in a bare low wall; use mist + rim silhouettes")

    for quest in spec.get("quests", []):
        qname = quest.get("name", "<quest>")
        qkind = str(quest.get("kind", "")).lower()
        if qkind in {"bandit_beater", "kill_count"}:
            problems.append(
                f"quest '{qname}': '{qkind}' bandit-beater grind kills retention; "
                "use seal/part-break/bounty/crafting milestones"
            )

    net = spec.get("netcode_and_economy", {})
    if "server" not in str(net.get("combat_authority", "")):
        problems.append("netcode: combat_authority must be server-validated")
    if int(net.get("max_ping_rewind_ms", 999)) > 250:
        problems.append("netcode: max_ping_rewind_ms > 250 allows lag-switch hit exploits")
    ubytes = int(net.get("unreliable_remote_max_bytes", 9999))
    if ubytes > UNRELIABLE_REMOTE_BYTE_CAP:
        problems.append(
            f"netcode: unreliable_remote_max_bytes={ubytes} > 1000-byte Roblox drop limit"
        )
    if net.get("datastore_write_method") != "UpdateAsync":
        problems.append("economy: datastore_write_method must be 'UpdateAsync' (never SetAsync)")
    if net.get("monetization_grant_hook") != "ProcessReceipt":
        problems.append("economy: developer products must grant only inside 'ProcessReceipt'")
    if net.get("sells_combat_power"):
        problems.append("economy: selling combat power destroys SAO boss prestige and D30")
    if not net.get("two_phase_locked_trading"):
        problems.append("economy: trading requires two_phase_locked_trading pre-checked on server")
    if len(net.get("currency_sinks", [])) < 2:
        problems.append("economy: define at least 2 currency_sinks to prevent Col inflation")
    return problems


def check_spec(spec: dict[str, Any]) -> list[str]:
    return (
        check_classes(spec)
        + check_weapons(spec)
        + check_armor(spec)
        + check_map_and_systems(spec)
    )


def check_obj(path: Path, kind: str, units: str = "studs") -> tuple[list[str], dict[str, Any]]:
    """Inspects an exported Wavefront .obj mesh for Roblox triangle, UV, scale and hole traps."""
    if kind not in OBJ_TRI_BUDGETS:
        raise ValueError(f"Unknown --kind '{kind}'. Choose from {sorted(OBJ_TRI_BUDGETS)}")

    verts: list[tuple[float, float, float]] = []
    uvs: list[tuple[float, float]] = []
    tris = 0
    ngons = 0
    edge_counts: Counter[tuple[int, int]] = Counter()

    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        tag = parts[0]
        if tag == "v" and len(parts) >= 4:
            verts.append((float(parts[1]), float(parts[2]), float(parts[3])))
        elif tag == "vt" and len(parts) >= 3:
            uvs.append((float(parts[1]), float(parts[2])))
        elif tag == "f" and len(parts) >= 4:
            corners = [int(tok.split("/")[0]) for tok in parts[1:]]
            resolved = [idx if idx > 0 else len(verts) + 1 + idx for idx in corners]
            n = len(resolved)
            if n > 4:
                ngons += 1
            tris += n - 2
            for i in range(n):
                a, b = resolved[i], resolved[(i + 1) % n]
                if a != b:
                    edge_counts[(min(a, b), max(a, b))] += 1

    problems: list[str] = []
    if not verts or tris == 0:
        return [f"{path.name}: contains no valid geometry"], {"triangles": 0}

    scale = (1.0 / STUD_METERS) if units == "meters" else 1.0
    xs = [v[0] * scale for v in verts]
    ys = [v[1] * scale for v in verts]
    zs = [v[2] * scale for v in verts]
    dims = sorted((max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs)))
    thinnest, middle, longest = dims
    open_edges = sum(1 for count in edge_counts.values() if count == 1)
    uv_outside = sum(1 for u, v in uvs if u < -0.001 or u > 1.001 or v < -0.001 or v > 1.001)

    budget = OBJ_TRI_BUDGETS[kind]
    if tris > ENGINE_MESH_TRI_CAP:
        problems.append(f"{path.name}: {tris} triangles exceeds 20,000 Roblox Studio importer cap")
    elif tris > budget:
        problems.append(f"{path.name}: {tris} triangles exceeds MMO '{kind}' budget ({budget})")
    if ngons:
        problems.append(f"{path.name}: {ngons} N-gon face(s) (>4 sides); use quads/triangles")
    if open_edges and kind != "coat":
        problems.append(
            f"{path.name}: {open_edges} open boundary edge(s); Roblox meshes must be watertight"
        )
    if uv_outside:
        problems.append(
            f"{path.name}: {uv_outside} UV coordinate(s) outside 0..1 SurfaceAppearance range"
        )
    if kind in {"weapon_1h", "weapon_2h"}:
        if thinnest < 0.04:
            problems.append(
                f"{path.name}: thinnest axis is {thinnest:.3f} studs (< 0.04); blade has no volume"
            )
        max_len = 9.0 if kind == "weapon_1h" else 16.0
        if longest > max_len or longest < 1.2:
            problems.append(
                f"{path.name}: length is {longest:.2f} studs (expected 1.2-{max_len}); "
                "check 1 stud = 0.28 m export scale"
            )

    stats = {
        "triangles": tris,
        "budget": budget,
        "ngons": ngons,
        "open_edges": open_edges,
        "size_studs": [round(thinnest, 3), round(middle, 3), round(longest, 3)],
    }
    return problems, stats


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", nargs="?", type=Path, help="Path to MMO spec JSON file")
    parser.add_argument("--example", action="store_true", help="Print an example SAO MMO spec JSON")
    parser.add_argument("--obj", type=Path, help="Inspect an exported Wavefront .obj mesh")
    parser.add_argument(
        "--kind",
        choices=sorted(OBJ_TRI_BUDGETS),
        default="weapon_1h",
        help="Asset category when checking --obj",
    )
    parser.add_argument(
        "--units",
        choices=["studs", "meters"],
        default="studs",
        help="Units used in the .obj file (1 stud = 0.28 m)",
    )
    args = parser.parse_args(argv)

    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return 0

    if args.obj:
        problems, stats = check_obj(args.obj, args.kind, args.units)
        for p in problems:
            print(f"FAIL: {p}")
        status = "FAILED" if problems else "PASSED"
        print(
            f"RESULT: {status} ({args.obj.name} [{args.kind}]: "
            f"{stats.get('triangles', 0)}/{stats.get('budget', 0)} tris, "
            f"size={stats.get('size_studs')} studs, {len(problems)} problem(s))"
        )
        return 1 if problems else 0

    if not args.spec:
        parser.print_help()
        return 1

    spec = json.loads(args.spec.read_text(encoding="utf-8"))
    problems = check_spec(spec)
    for p in problems:
        print(f"FAIL: {p}")
    status = "FAILED" if problems else "PASSED"
    print(f"RESULT: {status} ({len(problems)} problem(s))")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
