# Blender Model QA, Defect Terminology & Polish-Pass Prompting

**Topic:** Blender: models, animation & light
**Researched:** 2026-12-22
**Why:** Finding exact 3D QA vocabulary, edge-smoothing / corner-rounding workflows, and structured audit prompts so Claude systematically detects and fixes neglected modeling, shading, outline, and assembly flaws during final polish instead of only checking one hero camera angle.
**Related:** [[Blender-Model-Design-Fundamentals]] · [[Blender-Neon-and-Selective-Emission-Terms]] · [[High-Specificity-Prompting-Keywords]]
**Asked as:** clean up the model · model looks smooth and soft · parts glitch · fix z-fighting · flickering surfaces · decals flicker · parts not connecting · polish the model · edges messed up · flipped normals

---

## Summary
When asked generically to *"check, smooth out, and polish the model,"* LLMs usually take a single dark 3/4 screenshot ("hero-cam bias") or run a naive `Smooth` operator that shrinks the character's volume. Reliable polish prompts enforce a **3-step gate**: **(1) programmatic `bpy`/`bmesh` numeric audit**, **(2) targeted defect + edge/corner rounding fixes using exact modifier/geometry terms**, and **(3) a 4-angle turnaround + temporary bright diagnostic light check** before restoring final dark mood lighting.

## Key Findings

### 1. Exact 3D Defect & Polish Terms to Name in Prompts
Using exact technical names tells Claude *what math or modifier property* to inspect:

- **Assembly & Alignment Flaws (Hidden from Front View):**
  - **"Surface seating / flush decal embedding (`closest_point_on_mesh`)"**: Catches eyes, mouth curves, noses, inner-ear pads, or whiskers **floating** a few millimeters off the head ("parallax gap" visible only in profile view). Fix via `Shrinkwrap` modifier or snapping origins/vertices slightly *into* the host surface.
  - **"Ground-plane contact (`evaluated world-space min_z`)"**: Verifies paws, feet, tail tips, and shadow puddles actually rest on `Z = 0` instead of hovering slightly in mid-air or clipping beneath the floor.
  - **"Coplanar Z-fighting (`Z-bias` offset)"**: Happens when flat layered shapes (e.g., concentric puddle rings, eye highlights, flat decals) share the exact same surface coordinate and flicker. Fix by stepping each layer by `0.001–0.003m`.
  - **"Bilateral symmetry drift"**: Checks paired left/right parts (ears, eyes, whiskers, front legs) so world `X` positions, rotations, and scales mirror cleanly (`X_L == -X_R`) where symmetry is intended.

- **Outline, Thin-Feature & Silhouette Flaws:**
  - **"Sub-pixel stipple aliasing on thin curves"**: Ultra-thin tubes (like **whiskers**, antennas, or wires) thinner than `~1.5px` break into dotted/broken lines. Fix by increasing `curve.bevel_depth` slightly, raising `resolution_u`, excluding thin parts from `Solidify` outlines, and using adequate EEVEE render samples (`64+`).
  - **"Inverted-hull intersection notches (`Solidify` seam artifacts)"**: Where separate overlapping parts (head/neck, ear/skull, legs/body) each run a `Solidify` backface outline, sharp concavities cause jagged inward outline ticks. Fix with `use_even_offset = True`, smooth normals, and a **Solidify Vertex Group** that fades outline thickness to `0` on buried interior sockets.
  - **"Silhouette faceting"**: Bright neon outlines expose low-poly straight segments along round cheeks, tails, or ears. Fix by matching `Subdivision Surface` viewport/render levels (`>= 2`) and applying smooth shading (`bpy.ops.object.shade_smooth()`).

- **Mesh, Transform & Scene Hygiene (`bpy` / `bmesh`):**
  - **"Unapplied non-uniform scale (`obj.scale != (1, 1, 1)`)"**: Causes `Solidify` outlines and `Bevel` widths to look thick on one axis and paper-thin on another (`transform_apply(location=False, rotation=True, scale=True)`).
  - **"Flipped face normals & duplicate/loose geometry"**: Audited in `bmesh` via `bmesh.ops.remove_doubles`, deleting loose verts/edges, `bmesh.ops.recalc_face_normals`, and checking `edge.is_manifold`.
  - **"Viewport vs. Render visibility mismatch (`hide_viewport != hide_render`)"**: Classic polish bug where old backup meshes or Boolean cutters are hidden in the viewport (`H`) but still enabled for final render (`hide_render = False`).

### 2. Smoothing Faceted Edges & Rounding Sharp Corners (Pick by Geometry Type)
Asking an LLM simply to *"smooth the model"* often makes it call destructive vertex smoothing (`bpy.ops.mesh.vertices_smooth()`), which deflates round shapes without adding curvature segments. Specify the exact rounding mechanism instead:

- **Blocky / Polygonal Silhouettes (Head, Cheeks, Tail, Puddle Rim) → *"Catmull-Clark `Subdivision Surface` (`levels=2, render_levels=3`) + `shade_smooth()`"*:**
  - Subdivides straight polygon segments into true curved arcs.
  - **Critical Stack Rule with Outlines:** `Subdivision Surface` **must sit ABOVE** an inverted-hull `Solidify` outline modifier (`Bevel → Subdivision Surface → Solidify`). If `Solidify` sits above `Subdivision`, subdividing collapses or pinches the outline shell.
- **Crisp 90° Edges & Hard Corners (Paws, Nose, Props, Flat Rim) → *"Angle-limited `Bevel` modifier (`limit_method='ANGLE'`, `segments=3–4`, `use_clamp_overlap=True`)"*:**
  - Rounds only corners sharper than `~30°` into soft, light-catching fillets while `use_clamp_overlap = True` prevents tight corners from self-intersecting.
- **Lumpy or Pinched Organic Meshes (Without Shrinking Volume) → *"`Laplacian Smooth` (`LAPLACIANSMOOTH`) or `Corrective Smooth` modifier"*:**
  - Unlike standard `Smooth` (which shrinks spheres/limbs inward), **`Laplacian Smooth`** relaxes uneven vertex spikes while preserving the character's plump overall silhouette.
- **Sharp Bends on 2D/3D Curves & Ribbons (Floor Puddles, Mouths, Whiskers, Piping) → *"`Bezier`/`NURBS` spline conversion (`resolution_u=24+`) or Geometry Nodes `Fillet Curve` (`GeometryNodeFilletCurve`)"*:**
  - Rounds sharp control-point kinks on curves before extrusion/filling so flat puddles and mouth strokes don't show straight polygonal corners.
- **Harsh `V`-Creases Where Separate Limbs Plug Together (Ear-to-Head, Leg-to-Torso) → *"Boolean Union + `Voxel Remesh` + `Smooth`/`Corrective Smooth` (Vinyl-Toy Weld)"*:**
  - Merging core body primitives (excluding crisp face decals like eyes/whiskers) via `Boolean (UNION)` → fine `Voxel Remesh` → `Corrective Smooth` melts harsh part-intersection creases into seamless rounded transitions and eliminates inward `Solidify` outline ticks simultaneously.
- **Shader-Only Micro-Corner Softening (Cycles Only) → *"`Bevel` Shader Node (`ShaderNodeBevel`)"*:**
  - Rounds hard normal corners at render time without adding polygons (note: **Cycles-only**; ignored by EEVEE, so prefer real `Bevel` / `Subdivision` modifiers for EEVEE viewport/renders).

### 3. Prompt Workflow Tricks That Force Thoroughness (Not Guesswork)
1. **"Audit First, Edit Second" (Read-Only Numeric Report):** Require Claude to run a Python inspection script that prints an object-by-object table (`scale`, `world_bbox_min_z`, `distance_to_host_surface`, `modifier_stack_order`, `sharp_dihedral_edge_count`, `hide_viewport vs hide_render`, `poly_count`) *before* changing any geometry.
2. **"Temporary Diagnostic Lighting / Clay Pass":** Dark characters on dark backgrounds hide 80% of normal pinching, sharp corners, seams, and clipping! Have Claude temporarily switch to a bright neutral studio light / Workbench MatCap to inspect edges from 4 angles, then restore the dark night theme at the end.
3. **"4-Angle Orthographic + Close-Up Contact Sheet":** Require renders from **Front**, **Right Profile (`90°`)**, **Back (`180°`)**, and **3/4 Face/Paw Macro Close-Up**. Profile view immediately exposes floating noses/eyes/whiskers and ear-to-head gaps.

### 4. Ready-to-Paste Master Polish, QA & Edge-Smoothing Prompt for Claude
> *"Run a **read-only polish audit** on the entire model before making edits, then fix neglected flaws, smooth faceted edges/sharp corners, and verify from 4 angles:*
> *1. **Programmatic `bpy`/`bmesh` Audit:** Print an object-by-object table checking for **unapplied scale/rotation** (`scale != (1,1,1)`), **`hide_viewport` vs `hide_render` mismatches**, **flipped normals / loose geometry / duplicate vertices**, **sharp dihedral edges (`> 35°`) & low-poly faceted silhouettes**, **modifier stack order** (ensuring `Bevel → Subdivision → Solidify` outline last), **bilateral symmetry drift** on paired parts, **evaluated `min_z` ground-plane contact**, **coplanar `Z-fighting`** on stacked flat layers, and **`closest_point_on_mesh` surface seating** so eyes, nose, mouth, whiskers, and inner ears don't float in profile view.*
> *2. **Smooth Edges & Round Sharp Corners (Without Deflating Volume):** Fix faceted silhouettes (head, limbs, tail, puddle perimeter) using **Catmull-Clark `Subdivision Surface` (`levels=2, render_levels=3`) + `shade_smooth()`** placed **above** `Solidify`; round sharp corners using an **angle-limited `Bevel` modifier (`segments=3, use_clamp_overlap=True`)** (or **`Fillet Curve` / `resolution_u=24+`** on curves/puddles); and use **`Laplacian Smooth`** instead of destructive vertex smooth where localized lumps exist so shapes don't shrink.*
> *3. **4-Angle Diagnostic Check & Final Restore:** Render **Front, Right Profile, Back, and 3/4 Close-Up** under temporary bright diagnostic lighting to verify clean seams, smooth silhouettes, non-dotted whiskers, and notch-free `Solidify` outlines (`use_even_offset=True`), then restore final night-theme lighting/compositor glow and purge orphan datablocks."*

## Important Details / Gotchas
- **Blender `4.1+` removed `mesh.use_auto_smooth`:** Legacy polish scripts written by LLMs often crash with `AttributeError: 'Mesh' object has no attribute 'use_auto_smooth'`. Tell Claude to use `bpy.ops.object.shade_smooth()` + `bpy.ops.object.shade_auto_smooth(angle=...)` (Blender `4.2+` Smooth by Angle modifier) or `shade_smooth_by_angle()` instead.
- **Applying Scale Changes `Solidify` & Curve `bevel_depth` Appearance:** When fixing unapplied object scale (`Ctrl+A → Scale`), existing `Solidify` thicknesses or `Bevel` widths now evaluate in true `1:1` world units—always re-check outline thickness immediately after `transform_apply(scale=True)`.
- **Evaluating World Bounding Boxes Requires `depsgraph`:** Checking raw `obj.bound_box` ignores `Subdivision`, `Solidify`, and `Curve` modifiers. Prompts should ask Claude to inspect the **evaluated dependency-graph mesh** (`obj.evaluated_get(depsgraph)`) for accurate ground contact and intersection checks.

## Sources
- Primary references:
  - Blender 4.x / 5.0 Python API Docs — `bmesh.ops` (`remove_doubles`, `recalc_face_normals`), `mathutils.bvhtree.BVHTree`, `Object.closest_point_on_mesh`, `Object.evaluated_get(depsgraph)`, `bpy.ops.object.shade_auto_smooth`.
- Related vault notes: [[02-Research/Blender-Model-Design-Fundamentals|Blender-Model-Design-Fundamentals]], [[02-Research/Blender-Neon-and-Selective-Emission-Terms|Blender-Neon-and-Selective-Emission-Terms]], [[02-Research/High-Specificity-Prompting-Keywords|High-Specificity-Prompting-Keywords]].

## How This Applies to Mason's Projects
- **JERRY Cat / Companion Final Polish:** Directly catches the exact defects that hide on dark stylized characters—dotted sub-pixel whiskers, profile-view floating nose/mouth/eyes, stacked shadow-puddle `Z-fighting`, and `Solidify` outline notches at ear/neck/limb joints—by forcing Claude out of single-angle dark-render guesswork.
