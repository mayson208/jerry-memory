# Lines in letter art: outlines, folds and which slash to use

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-27
**Related:** [[ASCII-Art-Mastery-Hub]] · [[ASCII-ANSI-Composition-Negative-Space-and-Palettes]] · [[ASCII-Temporal-Coherence-Surface-Flow-and-Anime-VFX]]
**Asked as:** petals merge · walls vanish · ASCII edges · ASCII outlines · shapes blend together in ASCII

## Answer first
Find lines from depth and surface direction, not from brightness. Depth that bends finds overlaps without marking tilted flat walls; a change in surface direction finds folds and corners. Let the dots inside each cell vote on where the line lies and which way it runs, using their main axis. Then limit the lines: fade them where they crowd, keep them off bright light, and allow switching them off per object.

## Finding the line (Asciimuse, in use)
For each dot, `z` is its depth and `n` its surface direction. Only the part in front gets the line.

- **Overlap:** `bend = max(left + right, up + down) - 2z`, then `smoothstep(.006, .022, bend / z)`. A tilted flat wall has no bend, so it stays clean.
- **Fold:** `1 - dot(n, neighbour)`, only where depth differs by less than 3 percent, then `0.8 * smoothstep(.25, .6, …)`.
- **Outline:** a cell where the front part covers between 14 and 86 percent of the dots.

## Which way it runs
A line through the middle of a cell has as many dots on both sides, so the average offset is zero and says nothing. Use the main axis of the dots instead:

```glsl
// p = dot position minus the mean position of the line dots, e = line strength
j += e * vec3(p.x*p.x, p.x*p.y, p.y*p.y);
float sure  = length(vec2(j.x-j.z, 2.*j.y)) / max(j.x+j.z, 1e-4);  // 0 = blob, 1 = clean line
float angle = .5 * atan(2.*j.y, j.x-j.z);
```

- Fold the angle to 0 to 90 degrees: above 1.33 rad is `|`, below 0.46 rad is `_`, `-` or `~` by height, the rest is `/` or `\`.
- In a cell twice as high as wide, the slash of the font stands at about 63 degrees, not 45. With 45, slashes come out at the wrong angles.

Lines vanish when an edge is only looked for against the empty background: overlapping petals at nearly the same depth fill the whole cell, so nothing is found.

## Limits that were needed
Without them lines scratched soft folds, bit into neon signs and cut words. A line inside a shape is drawn only when all of this holds:
- it is not already an outline, and the cell is not bright (`lum < .8`)
- `sure > .55`, and the 32 dots hold more than 3.4 but less than 15 of line strength
- the neighbourhood is less than 23 percent lines (27 if the cell had a line one frame ago, so it does not flicker)
- the object has not set `inner = False`

## The other known way: Acerola's shader
`AcerolaFX_ASCII` works on a finished picture, so it fits games and video. Values from its source:
- difference of two blurs: sigma 2, second blur 1.6 times wider, threshold 0.005; depth and normals can be added
- Sobel direction for every pixel, then a vote in each 8 x 8 cell; at least 8 of 64 pixels must agree
- `|` within 0.05 and `-` within 0.05 of a half turn, everything between is a slash

## For video or noisy pictures (not tried by us)
Blur the three products `gx*gx, gx*gy, gy*gy` instead of the slope itself: opposite sides of a thin line then add up instead of cancelling out. This is the basis of Coherent Line Drawing, and XDoG builds on it.

## Sources
- Asciimuse `docs/decisions/0005` and `src/asciimuse/engine/shaders.py`, read 2026-12-27
- [AcerolaFX_ASCII.fx](https://github.com/GarrettGunnell/AcerolaFX/blob/main/Shaders/AcerolaFX_ASCII.fx)
- Kang, Lee, Chui, *Coherent line drawing*, 2007: https://doi.org/10.1145/1274871.1274878
- *XDoG: an extended difference-of-Gaussians compendium*, 2012: https://doi.org/10.1016/j.cag.2012.03.004
