# Blender Neon Effects & Selective Model Emission Terminology

**Topic:** Blender: models, animation & light
**Researched:** 2026-12-22
**Why:** Identifying exact 3D model-design, shader, outline, color-keying, and color-management terms to prompt for localized neon effects on specific parts, outlines, or target colors of a 3D model without getting flat pastel paint.
**Related:** [[Blender-Effects-and-Prompting-Workflows]] · [[Blender-Model-Design-Fundamentals]] · [[High-Specificity-Prompting-Keywords]]
**Asked as:** neon glow · make it glow · neon sign · emission material · bloom on some objects

---

## Summary
Prompting *"make part of the model neon"* usually fails because LLMs merely assign a bright RGB base color, which looks like flat plastic. Getting convincing localized neon requires combining **1 isolation method** (mesh zone, silhouette outline, or color-key mask), **1 optical shader term** (white-hot core + saturated edge), and **1 post-process halo term** (`Fog Glow` bloom + `AgX Punchy` color management).

## Key Findings

### 1. Model-Design Terms to Isolate *Part* of a Model
Choose the term matching how the glowing feature sits physically on the asset:
- **"Recessed emissive channel" / "Inset emissive groove":** Carves a narrow inset loop extruded slightly inward (`Inset` + inward `Extrude` + beveled rim). Best for sci-fi armor seams, cybernetic panel lines ("Tron lines"), and mechanical housings because the recessed bevel walls catch colored bounce light.
- **"Light piping" / "Electroluminescent (EL) wire trim":** Industrial and character-design term for a thin raised cylindrical tube, collar rim, or seam pipe running along clothing, visors, or hardware edges.
- **"Face-assigned emissive sub-material" (`material_index`):** Tells a `bpy` / Blender MCP prompt to keep the main model dark/matte in Slot 0 and assign a dedicated second `Principled BSDF` / `Emission` material slot strictly to a named vertex group or selected face loop.
- **"Emission mask" / "Emissive map" (PBR Glow Map):** A black-and-white mask (`0` = non-glowing base material, `1` = glowing zone) wired into `Principled BSDF → Emission Strength`. Best for curved surfaces, runes, logos, or outfit trim where cutting new geometry loops would ruin topology.
- **"Fresnel rim accent" (`Layer Weight → Facing`):** Makes only the outer grazing silhouette edges of a hair strand, cloak, or orb glow neon while the front-facing surface keeps its normal shading.

### 2. Shader & Render Terms That Make It Look *Neon* (Not Flat Paint)
- **"White-hot core with saturated halo":** Real neon gas and high-exposure LEDs desaturate toward pure white at the hottest center line while casting saturated color at glancing angles and in the surrounding glow. In Shader Nodes, `Layer Weight (Facing)` + `Color Ramp` blends a near-white inner core into a saturated outer `Emission Color`.
- **"Selective `Emission Strength` (`4.0–10.0`) against low-albedo / high-contrast base":** Neon relies on luminance contrast. Keeping neighboring materials slightly darker or lower-roughness specular (so they reflect the neon strip) sells the brightness far better than cranking emission to `100`.
- **"`AgX` View Transform with `Punchy` Look":** Blender 4.0+ defaults to **AgX** color management (OCIO v2, Troy Sobotka), which intentionally desaturates high-intensity emission to white to mimic film/camera rolloff. Prompting for `Look: "AgX - Punchy"` (UI: *View Transform: AgX → Look: Punchy*) restores deep neon saturation in the mid-glow halo while keeping the white-hot core.
- **"`CompositorNodeGlare` (`FOG_GLOW`, threshold `0.8–1.0`) with Viewport Compositor `Always`":** Neon cannot look luminous if the light stops sharply at the polygon edge. `Fog Glow` spreads a soft optical halo outside the geometry silhouette in real time (Blender `4.2+` / `5.0+`).

### 3. Best Methods for a Neon *Model Outline*
Pick the term based on whether you want a soft angle-dependent rim, a hard silhouette border, or glowing interior feature creases:
- **Soft Energy / Hologram Edge (No extra geometry) → *"Fresnel / `Layer Weight (Facing)` emissive rim"*:** Routes `Layer Weight → Facing` through a tight `ColorRamp` into `Principled BSDF → Emission Strength`. Glows strongest at grazing silhouette angles while leaving front-facing details readable; best for holograms, hair/cloak rim lighting, and companion energy auras.
- **Crisp Stylized Silhouette Border → *"Inverted-hull emissive outline (`Solidify` backface method)"*:** Adds a `Solidify` modifier (`thickness` negative, `use_flip_normals = True`, `material_offset = 1`) pointing to an emissive outline material slot with `use_backface_culling = True` (EEVEE) or `Geometry → Backfacing` mixing `Transparent BSDF` and `Emission` (Cycles). Produces a clean, uniform neon border around the outer silhouette.
- **Silhouette + Interior Armor/Outfit Creases → *"Grease Pencil `Line Art` modifier with emissive stroke"*:** Generates camera-aware vector strokes along contour silhouettes and sharp crease thresholds, shaded with an emissive Grease Pencil material and bloomed via Compositor `Fog Glow`.

### 4. Best Methods to Make One *Specific Color* Glow Neon
When a model already uses a single texture atlas, vertex colors, or baked paint and you cannot simply select faces:
- **Exact RGB / Hex Color Match → *"Shader color-distance emission mask (`Vector Math: Distance`)"*:** Plugs the base color texture and target RGB value into `Vector Math (operation='DISTANCE')` → `Map Range` (or `Math: Less Than` with `0.05–0.15` tolerance) → multiplied into `Principled BSDF → Emission Strength`. Best for clean flat/cel textures or solid accent colors.
- **Shaded Color Family (Light-to-Dark Gradients) → *"HSV hue-range emission mask (`Separate Color: HSV`)"*:** Splits the base texture with `Separate Color (mode='HSV')`, isolates the target `Hue` window (`Math: Compare`) AND gates by `Saturation > 0.25` (so neutral white/gray pixels do not accidentally glow), then drives `Emission Strength`. Best when painted textures have dark shadows and bright highlights of the same hue.
- **Post-Process Only (No shader changes) → *"Compositor `Color Key` isolated `Fog Glow`"*:** Keys out the target color in the Compositor (`CompositorNodeColorMatte`), isolates those pixels into `CompositorNodeGlare (FOG_GLOW)`, and `Add`-blends the glow back onto the beauty pass. Quickest non-destructive fallback, though shader-level masks look richer because they cast real bounce light onto adjacent surfaces.

### 5. Ready-to-Use Prompt Templates (By Use Case)
- **Recessed Hard-Surface / Cybernetic Seam:**
  > *"Cut an **inset recessed emissive channel** along `[target part]` with beveled inner walls, assign a **face-assigned emissive sub-material** (`Emission Color` `[hex]`, `Emission Strength 6.0` with a **white-hot Facing core**), set Color Management to **AgX Punchy**, and add a Realtime Compositor **`FOG_GLOW` Glare** node (`threshold 0.85`)."*
- **Neon Model Outline (Soft Rim vs. Crisp Border):**
  > - *Soft aura:* *"Add a **`Layer Weight (Facing)` emissive rim shader** (`ColorRamp` clamped to outer grazing angles, `Emission Color` `[hex]`, `Emission Strength 6.0`) with **AgX Punchy** and Compositor **`FOG_GLOW`**."*
  > - *Crisp border:* *"Add an **inverted-hull emissive outline** via a `Solidify` modifier (`use_flip_normals=True`, negative thickness, `material_offset=1`) assigned to a backface-culled **`Emission` material** (`Strength 8.0`) with Compositor **`FOG_GLOW`**."*
- **Make One Specific Texture/Model Color Neon:**
  > *"Keep existing UVs/geometry intact and build a **shader color-distance emission mask** (`Vector Math: DISTANCE` against target color `[hex]`, smooth `Map Range` tolerance `0.08`—or **`Separate Color (HSV)` hue + saturation gate** if shaded) driving `Principled BSDF` **`Emission Color`** and **`Emission Strength` (`6.0`)**, paired with **AgX Punchy** and Compositor **`FOG_GLOW`**."*
- **Raised Neon Tube / Piping:**
  > *"Add **3D curve light-piping** (`bevel_depth` tube) along `[target edge]`, shade with **`Layer Weight (Facing)` white-hot core → saturated neon rim emission**, and let adjacent surfaces catch specular bounce."*

## Important Details / Gotchas
- **Over-cranking `Emission Strength` washes color out under AgX:** Pushing `Emission Strength` to `30+` in Blender 4.x/5.x turns the entire strip pure white and only leaves color in the far edge of the `Fog Glow`. Keep raw shader strength moderate (`4.0–10.0`) and widen the **Compositor `Glare` (`FOG_GLOW`) size/mix** instead.
- **Inverted-Hull Backface Culling differs between EEVEE and Cycles:** `material.use_backface_culling = True` works in EEVEE, but **Cycles ignores material-level backface culling** unless you wire `Geometry → Backfacing` into a `Mix Shader` factor blending `Emission` with `Transparent BSDF`.
- **HSV Hue-Mask Saturation Guard:** In Blender, pure black, gray, and white have arbitrary `Hue = 0.0` (red). Always multiply an HSV `Hue` mask by a `Saturation > 0.2` and `Value > 0.1` check so neutral grays/whites don't light up when targeting red/orange hues.
- **Transparent PNG export caveat (*Film → Transparent*):** Additive `Fog Glow` bloom sitting over empty `Alpha = 0` background pixels can clip or disappear when saved to standard straight-alpha PNGs unless blended via `Alpha Over` or exported to an additive-friendly format (`OpenEXR` or premultiplied dark backdrop).

## Sources
- Primary references:
  - Blender 4.x / 5.0 Reference Manual — *Render → Color Management → AgX & Looks*, *Compositing → Filter → Glare Node (`Fog Glow`)*, *Shader Nodes → Shader → Principled BSDF (`Emission Color`, `Emission Strength`)*.
  - PBR Texturing Standards (Substance / glTF 2.0 `KHR_materials_emissive_strength`) — *Emissive Map / Emission Mask* & high-dynamic-range emissive multiplier conventions.
- Related vault notes: [[02-Research/Blender-Effects-and-Prompting-Workflows|Blender-Effects-and-Prompting-Workflows]], [[02-Research/Blender-Model-Design-Fundamentals|Blender-Model-Design-Fundamentals]], [[02-Research/High-Specificity-Prompting-Keywords|High-Specificity-Prompting-Keywords]].

## How This Applies to Mason's Projects
- **JERRY Companion / Night-Theme Styling:** When adding neon accents to specific parts of a character, outfit, or HUD prop in Blender, swapping *"make the trim neon blue"* for **"face-assigned emissive sub-material (or emission mask), white-hot Facing core, Emission Strength 6, AgX Punchy, Compositor Fog Glow"** tells Claude/Blender MCP the exact geometry, shader, and post-FX stack to wire up.
