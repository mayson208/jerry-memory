# Glowing 3D ASCII animation in Python

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-23
**Related:** [[ASCII-Art-Mastery-Hub]] · [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]] · [[ASCII-Shape-Vectors-and-Directional-Crunch]] · [[ASCII-ANSI-Composition-Negative-Space-and-Palettes]]
**Asked as:** ASCII art animation · glowing ASCII · ASCII with a Python script · how is ASCII art made · 3D letters animation

## Answer first
Cover a 3D shape with thousands of points, rotate them, flatten them to a grid of letter cells, keep the nearest point in each cell, turn its light into a letter from a ramp such as `.:-=+*%#@`, then add glow. Start from the runnable lessons in `C:\Users\Rachel\Desktop\Coding\ascii-lab`.

How the TikTok ASCII art Mason saved is made, and how to learn it. Runnable lessons: `C:\Users\Rachel\Desktop\Coding\ascii-lab` (private repo `mayson208/ascii-lab`).

## The recipe
1. **Points:** cover a 3D shape with thousands of points from a formula. Each has a normal, an arrow pointing out of the surface.
2. **Move:** rotate them a little every frame.
3. **Project:** flatten to a grid of letter cells. Cells are taller than wide, so correct for that.
4. **Depth:** where points share a cell, keep the nearest (z-buffer).
5. **Light:** normal dot light direction gives brightness.
6. **Letter:** brightness picks from a ramp such as `.:-=+*%#@`. Outlines use `- | / \`. The brightest cells can spell a message.
7. **Glow:** shrink the picture, enlarge it, add it on top (bloom).
8. **Extras:** glitch letters on arrival, sparks, stars, mouse or hand control.

## What the references show
| Piece | Creator | Seen in the picture or video |
|---|---|---|
| Teddy, blue heart, locket, Krizantem flower | @buildmeri | Feather window icon, so tkinter. `render(t, dt)`, lists of sparks and smoke |
| Music box, Santa, trees, snowman | @buildmeri | pygame window icon. NumPy grids in the Santa code. About 400 to 830 lines a file |
| DNA | @edjonesv | `engine.py` says "points in, glowing ASCII out"; run from a `code-art-pack`. A second file, `bloom3d.py`, shows steps 4 to 8: `rasterize`, `edge_chars`, ramp, message above 0.86 brightness, glitch, bloom at 1/5 and 1/18 size |
| Golden koi | @pythonwsumy | pygame, 60 fps, separate glow layer, sine waves for water and swimming. Letters follow the body instead of a fixed grid |
| Crimson eye | @noahs.tech0 | OpenCV webcam; the average of palm landmarks steers the gaze. 21 landmarks fits MediaPipe Hands (inferred, import not visible) |

The source code itself is not available here; only what is readable on screen was used. `glow.py` is our own code.

## Learning order
1. `1_letters.py`: brightness to letters. 2. `2_donut.py`: 3D. 3. `3_heart.py`: own formula and words. 4. `4_jerry.py`: a character from parts.
5. Own piece. 6. Hand control with OpenCV and MediaPipe. 7. Shape-aware letters, or the GPU for more detail.

## Best reading
- [Donut math](https://www.a1k0n.net/2011/07/20/donut-math.html): the classic explanation of steps 1 to 6
- [ASCII characters are not pixels](https://alexharri.com/blog/ascii-rendering): sharper edges by matching letter shapes
- [Shape-aware ASCII in Three.js](https://tympanus.net/codrops/2026/09/04/beyond-the-luminance-ramp-a-shape-aware-ascii-renderer-in-three-js/): the same on the GPU
- [Inigo Quilez, distance functions](https://iquilezles.org/articles/distfunctions): another way to build and blend shapes

## Lessons learned building it
- Too few points leave holes, and holes look like stray outlines. Raise the point count first.
- Drawing letters is slow: render each letter and colour once and reuse it. Rounding colours helps reuse.

## Glowing letter art: what makes it work (2026-12-23)
- One bright object on pure black, 135 to 180 letters across, so each letter can be read.
- Find edges from depth, not from brightness, and draw them with `/ \ | _ -`. Pick all other letters by brightness.
- Strong flat colour per part. Take faint bloom away, or black turns to haze.
- Sources: https://alexharri.com/blog/ascii-rendering , https://github.com/humanbydefinition/p5js-edge-detection-ascii-renderer , https://docs.rs/crate/ascii-typographer/latest

## Deep-Dive Web: Professional ASCII & Textmode Mastery
- [[02-Research/ASCII-Art-Mastery-Hub|ASCII-Art-Mastery-Hub]] — 25-year lineage of veteran ASCII/ANSI/demoscene masters and the 5-pillar GPU upgrade playbook
- [[02-Research/ASCII-Edge-Extraction-DoG-Sobel-and-ETF|ASCII-Edge-Extraction-DoG-Sobel-and-ETF]] — multi-buffer depth/normal/XDoG edges, Sobel 4-bin cell voting (`AcerolaFX_ASCII`), and Edge Tangent Flow
- [[02-Research/ASCII-Shape-Vectors-and-Directional-Crunch|ASCII-Shape-Vectors-and-Directional-Crunch]] — Alex Harri 6D shape vectors, external neighbor crunch, and `512×512` `O(1)` GPU LUTs
- [[02-Research/ASCII-ANSI-Composition-Negative-Space-and-Palettes|ASCII-ANSI-Composition-Negative-Space-and-Palettes]] — Roy/SAC & *Stone Story* "black moats", 3-stop value grouping, and semantic material ramps
- [[02-Research/ASCII-MSDF-Glyphs-and-Black-Floor-Bloom|ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]] — SDF/MSDF razor-sharp glyphs at any angle/size and white-core neon bloom without gray haze
- [[02-Research/ASCII-Temporal-Coherence-Surface-Flow-and-Anime-VFX|ASCII-Temporal-Coherence-Surface-Flow-and-Anime-VFX]] — `prev_vp` 3D motion reprojection, Ghibli streamline letters, and anime fight clip impact frames

## Sources
Linked under "What the references show" and "Best reading".
