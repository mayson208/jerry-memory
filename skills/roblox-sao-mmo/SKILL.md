---
name: roblox-sao-mmo
description: Build and check a three-class Sword Art Online style MMO in Roblox: weapon and armor 3D models, multi-floor maps, boss dungeons, Switch combat, saves and mobile budgets. Use when working on our Roblox MMO, its three classes, swords, armor, floors, bosses, maps or Blender-to-Roblox assets.
---

# Roblox SAO-style three-class MMO

Roughly 80% of Roblox players are on phones, and an MMO lives or dies on 30%+ Day 1 retention, 15 to 25 minute sessions, clean frame rates with 25 equipped fighters in town, and melee combat with real parry, dodge and SAO `Switch` depth instead of bandit-beater kill quests. Lock the numbers in a spec first and pass the checker before modeling, scripting or importing.

## Steps
1. **Write and check the milestone spec (`--example` prints a template).** Lock the Place tier (Hub `25–40`, Floor `20–30`, or `ReserveServer` Boss `1–6`), the three classes' solo DPS and party `Switch` roles, and asset budgets. *Done when* `scripts/check_mmo_spec.py` exits `0` on the JSON spec.
2. **Keep all three classes solo-viable (`>= 75%` of top DPS) with distinct `Switch` jobs.** Differentiate Vanguard (threat `2.5x`, posture break `1.6x`, `220 ms` parry), Duelist (burst chains, `200 ms` dash i-frames, `+30%` staggered damage), and Striker (mid-range `14–28 stud` control, hit-driven party sustain), capped at **4 Sword Skills + `Switch`** on screen. *Done when* a solo player and a 3-player `Switch` rotation both clear the graybox test encounter.
3. **Model weapons on an exported R15 dummy (`1 stud = 0.28 m`).** Keep 1H blades at `800–2,000` tris and 2H weapons at `1,500–3,500` tris (`>= 0.04 stud` spine thickness, watertight, quads, frozen `1,1,1` scale, single `512` or `1024` `SurfaceAppearance` OpenGL `+Y` normal map). *Done when* `scripts/check_mmo_spec.py --obj` passes before Studio import.
4. **Rig active weapons with `Motor6D`, never `WeldConstraint`.** Put the origin at the palm grip, add `GripAttachment`, `TrailBase`, `TrailTip` and `HitboxCenter`, attach sheathed props via `RigidConstraint`, and force `Massless = true` with `CanCollide`, `CanQuery` and `CanTouch` off. *Done when* reverse-grip/flourish keyframes play and dashes never veer sideways.
5. **Build armor as hybrid modular R15 plates + 1 skinned coat.** Attach hard plates (helm, pauldrons, chest, bracers, greaves; `2,500–5,500` tris per full set) rigidly to R15 limb attachments; skin only trench coats or capes (`<= 3,200` tris, `<= 4` bones/vertex, zero `Root` weight). *Done when* overhead slashes neither stretch pauldrons nor clip the chest.
6. **Split one Floor per Place and graybox the 30-second town + camps.** Use Smooth Terrain (`4x4x4` voxels) only for walkable ground and instanced `MeshPart` kits (never CSG Unions) for cliffs and buildings. Keep town services within `180 studs`, mob camps `70–110 studs` apart (`80–100 stud` leash), and boss ceilings `>= 35 studs` clear. *Done when* PopperCam never snaps inward during a full dodge lap.
7. **Lock streaming, collisions and borders.** Set `StreamingTargetRadius` to `512–768`, mark NPCs and shrines `Atomic`, set foliage/trim to `CollisionFidelity = Box` with `CanCollide`, `CanQuery`, `CanTouch` and `CastShadow` off, cap `Shadows = true` lights to `<= 10` per view, and blend the horizon into `Atmosphere` haze + Aincrad rim silhouettes. *Done when* client RAM stays `< 1.2 GB` at 60 FPS.
8. **Enforce server authority on hits, saves and trades.** Validate melee hits on the server via `workspace:Blockcast` + bounded ping rewind (`<= 220 ms`), pack `UnreliableRemoteEvent` sync under `1,000 bytes` (`buffer`), save via `UpdateAsync`, grant Robux items only in idempotent `ProcessReceipt`, and test with 1 server + 2–3 clients. *Done when* bad inputs (`NaN`, spoofed distance, mid-trade disconnect) fail safely.

## Mistakes already made
- **"Bandit-beater" kill quests killed *Swordburst 3* retention.** Replace "kill 20 wolves" loops with ruin seals, part-breaks, crafting keys and telegraphed elites.
- **`Massless = false` on a greatsword pulled dashes sideways.** `1 RMU = 21.952 kg`; any un-massless weapon or armor shifts character center of mass.
- **`WeldConstraint` blocked sword spins and sheath swaps.** Drawn weapons need `Motor6D` so animations can rotate the grip independently of the hand.
- **`WrapLayer` turned metal shoulder plates into rubber.** Use rigid limb attachments for plates and save skinning for coats and capes.
- **Stacking multiple floors in one Place crashed 3 GB phones.** Keep one Place per floor and `ReserveServer` instances for boss chambers.
- **Leaves and chains with `CanQuery = true` snapped the camera into the player's skull** and slowed every sword `Blockcast`.
- **`.Touched` missed fast sword swings and trusted client hits allowed room-wipe exploits.** Sweep server `Blockcast` boxes instead.
- **10-slot PC hotbars covered mobile screens.** Keep `4` Sword Skills + M1 + Parry + Dodge + `Switch`, with small closable panels.

## Check before showing it
```powershell
python "C:/Users/Rachel/Desktop/JERRY-MEMORY/skills/roblox-sao-mmo/scripts/check_mmo_spec.py" floor_spec.json
python "C:/Users/Rachel/Desktop/JERRY-MEMORY/skills/roblox-sao-mmo/scripts/check_mmo_spec.py" --obj weapon.obj --kind weapon_1h
```

`--example` prints a complete 3-class SAO spec template to fill in. Export a self-contained `.zip` of this skill (with bundled reference notes and zero local PC paths) for a teammate anytime with `scripts/package_buddy.py`. Before handing off a build:
- Every JSON spec and exported `.obj` weapon or armor mesh exits `0` (`RESULT: PASSED`).
- Tested in Studio multi-client mode (`2+` players): `Switch` transfers boss aggro cleanly, trades survive a forced disconnect, and MicroProfiler frames stay `< 16.67 ms`.

## Notes
- `02-Research/Roblox-SAO-MMO-Stats-Classes-and-Systems.md`: retention and conversion targets, comparable SAO MMO stats, good vs bad features, 3-class `Switch` numbers and netcode limits.
- `02-Research/Roblox-Weapon-and-Armor-3D-Modeling.md`: `0.28 m` stud scale, triangle and `SurfaceAppearance` budgets, `Motor6D` sword rig and hybrid modular R15 armor.
- `02-Research/Roblox-MMO-Map-Creation-and-Streaming.md`: multi-Place floor split, Smooth Terrain vs modular `MeshPart` kits, `CollisionFidelity`, `CanQuery` and `StreamingMode`.
- `02-Research/Roblox-Design-Prompting.md`: `UpdateAsync` saves, `ProcessReceipt` monetization, `NaN` and remote security, funnels and Studio Assistant prompts.

All in `C:/Users/Rachel/Desktop/JERRY-MEMORY/`.
