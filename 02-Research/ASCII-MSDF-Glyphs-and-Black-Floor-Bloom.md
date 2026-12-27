# Sharp letters and glow that keeps black black

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-27
**Related:** [[ASCII-Art-Mastery-Hub]] · [[ASCII-UI-Filters-and-Professional-Looks]] · [[Blender-Neon-and-Selective-Emission-Terms]]
**Asked as:** crisp small letters · glow on pure black · rotated letters blurry · font atlas · glow looks foggy

## Answer first
For letters that turn or grow, draw the font once at 32 x 64 pixels per letter: in Asciimuse that was sharp enough, and distance fields were not needed. For glow, cut faint light off before adding it, because screen brightness lifts it: 1 percent of light shows as about 12 percent grey. Make bright strokes white in the middle and keep the colour at the edge.

## Glow (Asciimuse, in use)
- Cut before blurring: `s *= smoothstep(cut*.3, cut*1.6, light)`. In the `glow` look `cut = 0.22` and strength `0.42`, with no trails.
- Black is `#000000`. `#050507` was visible as a grey sheet.
- Push the colour, not only the light: 1.30 times more saturated, then mix toward white only for the very brightest (up to 55 percent) and for lines (22 percent inside, 42 percent on outlines).
- Fiery things turn pale fast, because edge, light and glow add up. Keep their sum under about .6 and end the colours in gold, not cream.

## Distance-field letters (known, not needed so far)
Worth it only if letters must stay sharp at very different sizes from one picture. A single-channel field rounds corners; the three-channel kind (MSDF) keeps them.

- Make it: `msdfgen msdf -font arialbd.ttf 'M' -o m.png -dimensions 32 32 -pxrange 4 -autoframe`
- Draw it: `opacity = clamp(screenPxRange * (median(r,g,b) - .5) + .5, 0., 1.)`
- `screenPxRange` must never be below 1; below 2, smooth edges probably fail. So tiny letters need a wide range.

## Sources
- Asciimuse `docs/decisions/0005`, `docs/RECIPE.md`, `src/asciimuse/styles.py` and `engine/shaders.py`, read 2026-12-27
- [msdfgen](https://github.com/Chlumsky/msdfgen), Viktor Chlumský: commands, shader and limits
