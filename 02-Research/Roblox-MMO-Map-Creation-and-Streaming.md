# Roblox MMO map creation: multi-floor architecture, terrain and streaming

**Topic:** Roblox
**Researched:** 2026-12-28
**Why:** How to split, model, collide, stream and light Sword Art Online floors, towns and boss arenas in Roblox without mobile crashes or camera snags.
**Related:** [[Roblox-Design-Prompting]] · [[Roblox-SAO-MMO-Stats-Classes-and-Systems]] · [[Map-Small-Details-and-Prop-Placement]] · [[Map-Light-Fixtures-and-Night-Lighting]]
**Asked as:** Roblox map creation · MMO floor design · Smooth Terrain vs meshes · CollisionFidelity · Roblox streaming MMO

---

## Answer first

Give each SAO floor its own Place inside one Universe and run boss rooms via `TeleportService:ReserveServer`. Use Smooth Terrain (`4×4×4` stud voxels) only for walkable ground, build cliffs and towns from instanced modular `MeshPart` kits (never CSG Unions), and set non-walkable scenery to `CollisionFidelity = Box` with `CanCollide`, `CanQuery` and `CanTouch` off. Keep `StreamingEnabled` on (`TargetRadius 512–768`), mark NPCs and shrines `Atomic`, and hide the streaming horizon with `Atmosphere` haze and outer-rim silhouettes.

## Multi-Place SAO Universe architecture

No Roblox MMO map has been shipped from this note yet. Engine limits come from Roblox Creator Hub docs checked on 2026-12-28.

Stacking Floor 1 through Floor 10 inside one Roblox Place bloats Smooth Terrain voxel memory, replicates dozens of idle zones, stretches join times, and crashes 3 GB RAM phones. Split one **Experience (Universe)** into three Place tiers connected by `TeleportService:TeleportAsync`:

| Place Tier | Server Cap | Target Footprint (`1 stud = 0.28 m`) | Purpose |
|---|---:|---|---|
| **1. Town Hub Place** (e.g., Town of Beginnings) | `25–40` players | `800×800` to `1,400×1,400 studs` (`225–390 m`) | Blacksmith, trading plaza, bank, guild board, floor teleport gate; zero mob pathfinding |
| **2. Floor Overworld Place** (1 Place per SAO floor) | `20–30` players | `1,800×1,800` to `3,500×3,500 studs` (`500–980 m`) | Safe town outpost + 4–6 distinct mob territories + field mini-boss + labyrinth gate |
| **3. Boss Chamber / Dungeon Place** (`ReserveServer`) | `1–6` players | `250×250` to `600×600 studs` (`70–170 m`) | Dedicated physics/network budget for multi-phase boss patterns and clean party loot |

## Smooth Terrain vs modular `MeshPart` kits

- **Smooth Terrain (`4×4×4 stud` / `1.12 m` voxel grid):** Best for organic walkable hills, roads, dirt clearings and shallow stream beds. Avoid carving huge underground voxel caverns under a full overworld map or filling wide oceans with Smooth Terrain `Water` (heavy mobile refraction cost—use a single textured/animated water plane for distant lakes or moats).
- **Modular `MeshPart` kits (Blender -> FBX):** Build cliffs, castle walls, Aincrad iron arches, roofs, trees and ruins as reusable modular pieces (`500–3,500` tris each, `RenderFidelity = Automatic`).
  - **Instancing rule:** Clones sharing the exact same `MeshId` and `TextureID`/`SurfaceAppearance` batch together on GPU. Color tint variations via `MeshPart.Color` when using grayscale/tintable maps instead of uploading ten duplicate textures.
  - **No CSG `UnionOperation`s for repeated architecture:** Studio Unions generate dense uneven triangles, expensive convex hulls, and unique meshes that cannot batch with `MeshPart` instances.

## Collision, query and shadow rules (where MMO frame rate is won)

Every sword `Blockcast`, footstep check and camera PopperCam ray tests nearby parts that leave `CanQuery = true`. Leaving default collisions on trees, leaves and roof trim tanks both server physics and client FPS:

| Map Layer | `CollisionFidelity` | `CanCollide` | `CanQuery` | `CanTouch` | `CastShadow` |
|---|---|---|---|---|---|
| Walkable floors, bridges, stairs | `Hull` or invisible wedge ramp (`Box`) | `true` | `true` | `false` | `true` |
| Doorways, arches, hollow ruins players enter | Invisible simple `Part` blockers (`Box`) or sparing `PreciseConvexDecomposition` | `true` | `true` | `false` | `true` |
| Cliffs above jump height, upper roofs, outer Aincrad rim | `Box` | `false` | `false` | `false` | `true` (near) / `false` (far) |
| Leaves, grass, vines, chains, ceiling beams, small rubble | `Box` | `false` | **`false`** | **`false`** | **`false`** |
| Boss arena lock ring / border mist blocker | Tall invisible `Part` (`Box`) | `true` | `false` | `false` | `false` |

## Streaming, zone layout and living borders

- **`Workspace` streaming settings:**
  - `StreamingEnabled = true`, `StreamingMinRadius = 64–128`, `StreamingTargetRadius = 512–768` (tighter than the `1024` default in dense towns/forests to cut mobile memory ~30%), `StreamOutBehavior = Opportunistic`.
  - **`Model.StreamingMode` contract:**
    - **`Atomic`**: Every NPC, mob, boss, chest, anvil and `ProximityPrompt` shrine so scripts never find a half-streamed model missing its `HumanoidRootPart`.
    - **`PersistentPerPlayer`**: Active quest target marker (`Model:AddPersistentPlayer(player)`), cleared when the objective finishes.
    - **`Persistent`**: Almost **never** on architecture (persistent buildings never stream out and defeat streaming).
    - **`Default`**: Static houses, cliffs, trees and terrain dressing.
- **SAO floor & arena dimensions that play cleanly:**
  - **30-second town loop:** Place spawn pad, blacksmith, quest board, stash and teleport gate within `120–180 studs` (`34–50 m`) of each other. Dress walls by owner and cause (drains, sign brackets, crates, lantern pools) following [[Map-Small-Details-and-Prop-Placement]].
  - **Mob camp spacing & leash:** Space mob packs `70–110 studs` apart with a server leash radius of `80–100 studs` from spawn center (resetting aggro and HP past the leash so ranged classes cannot snipe bosses from unreachable ledges).
  - **Boss chamber camera clearance:** Ceiling height **`>= 35–45 studs`** (`10–12.6 m`), arena diameter `140–220 studs`, zero thin pillars inside the dodge circle, and overhead chandeliers/chains set `CanCollide = false, CanQuery = false` so PopperCam never snaps inside the player's skull mid-dodge.
  - **Borders without low walls:** Tune `Atmosphere.Density` (`0.32–0.42`) and `Haze` so the `512–768 stud` streaming edge dissolves into fog, backed by giant low-poly Aincrad ceiling ribs, distant cliff spires, or mist-choked streets that visually continue past the blocker ([[Map-Small-Details-and-Prop-Placement]]).
  - **Lighting cap:** Under `ShadowMap` or `Future`, keep **`<= 6–10` shadow-casting point/spot lights** (`Shadows = true`) visible in one camera view; turn `Shadows = false` on secondary lanterns and glowing crystals ([[Map-Light-Fixtures-and-Night-Lighting]]).

## When something goes wrong

| What you see | Look here first |
|---|---|
| Camera violently zooms into the player's head under trees, banners or boss chains | Overhead decoration left `CanQuery = true` (or `CanCollide = true`); turn both off |
| Local script throws `HumanoidRootPart is not a valid member` on distant NPCs | NPC `ModelStreamingMode` is `Default` instead of `Atomic`, or client skipped `WaitForChild` |
| Town lags to 20 FPS on phones even though triangle counts look modest | Repeated CSG `Union` props, `CollisionFidelity = Default` on foliage, or `> 10` `Shadows = true` point lights |
| Players fall through terrain when teleporting onto a floor | Spawn pad streamed in late; anchor an `Atomic` or small `Persistent` spawn platform or set `player.ReplicationFocus` before teleporting |
| Map edge looks cut off in mid-air as hills stream out | `StreamingTargetRadius` is shorter than `Atmosphere` fog falloff, or outer skybox shell is missing |

## Sources

- Streaming & worlds: [Instance streaming](https://create.roblox.com/docs/workspace/streaming) · [TeleportService](https://create.roblox.com/docs/projects/teleport)
- Geometry & terrain: [meshes](https://create.roblox.com/docs/parts/meshes) · [environmental terrain](https://create.roblox.com/docs/parts/terrain) · [collisions](https://create.roblox.com/docs/workspace/collisions)
- Scale & performance: [Roblox units](https://create.roblox.com/docs/physics/units) · [identify performance issues](https://create.roblox.com/docs/performance-optimization/identify)
