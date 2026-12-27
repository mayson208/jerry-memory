# Lighting and paint for a realistic car in Blender

**Topic:** Vehicles: general
**Researched:** 2026-12-27
**Why:** Make a car look photographed. Written for the F40, used for every car and the trailer.
**Related:** [[Ferrari-F40-Modelling-Reference]] · [[Car-Model-Creation-Skill-and-QA-Checklist]] · [[Blender-Dramatic-Character-and-Drop-Lighting]]
**Asked as:** realistic car render · realistic car video · super realistic clip of a car · car trailer · car paint looks wrong · paint less sparkly · glossier paint · make the car look realistic · studio lighting for a car · car reflections

---

## Answer first
A car is a curved mirror. Do not shine lamps at it; give it large soft panels to **reflect**, hard on one long edge and fading on the other. Keep the world nearly black, link those panels to the car only, and light the floor apart. For paint: Coat Weight 1.0, Coat Roughness about 0.015, and very fine, weak flakes. White haze comes from too rough a coat or too much light all around.

What Mason likes: a deep wet shine like a real photo, no soft white haze, and no more red cars.

## Paint
| Setting | Value |
|---|---|
| Roughness of the color | 0.26 to 0.32 |
| Coat Weight / Coat Roughness | 1.0 / 0.012 to 0.025 |
| Coat IOR | 1.5 |
| Flakes or weave | into `Normal`, strength 0.010 to 0.025 |
| Orange peel | into `Coat Normal`, strength about 0.012, half that on luxury paint |
| Factory matte | Coat Roughness 0.26 to 0.32 |

- **Looks like sand or glitter:** the flakes are too big or too strong. Make them smaller, weaken them, and never put them in `Coat Normal`.
- **Looks like stucco:** bump above 0.1.
- **Looks like plastic:** same roughness everywhere and razor-sharp edges. Bevel panel edges 0.8 to 1.5 mm and vary roughness by about 0.03.

## Lights
| Light | Setup |
|---|---|
| Two long panels overhead | 7 x 1.1 m each, 2.5 to 3.2 m high, 0.45 m dark gap between them. Gives two highlights and a dark spine |
| One panel along each side | 6.5 x 0.45 m at door height. Hard upper edge, soft lower edge |
| Wheels | Small low lamps, spread 50 to 65 degrees, linked to the wheels. 3 W was enough on polished metal |
| Floor | Its own spot from above, linked to the floor only |
| Under the car | Narrow strips well inside the sills, or the tires seem to float |

Panels: a plane with Emission, a gradient into its strength, hidden from the camera.

## Floor and render
- Wet asphalt: color `#0A0B0D`, roughness 0.03 in puddles and 0.42 on damp parts, chosen by noise.
- Cycles: 6 to 8 glossy bounces and 8 or more transmission bounces, or lamp covers go black.
- Red turns orange under AgX. Khronos PBR Neutral keeps it true.
- Glow after the render: Fog Glow at threshold 1.0, plus faint streaks at 3.0.

## Checks that caught real faults (F40, 2026-12-22)
- Render each linked group alone from above to see what it really lights.
- Long reflections show every ripple in the body. Smooth the body first (each section moved at most 6 mm).

## Sources
- Measured on Mason's PC: `tools/blender/stage_f40.py` in JERRY's repo. Mason's taste: said while reviewing the cars, 2026-12-22
- Blender manual: [light linking](https://docs.blender.org/manual/en/latest/render/lights/light_linking.html) · [Principled BSDF](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html) · [color management](https://docs.blender.org/manual/en/latest/render/color_management/index.html)
- Panel sizes and wet floor values are starting values
