# Letter art: how to make it good (start here)

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-27
**Related:** [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]] · [[ASCII-ANSI-Composition-Negative-Space-and-Palettes]] · [[ASCII-UI-Filters-and-Professional-Looks]]
**Asked as:** ASCII art quality · professional ASCII art · ASCII art looks bad · ASCII art animation · glowing ASCII · how is ASCII art made · 3D letters animation

## Answer first
Cover a 3D shape with points, keep the nearest one per letter cell, and turn its light into a letter. What made it look good in Asciimuse: lines drawn from depth instead of brightness, a dark gap behind whatever is in front, slashes at their real 63 degrees, five steps of light, strong flat colours and true black. Not worth it: tracking letters in 3D, shape lookup tables, distance-field letters.

## Where to look
| Question | Note |
|---|---|
| Shapes melt together, lines missing | [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]] |
| Picture is noisy or flat, which letters to use | [[ASCII-ANSI-Composition-Negative-Space-and-Palettes]] |
| Letters blurry, glow turns black into grey | [[ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]] |
| Letters should follow the outline of a flat picture | [[ASCII-Shape-Vectors-and-Directional-Crunch]] |
| Flicker, or a video as letters | [[ASCII-Temporal-Coherence-Surface-Flow-and-Anime-VFX]] |
| Looks such as terminal or print | [[ASCII-UI-Filters-and-Professional-Looks]] |
| Hands and faces | [[Drawing-People-in-Code-Hands-and-Faces]] |

How a whole piece is built, with every lesson from the eleven pieces, stands in Asciimuse itself: `docs/RECIPE.md`.

## When it looks wrong
| What you see | Usual cause and fix |
|---|---|
| Petals or walls melt into one blob or mush, and nothing looks in front | No line where depth bends, no dark gap on the farther part |
| TV static, a wall of noise, every material the same texture | Too many steps of light and one set of characters for everything: five steps, own letters per material |
| Letters crawl, swim or flicker while the model spins | No hold on the old letter, or random letters chosen by time |
| Letters look painted on glass while the model slides behind | A fixed grid does that. Lay letters on the body instead |
| Random holes | Too few points |
| Letters blurry when small or turning | Font picture too small: 32 x 64 per letter |
| Black turns grey, colors wash out | Faint glow not cut off, light pushed instead of color |

## What we tried in Asciimuse (2026-12-24)
| Idea | Result |
|---|---|
| Lines inside a shape where depth bends or a surface folds | Kept, but only with limits: everywhere, they scratched peonies, bit into neon signs and cut words in the DNA |
| Dark gap about one letter wide on the part behind | Kept, never on the part in front |
| Slashes at their real slope, 63 degrees | Kept |
| Five weights of light instead of ten | Kept. Two or three made roses look flat |
| Own letters for built things | Kept |
| True black instead of `#050507` | Kept |
| Letter strip of 32 x 64 pixels for letters that turn | Kept |
| Following each letter in 3D against flicker | Dropped: only 0 to 2 percent of letters flipped straight back per frame |
| Lookup table for shape matching | Dropped: speed was not the problem |
| Distance-field letters | Dropped: the 32 x 64 strip already reads well at the biggest size |

## How many letters
`Scene(letters=…)`: 0 is 45 x 24, 50 is 135 x 72 (the default), 75 is 216 x 115, 95 is 360 x 192, 100 is 540 x 288 (cells of 2 x 4 pixels, single letters hard to read). Bold and symbolic 20 to 40, one clear object 50 to 70, a full scene 80 to 100.

## The clips Mason liked first
| Piece | Creator | How it seems to be made (seen on screen only) |
|---|---|---|
| Teddy, heart, locket, flower | @buildmeri | tkinter, `render(t, dt)`, lists of sparks and smoke |
| Music box, Santa, trees | @buildmeri | pygame, NumPy grids, 400 to 830 lines a file |
| DNA | @edjonesv | words above 0.86 brightness, bloom at 1/5 and 1/18 size |
| Golden koi | @pythonwsumy | pygame at 60 fps, letters lie along the body, not in a grid |
| Crimson eye | @noahs.tech0 | OpenCV webcam, the palm steers the gaze (hand tracker is a guess) |

First lessons to run: `C:\Users\Rachel\Desktop\Coding\ascii-lab` (letters, donut, heart, Jerry). Too few points leave holes that look like stray outlines, so raise the point count first. If pygame gets slow, draw each letter and color once and reuse the picture.

## Sources
- Our own tests: Asciimuse `docs/decisions/0004` and `0005`, checked against `src/asciimuse/engine/` on 2026-12-27
- [Donut math](https://www.a1k0n.net/2011/07/20/donut-math.html): the classic way from 3D points to letters
- [ASCII characters are not pixels](https://alexharri.com/blog/ascii-rendering)
- [p5.js edge detection renderer](https://github.com/humanbydefinition/p5js-edge-detection-ascii-renderer)
- [Inigo Quilez, distance functions](https://iquilezles.org/articles/distfunctions): building and blending shapes
