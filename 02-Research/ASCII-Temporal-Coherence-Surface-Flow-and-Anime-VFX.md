# Letter art in motion: flicker, letters on a body, video clips

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-27
**Related:** [[ASCII-Art-Mastery-Hub]] · [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]] · [[ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]]
**Asked as:** anime fight clip · turn a video into ASCII · ASCII flicker · letters swim · optical flow · letters stick to the surface

## Answer first
Against flicker, let each cell keep its old letter until the light has moved clearly past the next step. That was enough in Asciimuse: tracking letters in 3D gained almost nothing (0 to 2 percent of letters flipped straight back per frame). For living things, take letters off the grid and lay them along the body. For video, clean the frames first; that part is planned, not tried.

## Flicker (Asciimuse, in use)
- Keep the old step of light unless the new one differs by more than one step plus `hold`.
- Lines get two limits: harder to appear than to stay (for example 3.4 and 2.6 of line strength).
- Pick random letters from the cell or from the thing itself, never from time.

Letters that look painted on the glass while the model slides behind them (the "shower-door effect") come from choosing letters by screen position. Letters laid on the body, below, do not do it. Reading the old letter at the place where the surface was one frame ago also works, but was not worth it here.

## Letters on a body
- Place letters on the surface and turn each one along the body or the wind.
- Bend only the spine and let every letter blend between its two nearest pieces. Hung on one piece, bends tear into stripes.
- Things that lie on each other like cards, such as petals, need one depth for the whole thing, not one per letter, or they hide parts of themselves.
- A surface seen almost from the side needs more slack before it counts as hidden, or a turning model falls apart.
- To turn one shape into another made of the same letters, sort both by height and then by angle: letters move in streams instead of dust.

## Clips into letters (plan, nothing tested)
Fight clips come after version 1 of Asciimuse. Its own plan is `docs/PLAN.md`, part 5. Order of steps:
1. Smooth colour areas but keep outlines (bilateral filter), so the background stops crawling. Push dark backgrounds to black and make the characters more colorful, so fighters do not disappear into it.
2. Take the drawn lines with the video method in [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]].
3. Move the old letters along with the picture (optical flow, for example Farneback in OpenCV) before comparing.
4. Add our own effects on the hits: impact frame, slash, ring, sparks.

Two fixed limits: no more than three flashes a second, and copyrighted clips are never published.

## Sources
- Asciimuse `docs/decisions/0005`, `docs/RECIPE.md`, `docs/PLAN.md` and `engine/shaders.py`, read 2026-12-27
- Kang, Lee, Chui, *Coherent line drawing*, 2007: https://doi.org/10.1145/1274871.1274878
