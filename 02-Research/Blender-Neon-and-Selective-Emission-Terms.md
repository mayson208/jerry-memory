# Neon and glow on one part, one color or the outline of a model

**Topic:** Blender: models, animation & light
**Researched:** 2026-12-27
**Why:** "Make it neon" gives flat bright paint. These are the exact setups for real-looking glow in Blender 5.3.
**Related:** [[Blender-Version-Traps-and-Unity-Export]] · [[Blender-Dramatic-Character-and-Drop-Lighting]] · [[Map-Light-Fixtures-and-Night-Lighting]]
**Asked as:** neon glow · make it glow · neon sign · emission material · bloom on some objects · glowing outline

---

## Answer first

Neon needs three things: something that marks which part glows, a nearly white center with strong color at the edge, and a soft halo added after the render. Keep Emission Strength at 4 to 10. Above about 30, Blender's AgX colors turn the whole strip white. Use the look "AgX - Punchy" to keep the color, make the halo with a Glare node, and keep the parts next to it dark.

## Choosing what glows

| Wanted | Setup |
|---|---|
| A strip or panel line | A shallow groove with its own glowing material. The groove walls catch the light |
| A raised tube | A curve with `bevel_depth` |
| Painted runes, logos, trim | A black and white mask into Emission Strength |
| Soft edge all around | `Layer Weight` (Facing) through a tight Color Ramp into Emission Strength |
| Crisp outline | Solidify with flipped normals, negative thickness, its own glowing material |
| Outline plus inner creases | Grease Pencil Line Art |
| One exact color in a texture | `Vector Math: Distance` to that color, below 0.05 to 0.15, into Emission Strength |
| One color, light and dark shades | Separate Color (HSV): match the hue, **and** saturation above 0.2 |

## Numbers that worked on JERRY

Glare node: Type `Fog Glow`, Threshold 0.9, Strength 2.0, Size 0.9, with view `AgX` and look `AgX - Punchy`. The code is in [[Blender-Version-Traps-and-Unity-Export]].

## Traps

- **Gray counts as red.** Black, gray and white have hue 0, so a hue mask for red lights them up. That is what the saturation limit is for.
- **Outline in Cycles:** it ignores the material's backface setting. Mix Emission with Transparent, using `Geometry: Backfacing`.
- **Outline material:** pure Emission. With a normal shader, strong lights leave gray marks on it.
- **See-through PNG:** the halo over empty background gets cut off. Render on dark, or save OpenEXR.

## Sources

- Glare and color settings: used in `tools/blender/render_jerry.py` in JERRY's repo
- Blender manual: [Glare](https://docs.blender.org/manual/en/latest/compositing/types/filter/glare.html) · [color management](https://docs.blender.org/manual/en/latest/render/color_management/index.html) · [Solidify](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/solidify.html)
- Mask limits and the strength range are working values, not from a test
