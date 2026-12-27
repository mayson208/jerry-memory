# Checking and polishing a Blender model before showing it

**Topic:** Blender: models, animation & light
**Researched:** 2026-12-27
**Why:** One pretty picture hides most faults. This is the order of checks and the fix for each fault.
**Related:** [[Car-Model-Creation-Skill-and-QA-Checklist]] · [[Blender-Version-Traps-and-Unity-Export]] · [[Blender-Neon-and-Selective-Emission-Terms]]
**Asked as:** clean up the model · model looks smooth and soft · parts glitch · fix z-fighting · flickering surfaces · decals flicker · parts not connecting · polish the model · edges messed up · flipped normals

---

## Answer first

Measure first, fix second, look last. A script prints a table per part: scale, lowest point, gap to the surface it sits on, loose or flipped faces, and parts hidden in the view but not in the render. Then fix by name, not with "smooth it", which shrinks round shapes. Last, look from the front, side, back and up close in **bright plain light**, because a dark mood picture hides seams and floating parts. The `blender-asset-qa` skill does the measuring.

## Faults and fixes

| What you see | What it is | Fix |
|---|---|---|
| Flat layers flicker | Two surfaces at the same height (z-fighting) | Lift each layer 1 to 3 mm |
| Eyes, nose or badge float when seen from the side | Not seated on the surface | Snap to `closest_point_on_mesh`, or Shrinkwrap, slightly sunk in |
| Feet hover or sink | Lowest point is not at 0 | Measure with modifiers on: `obj.evaluated_get(depsgraph)` |
| Outline or bevel is thick on one side, thin on the other | Scale is not 1 | Apply scale, then set the thickness again |
| Dark patches | Flipped faces | `bmesh.ops.recalc_face_normals`, after merging double points |
| Outline has notches where parts meet | Each part has its own shell | `use_even_offset`, fade the thickness inside the joint, or join the parts |
| Whiskers and wires break into dots | Thinner than about 1.5 pixels | Thicker, no outline on them, 64+ samples |
| Straight bits along a round edge | Too few segments | Subdivision 2 or more, shade smooth |
| Old parts turn up in the render | Hidden in the view only | Compare `hide_viewport` with `hide_render` |
| Left and right do not match | Drift | Compare X positions, turns and sizes in pairs |

## Making edges soft without losing shape

- **Round body:** Subdivision Surface plus shade smooth. It sits **above** the Solidify outline: Bevel, Subdivision, Solidify.
- **Hard corner:** Bevel by angle (30°), 3 segments, clamp overlap on.
- **Lumps:** Laplacian Smooth or Corrective Smooth. Plain Smooth shrinks the shape.
- **Limbs that meet in a sharp V:** Boolean union, a fine Voxel Remesh, then Corrective Smooth. Leave eyes and whiskers out.
- **Curves and puddles:** `resolution_u` 24 or more, or a Fillet Curve node.
- The Bevel **shader** node only works in Cycles, so EEVEE needs real bevels.

## Prompt that works

> Read-only first: print a table per object with scale, lowest point, gap to its host surface, loose and flipped faces, modifier order and hide flags. Then fix what the table shows, naming the fix for each. Then render front, right side, back and one close-up in bright plain light. Put the mood light back at the end.

## Sources

- Scripts that do these checks: the `blender-asset-qa` skill (`qa_check.py`), and `build_jerry.py` and `export_traffic.py` in JERRY's repo
- Blender manual: [Solidify](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/solidify.html) · [Laplacian Smooth](https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/laplacian_smooth.html)
- Sizes in the table (1 to 3 mm, 1.5 pixels, 64 samples) are working values, not from a test
