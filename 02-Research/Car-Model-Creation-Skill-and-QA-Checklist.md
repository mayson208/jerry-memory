# Car Model Creation Skill & Zero-Token Pre-Render QA Test Suite

**Category:** AI & APIs
**Researched:** 2026-12-22
**Why:** Building a token-saving `car-model-creation` skill with an executable headless Blender 5.3 Python test suite (`verify_car_pre_render.py`) that verifies real-world chassis shape (`BVH` dimensions + `15ms` side-silhouette `IoU`), live `37°/90°` wheel rotation & stationary calipers, and anti-swimming wheel/rotor texture bindings **before** rendering any image.
**Related:** [[Retro-JDM-Style-Car-Modeling-Design]] · [[Blender-Model-QA-and-Polish-Prompting]] · [[Game-and-3D-Agent-Skills]]

---

## Summary
Iterating on 3D cars by rendering `3000×1400` turnaround sheets or Cycles stills and inspecting failures via LLM vision burns **3,000–8,000 tokens and 15–60 seconds per failed draft**. Coupling `SKILL.md` with an executable headless Blender test runner (`verify_car_pre_render.py`) runs **14 numeric, BVH-raycast silhouette, wheel-spin, and shader-graph tests in `~1.1 seconds` (~150 text tokens, zero render images)**—blocking final rendering until chassis shape, wheel rotation, and textures all pass mathematically.

---

## Key Findings

### 1. Installed Live Skill Files & Locked Graphic Style
- **Skill Instructions:** [SKILL.md](file:///C:/Users/Rachel/.claude/skills/car-model-creation/SKILL.md)
- **Headless Blender 5.3 QA Runner:** [verify_car_pre_render.py](file:///C:/Users/Rachel/.claude/skills/car-model-creation/scripts/verify_car_pre_render.py)
- **Locked Default Graphic Style (Ferrari F40 Reference Format):** `make_sheet.py` / `carkit.py` `3000 × 1400` 6-view sheet (`Front three-quarter`, `Front`, `Side` / `Rear three-quarter`, `Rear`, `Top`), `#0c0e1b` dark navy background, flat cel-shaded toon palette, `#109cff` (`4.2 px`) outer electric-cyan rim outline, `#097ad6` (`1.6 px`) interior panel/depth lines (suppressed on wheel spokes/bolts via `id == 4095`), dark-blue glass, warm amber headlights, red taillights, and optional blurred JDM road underglow. *(Semi-hyper-realistic Cycles PBR / wet-asphalt studio mode is opt-in only when explicitly requested.)*

### 2. The 5 Automated Pre-Render Test Suites (`verify_car_pre_render.py`)

| Test Suite | What It Actually Executes in Headless Blender (`< 1.5s`) | Real Bugs Caught Before Any Render |
|---|---|---|
| **1. Chassis Envelope & 19-Station BVH Raycast** | Compares `Length`, `Body Width (excl. mirrors)`, `Roof Height`, and `Wheelbase` against factory millimeter targets (`±2%` / `±20 mm`); fires `19` vertical & lateral `BVHTree` rays to verify closed bodywork, `< 8 mm` bilateral left/right symmetry, and optional `--profile-json` station heights/widths. | Stretched/over-wide proportions (caught `+71.2 mm` excess rear haunch width on `supra.py` instantly!), asymmetric mirror seams, and holes in hood/roof/deck. |
| **2. `15ms` BVH Side-Silhouette IoU (`--ref-side-image`)** | Casts a `120 × 48` orthographic lateral BVH ray grid (with vertical window/wireframe span fill) against any side-view reference PNG/JPG and computes overall + 3-zone (`front_third`, `cabin_mid`, `rear_third`) **Intersection-over-Union (`IoU >= 0.88`)**. | Soap-bar rooflines, wrong nose overhang, or wrong decklid height—pinpoints *which third of the car* needs reshaping without rendering! (Scored `0.943 IoU` on the calibrated A90 Supra vs `41d3ab35.png`.) |
| **3. Grounding, Circularity & Clearance** | Checks all 4 tire bottoms rest at `Z = 0.0 m ± 3.5 mm`, compares longitudinal vs. vertical tire diameters (`< 8 mm` ovality), and verifies chassis clearance (`35–300 mm`). | Floating tires, floor-clipped tires, squashed oval wheels, or splitter/underbody buried in the floor. |
| **4. Live `37°` & `90°` Wheel Spin + Stationary Calipers** | Checks each wheel root's origin sits within `2.0 mm` of its true radial hub center, rotates all 4 wheels `37°` and `90°` in `depsgraph`, and asserts `< 4.5 mm` radial Z wobble, `< 0.05 mm` local vertex coordinate drift, and **`0.0 mm` brake caliper movement**. | Classic `transform_apply()` `(0,0,0)` origin reset bug (wheels orbiting through the roof!), unparented wheel rivets/spokes left behind, egg-wobble runout, and Brembo calipers spinning like roulette wheels. |
| **5. Shader Graph & Anti-Swimming Texture Audit** | Audits all material node trees for `(1, 1, 1)` applied mesh scale, connected `Material Output`, existing image files, clamped paint micro-bumps (`<= 0.065`), wheel-locked `TexCoord` nodes, and axle-aligned rotor `Wave Rings`. | **"Swimming" tire/spoke textures** (`Window`/`Camera` coords or chassis-pinned `TexCoord.object`), vertical-stripe brake rotors (`rings_direction='Z'` instead of `'X'/'Y'`), and concrete-stucco orange-peel bumps. |

### 3. Live Verification Results on Blender 5.3.1
Tested live on Windows with `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`:
1. **Hub-Pivoted Rotating Car Rig (`--require-rotatable-wheels`):** Passed **14/14 checks (`exit code 0`)** in `~1.0s` (verified `37°/90°` wheel spin, stationary calipers, axle-aligned `Y` concentric brake-rotor `Wave Rings`, and `0` Blender 5.3 deprecation warnings). Also verified negative test: omitting `location=False` in `transform_apply` immediately tripped `[FAIL] WHEEL_HUB_ORIGIN: origin is 1018.4 mm off radial hub center`.
2. **Real `carkit` A90 Supra (`--carkit supra` + `--ref-side-image`):** Ran across `71,013` polygons / `340` objects / `19` materials in `~1.2s`, confirming `SILHOUETTE_IOU = 0.943` (`front=0.95, cabin=0.95, rear=0.93`), `WHEELBASE = 2.470 m (-0.0 mm)`, `CHASSIS_Height = 1.288 m (-6.4 mm)`, while flagging `[WARN] WHEEL_PIVOT` (unparented static wheel sub-parts) and `[FAIL] CHASSIS_WIDTH(BODY): +71.2 mm (3.8% > 2.0%)`.

### 4. Short Token-Efficient Prompt to Trigger This Workflow
> *"Use `/car-model-creation` to build/update the **[Car Model]**. Run `verify_car_pre_render.py` in headless Blender with its exact factory `--length`, `--width`, `--height`, `--wheelbase`, `--ref-side-image`, and `--require-rotatable-wheels`, and fix every `[FAIL]` in text before rendering a single image."*

---

## Important Details / Gotchas
- **Blender `transform_apply` Origin Trap:** `bpy.ops.object.transform_apply(rotation=True, scale=True)` defaults `location=False` in UI shortcuts, **but always pass `location=False` explicitly in scripts** when wheels are already placed at their axles—resetting `location` moves `wheel.location` to `(0, 0, 0)` and breaks wheel rotation + `Object`-space radial shaders.
- **Unified Mesh vs. Split Wheel Objects:** Static beauty renders (`build_f40.py` unified `"F40"` object) can keep vertex-group wheels with baked `"hub_rel"` vector attributes, whereas any animated or `.glb`-exported car (`export_f40.py` / driving scenes) MUST pass `--require-rotatable-wheels` with 4 hub-pivoted wheel hierarchies and chassis-parented calipers.

---

## Relevant Links
- Live Skill File: [SKILL.md](file:///C:/Users/Rachel/.claude/skills/car-model-creation/SKILL.md)
- Live Headless QA Test Script: [verify_car_pre_render.py](file:///C:/Users/Rachel/.claude/skills/car-model-creation/scripts/verify_car_pre_render.py)
- [Automotive-CGI-and-Ferrari-F40-Lighting.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/02-Research/Automotive-CGI-and-Ferrari-F40-Lighting.md)
- [Ferrari-F40-Micro-Details-and-Realistic-Texturing.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/02-Research/Ferrari-F40-Micro-Details-and-Realistic-Texturing.md)

---

## How This Applies to Mason's Projects
- Eliminates costly trial-and-error render loops across all 8 cars in [Car-Aero-Project-List.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/01-Projects/Car-Aero-Project-List.md) and future `.glb` companion vehicles (`rarri.glb` and friends) by catching chassis proportion drift, wheel wobble, spinning calipers, and swimming wheel textures in `~1 second` of headless plain-text tests.
