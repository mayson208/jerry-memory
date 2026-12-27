# Animating a character in Blender without a full rig

**Topic:** Blender: models, animation & light
**Researched:** 2026-12-27
**Why:** Pick the lightest way to move each part of JERRY or another stylized character, and keep the loop smooth.
**Related:** [[Blender-Version-Traps-and-Unity-Export]] · [[Blender-Model-QA-and-Polish-Prompting]]
**Asked as:** animate the character · make an animation · start on animations · animation state · rig the model · walk cycle · idle loop · keyframes · legs move wrong

---

## Answer first

Use the lightest tool for each part: turn whole parts on their joint for the head and ears, shape keys for eyes and mouth, a chain of 3 or 4 bones for the tail, and a formula for glow. Set the pivot at the joint before turning anything. Give every part its own timing, because parts on the same wave look like a robot. A loop is smooth only if every wave fits a whole number of times into its length.

## Which tool for which part

| Tool | For | Watch out |
|---|---|---|
| Parts parented to parts, turned on their pivot | Head tilt, ear twitch, breathing | A pivot left at the world center swings the part through the room |
| Shape keys | Blink, squint, mouth, whole poses such as JERRY's sit | Same mesh and same point order in every shape |
| Bones and weights | Tail, bending body, stepping paws | Weights take the most time |
| Formula (driver) | Glow that pulses, drifting dust | Must fit the loop length |

## Rules that make it look alive

- **Loop:** use `progress = (frame - start) / (end - start + 1)` and turn it into 0 to 2π. The last frame then flows into the first with no double frame.
- **Driver in a 120-frame loop:** `base + amp * sin((frame - 1) / 120 * 2 * pi)`. A plain `sin(frame * 0.1)` jumps at the end.
- **Tail:** each bone runs 0.4 to 0.6 rad behind the one before it, so the wave travels to the tip.
- **Quick and rare on top of slow and steady:** breathing never stops; a blink or ear flick takes 5 to 8 frames, then nothing for a while. Never on both sides at the same time.
- **One action per state** (idle, working, sleeping), not one long timeline.

The frame counts and the tail delay are starting values, not measured on JERRY.

## Traps

- **Order of modifiers with an outline shell:** Armature, then Subdivision, then Solidify. The outline is made last, around the bent shape.
- **`action.fcurves` is gone in Blender 5.** `keyframe_insert` works in every version.
- **Going to the room (.glb):** bones and shape keys come along. Compositor glow and unapplied node effects do not, so glow has to be made again in three.js.
- **Going to a see-through video:** soft glow over an empty background gets cut off in a normal PNG. Render it on a dark background instead.

## Sources

- Blender 5.0 release notes, [Python: the old action API is removed](https://developer.blender.org/docs/release_notes/5.0/python_api/)
- [Blender manual: shape keys](https://docs.blender.org/manual/en/latest/animation/shape_keys/index.html) · [glTF export](https://docs.blender.org/manual/en/4.2/addons/import_export/scene_gltf2.html)
- Overlapping motion and follow-through: Johnston and Thomas, *The Illusion of Life* (1981)
