# Looks for letter art: neon, terminal, words, ink, wave lines

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-27
**Related:** [[ASCII-Art-Mastery-Hub]] · [[ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]] · [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]]
**Asked as:** ASCII filters · ASCII look presets · CRT look · retro terminal look · Risograph look · print look for ASCII

## Answer first
A look is a set of values used while letters are chosen and drawn, not a tint on top. Asciimuse has five: glow, code, terminal, words and ink. Three rules: nothing but letters may light the screen, outlines stay in every look, and letters placed by hand must get the same look values as grid letters, or white letters vanish on cream paper.

## What Asciimuse uses
| Look | Main values |
|---|---|
| `glow` (default) | glow 0.42, cut 0.22, no trails, no dark corners |
| `code` | numbers 1 to 9 over a dim picture, glow 0.10 |
| `terminal` | one colour `#39ff7a`, scan lines 0.35, curve 0.035, trails 0.35, glow 0.5 |
| `words` | fill 0.30, gain 1.3, glow 0.36 |
| `ink` | paper `#f4efe4`, no glow, fill 0.85: shadow and outlines get dense letters, light stays paper |

## Facts for making them more real
- **Green screen:** the usual phosphor (P31, zinc sulfide with copper) peaks at 531 nm and fades within 0.01 to 1 ms, so long trails are artistic, not real.
- Scan lines should close where the light is strong. Darkening everything evenly makes highlights dull.
- **Wave lines (Rutt/Etra):** this old video device bent the beam of the screen by the brightness of the picture. In letters: move each glyph up by its brightness, for grid letters and free letters alike, dim blue in the valleys and near white on the ridges. It gives the old wavy oscilloscope lines, without a backdrop image. Not built.
- **Print:** paper is the light. Turn the light around before choosing letters.
- **Words:** keep outlines as lines and put words only inside. If a space falls on a bright spot, use the next letter, or it looks like a hole.

## Sliders for a look (idea, not built)
Beside the preset buttons: `tone` (contrast and steps of light), `glow` (or ink weight) and `edge` (line strength), each 0 to 100 with 50 as the look's own value, and one key that sets all three back to 50.

## Ideas on the list, not picked
Outlines in their own colour over a flat body (to try first), three to five flat colours, dim echo lines outside the body, bent rows as a look. Per look: steps of light, line strength, letter weight, invert. They stand in Asciimuse's `docs/BACKLOG.md`.

## Sources
- Asciimuse `src/asciimuse/styles.py`, `docs/UI.md` and `docs/BACKLOG.md`, read 2026-12-27
- [Phosphor](https://en.wikipedia.org/wiki/Phosphor) and [Rutt/Etra video synthesizer](https://en.wikipedia.org/wiki/Rutt/Etra_Video_Synthesizer), Wikipedia
