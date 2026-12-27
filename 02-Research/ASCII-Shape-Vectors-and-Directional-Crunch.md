# Picking letters by their shape

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-27
**Related:** [[ASCII-Art-Mastery-Hub]] · [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]] · [[ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]]
**Asked as:** sharper ASCII letters · ASCII looks blurry · pick the right character · letters follow the shape

## Answer first
Measure how full each letter is in six overlapping circles (two columns, three rows, slightly shifted), measure the picture the same way, and take the nearest letter. Then raise contrast twice: inside the cell, and against the cells around it, which removes stair steps along edges. Use it for flat pictures and photos. Asciimuse's `glow` look does not need it: there, lines come from depth.

## How (Alex Harri)
1. **Six circles:** left ones a little lower, right ones a little higher, and large enough to cover the gaps. Divide by the highest value in each position over the whole alphabet.
2. **Contrast inside the cell:** divide the six numbers by their own maximum, raise to a power, multiply back. Dark parts fall away, the brightest stays, so a half-lit cell gets a corner letter and not a mushy `+` or `#`. Subtracting the average (`tone + (L - mean) * sharp`) lifts the dark half and does the opposite.
3. **Contrast with the neighbours:** ten more circles just outside the cell. For each inner circle take the brightest nearby outer one, and do step 2 with that as the maximum. A cell that only touches a bright shape then becomes empty instead of showing little dots around the edges.
4. **Speed:** round each number to 5 bits, pack all six into one 30-bit key and remember the answer. Collecting the samples was the slow part, so that moved to the graphics card.

With 3 bits per number there are 8^6 = 262,144 keys, exactly a 512 x 512 texture, so the shader can look the letter up in one read instead of looping over 95 glyphs. That is arithmetic, not something we built: Asciimuse dropped it because its other looks were already fast enough.

## Asciimuse's own version
The looks other than `glow` compare a 4 x 8 grid per cell with every letter, add a small penalty for wrong overall weight, and keep the old letter unless the new one is clearly better (`hold` 0.012), which stops flicker.

## What people do by hand
Hand-made letter art follows lines, not brightness: that is the finding behind *Structure-based ASCII Art*. So a faint line still gets a full `/`, and its colour carries the darkness.

## Sources
- [ASCII characters are not pixels](https://alexharri.com/blog/ascii-rendering), Alex Harri, read 2026-12-27
- Xu, Zhang, Wong, *Structure-based ASCII Art*, SIGGRAPH 2010: https://doi.org/10.1145/1833349.1778789
- Asciimuse `docs/decisions/0005` and `src/asciimuse/engine/shaders.py`
