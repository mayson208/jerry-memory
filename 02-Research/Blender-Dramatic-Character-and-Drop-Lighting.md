# Dramatic light on a dark character or product

**Topic:** Blender: models, animation & light
**Researched:** 2026-12-27
**Why:** A black cat or a dark car goes gray under normal studio light. This keeps it black and still shows the shape.
**Related:** [[Blender-Neon-and-Selective-Emission-Terms]] · [[Occluded-Screen-Spill-and-Volumetric-Monitor-Lighting]] · [[Automotive-CGI-and-Ferrari-F40-Lighting]]
**Asked as:** dramatic lighting · rim light · stage lighting for a character · product reveal lighting · drop lighting · light-linked rig

---

## Answer first

Do not add more front light to a dark model. Show its shape with thin highlights from two lights behind it, one on each side and in different colors. Use **light linking** so those lights hit only the model and never the floor; then they can be 3 to 5 times stronger. Add one tight spot straight from above, and a soft light from below for a reveal. Tiny lights next to glowing eyes give real glints.

## Material for a black character

| Setting | Start with | Why |
|---|---|---|
| Base color | `#08090C` to `#12151C` | Stays black |
| Roughness | 0.32 to 0.42 | Soft roll-off |
| Coat Weight / Coat Roughness | 0.20 to 0.35 / 0.08 to 0.14 | A sharp thin highlight |
| Sheen Weight | 0.30 to 0.50, tinted blue | A velvet edge on fur |

## The lights

| Light | Setup |
|---|---|
| Two rims | 125° to 145° behind the model, one high, one low, linked to the model only |
| From above | Spot, 28° to 40° wide, blend 0.65 to 0.85 |
| Visible beam | A cone with Volume Scatter, density 0.015 to 0.03, anisotropy 0.45 to 0.65 |
| From below | A disc area light just above the floor, facing up, linked to the model |
| Wet floor | Roughness 0.04 to 0.10 with weak noise bumps, ray tracing on |
| Eye glints | Point lights, 3 to 5 cm, short range, with the eye itself left out of the shadows |

## Traps

- Light linking: `obj.light_linking.receiver_collection`. Cycles has it since 4.0, EEVEE only since 4.3.
- A fog box around the whole scene turns black into gray, and fills a see-through background. Use a small cone around the beam.
- In Cycles, put each light in its own Light Group, and you can change color and strength after the render.
- A pattern on the light in EEVEE: a small plane with holes in front of the spot, visible to shadows only.

## Sources

- Light linking and Glare are used in `tools/blender/stage_f40.py` in JERRY's repo. The other numbers are starting values, not measured
- Blender manual: [light linking](https://docs.blender.org/manual/en/latest/render/lights/light_linking.html) · [Principled BSDF](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html) · [light linking in EEVEE, 4.3](https://developer.blender.org/docs/release_notes/4.3/eevee/)
