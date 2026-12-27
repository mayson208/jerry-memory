# Drawing people in code: hands and faces

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-24
**Related:** [[ASCII-Art-Mastery-Hub]] · [[ASCII-Animation-in-Python]]
**Asked as:** draw a hand · draw a face · face and hand · anime face in code · fingers look wrong

## Answer first
Build a hand from capsules around the bones, melted together, with knuckles on an arc and each finger bending around parallel axes. From the side, an eye is a wedge with a round front, not an almond. Two tones, a warm dark line, a bright rim and a cool light from below do more than extra detail.

2026-12-24, for Asciimuse. Search summaries read, not the full tutorials. What was built from it was checked by eye at full size.

## From the sources
- Fingers have three bones, the thumb two, and each is smaller than the one before. The knuckles lie on an arc. All joints of one finger turn around parallel axes, or it looks broken ([Tuts+](https://design.tutsplus.com/tutorials/human-anatomy-fundamentals-how-to-draw-hands--cms-21440), [Clip Studio](https://tips.clip-studio.com/en-us/articles/8230)).
- The ear is about a quarter of the face high, between the top of the eyes and the bottom of the nose ([Anime Outline](https://www.animeoutline.com/how-to-draw-anime-female-face-3-4-view/)).
- Anime games shade a face from a hand-made shadow map, because the exact shape of a face gives ugly shadows ([Anime Shading Plus](https://erichu33.github.io/ASPDocs/en/articles/face-shadow-map-creation-and-baking-workflow.html)).
- The slope of a distance field gives the direction of a surface ([Wikipedia](https://en.wikipedia.org/wiki/Signed_distance_function)).

## What worked for us
- Hand: capsules around bones, melted with a smooth minimum, traced once from the front. Knuckles bulge too much unless the palm ends a little thinner than the finger begins.
- Bends that read as pointing from the back of the hand: index about 0, the others 38 to 50, then 90 to 95, then 45 to 50 degrees, and the hand rolled 14 degrees so the thumb shows.
- Face from the side: the eye is a wedge with a round front, not an almond. The iris is a narrow ellipse, brightest at the bottom.
- Two tones, a warm dark line, a bright rim and a cool light from below do more than extra detail.
- A sunlit fringe on blue hair turns grey when mixed with cream. Mix it with rose.

## Sources
Linked under "From the sources".
