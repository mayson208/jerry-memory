# Light from a screen you only see from behind

**Topic:** Blender: models, animation & light
**Researched:** 2026-12-27
**Why:** JERRY's monitors and phone face JERRY, not the camera. The light has to show that the screen is on.
**Related:** [[Blender-Neon-and-Selective-Emission-Terms]] · [[Blender-Dramatic-Character-and-Drop-Lighting]]
**Asked as:** light from a monitor · screen glow on the face · computer screen light · light from a phone screen · old CRT monitor glow

---

## Answer first

Show the screen by what it lights: the face, the paws and the desk in front of it. Add a faint beam of light in the air and a thin glow around the frame, and keep the back of the screen dark. In three.js, use a **SpotLight**. `RectAreaLight` looks like the obvious choice, but it only works on physical materials, and JERRY's toon materials get nothing from it.

## In three.js (JERRY's room)

1. **Light:** a SpotLight 5 to 10 mm in front of the screen, pointing away from it. Angle 0.85 to 1.1, penumbra 0.9, decay 1.5 to 2.
2. **Beam:** an open four-sided cone with no ends, `AdditiveBlending`, `depthWrite: false`. Fade it from 0.28 at the screen to 0 at the end, and fade it where it is seen from the side, or it looks like solid glass.
3. **Frame:** a thin glowing strip that peeks out 1 to 2 mm behind the edge.
4. **Desk:** a soft additive patch in front of the screen.
5. **Life:** change the brightness by 5 to 8% on two slow waves, as if a page is scrolling.

Keep the back of the screen at `#0a0d18` to `#14192b`.

## In Blender

- A glowing screen face (strength 3 to 8) plus a rectangular area light of the same size. In Cycles, set Spread to 65° to 105° so the light keeps its direction.
- Beam: a small box of Principled Volume around the desk, density 0.02 to 0.05, anisotropy 0.5 to 0.7. Or, for the cartoon look, the same open cone with Emission mixed with Transparent.

## Old CRT in a dark room

- The screen is the strongest light: hot on the face, keys and can, deep shadow behind the head, a weak purple rim from the window.
- Break up the beam with moving smoke noise, or it looks like a hologram.
- Light the inner plastic lip around the glass, keep the outer case dark.
- Slight flicker and faint lines near the glass.

## Sources

- [three.js: RectAreaLight](https://threejs.org/docs/pages/RectAreaLight.html), "Only PBR materials are supported", read 2026-12-27
- [Blender manual: area light and Spread](https://docs.blender.org/manual/en/latest/render/lights/light_object.html)
- The numbers are starting values, not measured
