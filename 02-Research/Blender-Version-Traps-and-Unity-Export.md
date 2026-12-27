# Blender 5.3 scripts: what old code gets wrong, and painted models into Unity

**Topic:** Blender: models, animation & light
**Researched:** 2026-12-27
**Why:** AI helpers write Blender 3 code by habit. These are the changes that break it on the version installed here, plus the export that worked.
**Related:** [[Blender-Animation-Fundamentals-and-Prompting]] · [[Blender-Neon-and-Selective-Emission-Terms]] · [[Map-Small-Details-and-Prop-Placement]]
**Asked as:** Blender script error · bpy attribute error · Blender 5 API changes · export from Blender to Unity · bake textures in Blender · painted look without outlines · model turned around in Unity · glow not working in Unity

---

## Answer first

Say "Blender 5.3" in the first line of a request, and look sockets up by name, never by number. The usual breaks: `action.fcurves`, `scene.node_tree`, `use_auto_smooth`, `eevee.use_bloom` and `glare_type` are gone, and the engine is called `BLENDER_EEVEE` again. For Unity: bake through Emission, export FBX with forward `-Z` and up `Y`, then turn the object 180 degrees.

## What changed

| Old code | Since | Use now |
|---|---|---|
| `inputs["Emission"]`, `"Clearcoat"`, `"Sheen"`, `"Transmission"` | 4.0 | `"Emission Color"` + `"Emission Strength"`, `"Coat Weight"`, `"Sheen Weight"`, `"Transmission Weight"` |
| `node_group.inputs.new(...)` | 4.0 | `tree.interface.new_socket(name=, in_out=, socket_type=)` |
| `mesh.use_auto_smooth` | 4.1 | `bpy.ops.object.shade_auto_smooth(angle=...)` |
| `scene.eevee.use_bloom` | 4.2 | A Glare node in the compositor |
| `action.fcurves`, `action.groups` | gone in 5.0 | `obj.keyframe_insert(...)`, or `anim_utils.action_ensure_channelbag_for_slot(action, slot).fcurves` |
| `scene.node_tree`, the Composite node | gone in 5.0 | A `CompositorNodeTree` in `scene.compositing_node_group`, ending in a Group Output |
| `glare.glare_type = 'FOG_GLOW'` | gone in 5.0 | `glare.inputs["Type"].default_value = "Fog Glow"` |
| `BLENDER_EEVEE_NEXT` | gone in 5.0 | `BLENDER_EEVEE` |
| `file_output.file_slots` | gone in 5.0 | `file_output.file_output_items` |
| `material.use_nodes = True` | does nothing since 5.0 | Leave it out. It goes away in 6.0 |

Glow that works in 5.3 (from JERRY's `render_jerry.py`):

```python
tree = bpy.data.node_groups.new("Bloom", "CompositorNodeTree")
tree.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
layers = tree.nodes.new("CompositorNodeRLayers")
glare = tree.nodes.new("CompositorNodeGlare")
glare.inputs["Type"].default_value = "Fog Glow"
glare.inputs["Threshold"].default_value = 0.9
out = tree.nodes.new("NodeGroupOutput")
tree.links.new(layers.outputs["Image"], glare.inputs["Image"])
tree.links.new(glare.outputs["Image"], out.inputs["Image"])
scene.compositing_node_group = tree
```

## Good habits for a script

- Reuse things by name, so a second run does not leave `Material.001`.
- Sizes and ground contact: measure `obj.evaluated_get(depsgraph)`. The plain `bound_box` ignores modifiers.
- Fog and light shafts: put `Volume Scatter` in a small box or cone around the light, not around the whole scene, or black turns gray.

## Painted models from Blender 5.3 to Unity 6.7

Measured 2026-12-26 on a whole shop corner, built and baked by one script in about 80 seconds.

- **Painted look without outlines:** bend the position with noise, feed it to a smooth Voronoi, and mix three close colors by cell. Add light edges from the `Bevel` node and dirt from `Ambient Occlusion`.
- **Baking:** route each value through an Emission shader and bake `EMIT`. A normal color bake loses the color of metal parts.
- **Boolean cutters need a material**, or the result gets an empty slot that breaks baking.
- **Turned around:** FBX with forward `-Z`, up `Y` and `bake_space_transform` arrives in Unity turned 180 degrees. Turn the object back.
- **Glow switches itself off in Unity 6.7:** set `globalIlluminationFlags` to `RealtimeDirectEmission` before enabling `_EMISSION`. `None` and `BakedEmissive` both lose it.
- **Wet streets:** Unity 6.7's URP has built-in Screen Space Reflection: a renderer feature plus a volume setting. Cut-out paint works on it; see-through paint showed its rectangle.
- **Pillow 9.5 on Mason's PC crashes when it measures text.** Run with `uv run --with pillow==13.0.0`.

## Sources

- Unity section and glow code: measured on Mason's PC, in the movement shooter and JERRY repos
- Blender release notes, Python: [4.0](https://developer.blender.org/docs/release_notes/4.0/python_api/) · [4.1](https://developer.blender.org/docs/release_notes/4.1/python_api/) · [5.0](https://developer.blender.org/docs/release_notes/5.0/python_api/) · [5.0 compositor](https://developer.blender.org/docs/release_notes/5.0/compositor/) · [4.2 EEVEE](https://developer.blender.org/docs/release_notes/4.2/eevee/)
