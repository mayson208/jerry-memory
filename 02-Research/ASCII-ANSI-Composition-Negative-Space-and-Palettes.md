# Calm, readable letter art: dark gaps, steps of light and letter sets

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-27
**Related:** [[ASCII-Art-Mastery-Hub]] · [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]] · [[ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]]
**Asked as:** busy scene noisy ASCII · ASCII colors · ANSI art rules · empty space between shapes · which characters to use

## Answer first
Three rules calm a busy picture. Leave a dark gap about one letter wide on the part behind, never on the part in front. Show light in five steps, not ten, so round shapes get bands instead of speckle. Give built things their own letters (`= I H #`) so walls do not look like petals. Letters on a sign must be single cells, not tiny 3D shapes.

## The dark gap (Asciimuse, in use)
Two shapes of the same colour or brightness melt together even with a line between them: petals turn to mush and nobody sees which one is in front. Darken only the farther surface. Look around each dot in 8 directions, about one letter away. If something there is closer, darken this dot by up to 90 percent.

- `smoothstep(.010, .030, (z - z_neighbour - slope) / z)`: starts at 1 percent depth difference, full at 3 percent.
- Subtract the slope of the surface itself, or tilted walls darken themselves.
- A second look two letters away (3.5 to 7 percent, at three quarters strength) widens the gap for things far in front.
- Ordinary corner shadow (SSAO) darkens both sides and dirties the front edge, so it does not replace this.
- **Not always:** in the plugin's stage the gap closes only the space between letters (`outline=False`), because a blind judge disliked a dark line round everything.

## Steps of light
- A smooth falloff over ten characters makes every neighboring cell switch letters, which looks like TV static. Quantize the light instead. Five weights worked. Ten gave speckle, two or three flattened roses.
- Hold the old step until the light has moved clearly past the border, or letters flicker.
- Dark letters are drawn too, down to a brightness of about .003. With .023, skies and shadows ended in a hard black edge.
- A dark object on black needs one lit side and a rim of light, or only its windows show.

## Letter sets
One ramp for every surface gives water, trees and buildings the same texture. The engine stores a material number in a spare channel, so no extra pass is needed. In use, dim to bright, up to three letters per step:

| Set | Letters |
|---|---|
| `built` | `.` `:` `-` `=` `+=` `I` `H` `H#` `#` `#@` |

Ideas not built yet: leaves `. , ' " v y w Y % @` and water `. ~ - ~ = s o S & @`.

## Busy scenes
- Far buildings: only outlines and a few dots for windows. Keep dense letters and strong color for the front.
- A readable sign needs one cell per letter: place the letters yourself.
- On long walls keep the letter size in steps so rows line up, or bricks turn into speckle.
- Two or three colours for loose things. More looks like confetti.
- Small dark speckle to enrich a surface reads as dirt. Lines that follow the form work.

## Sources
- Asciimuse `docs/decisions/0005` and `0016`, `docs/RECIPE.md`, `src/asciimuse/engine/` (`shaders.py`, `letters.py`), read 2026-12-27
- To look at good hand-made work: [16colo.rs](https://16colo.rs) (ANSI archive), [play.core](https://play.ertdfgcvb.xyz) (Andreas Gysin, text drawn by code)
