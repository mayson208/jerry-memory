# Blender 3D Model Design Fundamentals

**Topic:** Blender: models, animation & light
**Researched:** 2026-12-22
**Why:** Building a structured surface-level foundation in Blender 3D modeling, topology, modifier pipelines, and render engines to support procedural effects and AI-assisted (`bpy` / MCP) 3D workflows.
**Related:** [[Blender-Effects-and-Prompting-Workflows]] · [[High-Specificity-Prompting-Keywords]]
**Asked as:** start modeling in Blender · clean topology · modifier order · quads · model for a game

---

## Summary
Clean Blender models rely on five foundational layers working in order: **applied object transforms**, **quad-based mesh topology**, a **top-to-bottom non-destructive modifier stack**, **consistent coordinate spaces** for materials, and choosing the right **render engine** (EEVEE vs. Cycles). Most "broken" shaders, bevels, and procedural effects trace back to unapplied object scale, inverted normals, or misordered modifiers rather than bad lighting.

## Key Findings

### 1. Mesh Topology (Quads, Tris, N-Gons, and Edge Flow)
- **Quads (4-sided faces):** Standard target for modeling. Quads subdivide cleanly with Catmull-Clark (`Subdivision Surface`), give predictable edge loops (`Alt+Click`), and deform smoothly when rigged or displaced.
- **Tris (3-sided) & N-Gons (5+ sides):** Fine on completely flat, non-deforming hard-surface caps (especially when paired with *Weighted Normals*), because GPUs triangulate all meshes at render time anyway. Avoid N-gons across curved or subdividing surfaces — they cause pinching and shading ripples.
- **Edge Flow & Poles:** Edge loops should follow mechanical panel seams or organic contours. Vertices where 3 or 5+ edges meet (**poles**) redirect edge flow; keep 5-poles (`E-poles`) and 3-poles (`N-poles`) on flat areas away from sharp curved highlights.
- **Support Loops vs. Creases:** When using Subdivision Surface, crisp mechanical corners are held either by adding tight **support loops** (`Ctrl+R`), a **Bevel modifier** above Subdiv, or **Edge Creases** (`Shift+E`).

### 2. Non-Destructive Modifier Stack Order
Blender evaluates modifiers **top-to-bottom** (Blender Manual, *Modifiers Introduction*). Swapping two modifiers changes the output geometry completely:
1. **Mirror** *(top)* — Models half the asset symmetrically; enable *Clipping* so center-seam vertices weld cleanly.
2. **Boolean / Solidify** — Structural cutouts or wall thickness before edge treatment.
3. **Bevel** — Adds micro-chamfers that catch specular highlights (real-world objects almost never have infinitely sharp 90° edges). Set *Limit Method → Angle* (typically `30°`) so flat coplanar faces aren't beveled.
4. **Subdivision Surface** — Smooths and divides geometry *after* Bevel holds the sharp edges. *(Putting Subdiv above Bevel rounds the whole mesh into a blob first.)*
5. **Weighted Normal** *(bottom of hard-surface stacks)* — Fixes shading gradients caused by bevels/booleans without adding extra polygons.

### 3. Coordinate Spaces for Procedural Design (UV vs. Object vs. Generated)
In the Shader Editor, the **Texture Coordinate** node dictates how textures wrap onto a model:
- **Object coordinates:** Uses unit scale anchored to the object's origin. Best default for **procedural 3D noises** (*Noise*, *Voronoi*, *Wave*) because pattern density stays uniform regardless of mesh stretching — no UV unwrapping required.
- **Generated coordinates:** Normalized `0.0 → 1.0` bounding box of the mesh. stretches if the model is long on one axis, useful for top-to-bottom vertical gradients (`Separate XYZ → Z`).
- **UV coordinates:** Required for 2D image textures, hand-painted details, decals, or exporting baked PBR maps (`Base Color`, `Roughness`, `Normal`) to game/UI engines.

### 4. EEVEE (Next) vs. Cycles
- **EEVEE (rewritten in Blender 4.2+ as "EEVEE Next"):** Rasterized real-time engine with screen-space/raytraced reflections and fast iteration. Ideal for stylized assets, sci-fi HUD/hologram loops, motion graphics, and quick turntable previews.
- **Cycles:** Physically based path tracer computing true multi-bounce light transport, caustics, refractive glass, and accurate volumetric scattering, at higher GPU/CPU render time per frame.

## Important Details / Gotchas
- **Unapplied Scale (`Ctrl+A → Scale`) is #1 beginner bug:** Scaling an object in *Object Mode* instead of *Edit Mode* leaves non-uniform scale (e.g., `(1.0, 1.0, 4.2)`). Bevels become stretched ovals, procedural `Object` textures warp, and Geometry Nodes distances miscalculate. Always verify object scale is `(1.0, 1.0, 1.0)`.
- **Flipped Face Normals:** Inside-out faces break Boolean operations, Glass IOR refraction, and Subsurface Scattering. Enable *Viewport Overlays → Face Orientation* (blue = outside, red = flipped inside) and fix with `Alt+N → Recalculate Outside` in Edit Mode.
- **Shade Smooth + Auto Smooth:** Raw low/mid-poly meshes look faceted (*Shade Flat*). Apply *Shade Smooth* (or *Shade Auto Smooth* modifier in Blender 4.1+, where Auto Smooth moved from Mesh Data properties into a Geometry Nodes-backed modifier asset).

## Sources
- Primary references: Blender 4.x / 5.0 Reference Manual — *Modeling → Meshes → Structure & Normals*, *Modifiers → Introduction*, *Shader Nodes → Input → Texture Coordinate*, and *Render → EEVEE & Cycles* (`docs.blender.org/manual/en/latest/`).
- Related vault notes: [[02-Research/Blender-Effects-and-Prompting-Workflows|Blender-Effects-and-Prompting-Workflows]], [[02-Research/High-Specificity-Prompting-Keywords|High-Specificity-Prompting-Keywords]].

## How This Applies to Mason's Projects
- **3D UI Assets for JERRY (`JERRYBOT`):** If you ever replace or upgrade JERRY's 2D PyQt5 orb animation (`main.py`) with pre-rendered transparent PNG sequences/WebM loops from Blender (*Film → Transparent* enabled), clean quad sphere/icosphere topology + non-destructive modifiers let you iterate styles without remodeling.
- **Better AI Prompting Baseline:** Knowing exact pipeline terms (*"apply scale, Angle-limited Bevel above Subdiv, Object-coordinate mapping, Film Transparent RGBA"*) lets you direct Claude or Blender MCP in one shot instead of debugging warped geometry.
