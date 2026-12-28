# Roblox weapon and armor 3D modeling: limits, rigs and export

**Topic:** Roblox
**Researched:** 2026-12-28
**Why:** Exact Blender-to-Roblox scale, triangle, PBR texture, `Motor6D` and modular vs skinned armor rules so 25 equipped MMO fighters stay fast on mobile and clean in motion.
**Related:** [[Roblox-SAO-MMO-Stats-Classes-and-Systems]] · [[Blender-Model-Design-Fundamentals]] · [[Blender-Model-QA-and-Polish-Prompting]]
**Asked as:** Roblox weapon modeling · Roblox armor modeling · sword Motor6D · WrapLayer armor · Roblox 3D Importer

---

## Answer first

Model on an exported R15 dummy at `1 stud = 0.28 m`, freeze transforms (`Ctrl+A`), and keep weapons at `800–3,500` triangles and armor sets at `2,500–5,500` triangles so 25 players stay under `200k` triangles. Set equipped parts to `Massless = true` with `CanCollide`, `CanQuery` and `CanTouch` off. Rig drawn weapons with `Motor6D`, attach hard plates to R15 limb attachments, and save R15 skinning or `WrapLayer` (`<= 4,000` tris, `<= 4` bones/vertex, no `Root` weight) for coats and capes.

## Scale and triangle budgets (Blender to Studio)

No Roblox weapon or armor asset has been shipped from this note yet. Limits come from Roblox Creator Hub specs checked on 2026-12-28.

- **World scale:** Roblox defines **`1 stud = 0.28 m` (`28 cm`)** and **`1 RMU = 21.952 kg`**. A classic R15 rig is `~5.0–5.5 studs` (`1.40–1.54 m`) tall; proportioned anime/SAO R15 rigs usually stand `5.8–6.5 studs` (`1.62–1.82 m`). Export your project's exact R15 dummy `.obj` from Studio into Blender first and build every hilt, crossguard, pauldron and helmet directly on that mannequin.
- **Mesh hygiene rules:** Every imported mesh must be **watertight** (no open holes or exposed backfaces), have **real volume** (no zero-thickness planes; keep blade spines `>= 0.04–0.08 studs` / `11–22 mm` thick so rim light reads), use **quads** while modeling, and **triangulate before baking normals** so MikkTSpace tangents match Studio. Avoid `DoubleSided = true` except on thin tattered cape hems—it doubles fragment overdraw.

| Asset Type | Engine Hard Limit | MMO Runtime Budget | `SurfaceAppearance` Map Size | Reason |
|---|---:|---:|---|---|
| 1H Sword / Rapier / Dagger | 20,000 tris | **800–2,000 tris** | `512×512` (or shared tier atlas) | 25 dual-wielders in town = 50 live weapons |
| 2H Greatsword / Spear / Scythe | 20,000 tris | **1,500–3,500 tris** | `512×512` – `1024×1024` | Silhouette comes from guard cutouts & bevels, not 32-sided grips |
| Rigid Armor Plate (helm, chest, pauldron, greave) | 4,000 tris (Accessory) / 20,000 (MeshPart) | **400–1,200 tris/piece** (`2,500–5,500` full set) | `512×512` – `1024×1024` shared set atlas | Zero skinning CPU cost; crisp metallic anime edges |
| Skinned Coat / Cape (`WrapLayer` or R15 skinned) | **4,000 tris** (Layered) | **1,500–3,200 tris** | `1024×1024` | Limit to 1 deforming outer garment per character |
| Floor Boss (Skinned Rig) | 20,000 tris per mesh | **6,000–14,000 tris** | `1024×1024` × 1–2 materials | Split body and boss weapon into separate meshes if needed |

## Weapon modeling, rigging and attachment contract

1. **One material = one `MeshPart` (`1` draw call):** Merge pommel, grip, crossguard and blade into one mesh sharing one UV sheet. Split out a second `MeshPart` only when a crystal core needs `Material = Neon` or animated transparency.
2. **Pivot and axes in Blender:** Place the object origin at the **center of the palm grip**, `+Y` pointing up the blade toward the tip, `-Z` pointing along the forward cutting edge, and run `Ctrl+A -> All Transforms` (scale `1, 1, 1`, rotation `0, 0, 0`).
3. **Mandatory physics flags on every weapon and armor part:**
   - `Anchored = false`
   - **`Massless = true`** (without this, a greatsword adds off-center `21.952 kg/RMU` torque that pulls dashes sideways and slows jumps!)
   - **`CanCollide = false`**, **`CanQuery = false`**, **`CanTouch = false`** (keeps player raycasts and camera PopperCam from colliding with your own sword or scabbard).
4. **Joint choice (`Motor6D` vs `RigidConstraint`):**
   - **Drawn weapon:** Connect `RightHand` (or `LeftHand` for offhand/dual-wield) to the weapon handle with a **`Motor6D`**. Unlike `WeldConstraint`, a `Motor6D` exposes transform keyframes in Blender/Studio animators so you can animate reverse-grip flips, spins, thrusts and SAO `Switch` flourishes independently of wrist rotation.
   - **Sheathed weapon:** Snap the scabbard/blade to `BodyBackAttachment` or `WaistLeftAttachment` using a **`RigidConstraint`**; toggle sheath visibility or re-parent cleanly on draw/sheath frames.
5. **Standard child `Attachment` nodes on every weapon prefab:**
   - `GripAttachment` (palm pivot)
   - `TrailBase` (above crossguard) and `TrailTip` (blade point) for `Trail` slash arcs (`Lifetime = 0.12–0.18 s`, `LightEmission = 0.8`)
   - `HitboxCenter` storing a `Vector3` attribute `BoxSize` for server `workspace:Blockcast`.

## Armor pipeline: hybrid modular plates + skinned coats

Do **not** build full plate armor as `WrapLayer` Layered Clothing. `WrapLayer` cage matching adds runtime deformation + Hidden Surface Removal overhead and stretches rigid metal pauldrons like rubber during overhead sword swings. Use a **3-layer hybrid setup**:

1. **Base under-layer (`0` extra meshes):** Classic 2D R15 `Shirt` + `Pants` (`585×559 px`) or swapped R15 limb `MeshPart`s (`Humanoid:ReplaceBodyPartR15`) for boots, gloves and inner tunics.
2. **Hard armor plates (rigid modular attachments):** Model chestplate, left/right pauldrons, bracers, hip tassets, greaves and helmet as separate watertight `MeshPart`s. Attach each piece to its exact R15 limb attachment (`BodyFrontAttachment` on `UpperTorso`, `LeftShoulderAttachment` on `LeftUpperArm`, `RightKneeAttachment` on `RightLowerLeg`) via `RigidConstraint`. Each plate follows its limb bone rigidly with **zero skin-weight bugs and zero deformation CPU cost**.
3. **Long coats and capes (Kirito-style trench coats, guild cloaks):**
   - **If locking all players to your game's standardized anime R15 rig (recommended for SAO MMOs):** Skin the coat `.fbx` directly to the R15 armature in Blender. Freeze all bones (`rotation = 0,0,0`, `scale = 1,1,1`), cap weights at **`4` bone influences per vertex**, and assign **zero weights to the `Root` bone**. Skip `WrapLayer` cages completely—no cage clipping and faster character spawns.
   - **If supporting arbitrary user Marketplace bodies:** Use `WrapLayer` (`Name_Geo` `<= 4,000` tris + matching `Name_InnerCage` and `Name_OuterCage` over a body `WrapTarget`).

## PBR `SurfaceAppearance` and anime readability

- `SurfaceAppearance` expects four maps: `ColorMap` (sRGB), `MetalnessMap` (Linear grayscale), `RoughnessMap` (Linear grayscale), and `NormalMap` (**OpenGL `+Y` up**, matching Blender's default—do **not** flip the green channel).
- Keep all UVs inside `0..1` with **`4–8 px` island padding** at `512×512` or `1024×1024` so mipmaps at distance do not bleed black seam lines across white or silver SAO trim.
- Bake soft Ambient Occlusion and a subtle top-to-bottom value gradient into `ColorMap`. Mobile players on Graphics Quality 1–3 lose dynamic specular highlights, so pure flat albedo makes dark armor turn into an unreadable blob.

## When something goes wrong

| What you see | Look here first |
|---|---|
| Character veers sideways while dashing or jumps lower with greatsword equipped | Weapon or armor part has `Massless = false` or `CanCollide = true` |
| Sword cannot spin in the palm or move to the sheath during animations | Attached with `WeldConstraint` instead of `Motor6D` |
| Metal blade looks like pitch-black plastic indoors | `Metalness = 1` with `Roughness = 0` in a scene lacking `EnvironmentSpecularScale` / sky reflection; keep steel roughness `0.22–0.38` and bake mild highlight value into `ColorMap` |
| Thin black cracks appear along armor seams when camera zooms out | UV islands packed too tight (`< 4 px` padding) or background fill color doesn't match island edge color |
| Skinned trench coat explodes or stretches to `(0, 0, 0)` on import | Armature scale wasn't applied (`1,1,1`), a vertex has `> 4` bone weights, or vertices are weighted to `Root` |
| Pauldron bends like rubber or clips through chest during horizontal slash | Built as `WrapLayer` instead of a rigid `MeshPart` attached to `UpperArm` + angled `10°–15°` clear of `UpperTorso` |

## Sources

- Modeling & mesh rules: [general 3D specifications](https://create.roblox.com/docs/art/modeling/specifications) · [3D Importer](https://create.roblox.com/docs/art/modeling/3d-importer) · [meshes](https://create.roblox.com/docs/parts/meshes)
- PBR & textures: [SurfaceAppearance](https://create.roblox.com/docs/art/modeling/surface-appearance)
- Accessories & layered cages: [accessory specifications](https://create.roblox.com/docs/art/accessories/specifications) · [caging best practices](https://create.roblox.com/docs/art/accessories/caging-best-practices) · [WrapLayer](https://create.roblox.com/docs/reference/engine/classes/WrapLayer)
- Scale & joints: [Roblox units](https://create.roblox.com/docs/physics/units) · [Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D) · [RigidConstraint](https://create.roblox.com/docs/reference/engine/classes/RigidConstraint)
