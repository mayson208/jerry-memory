# 2026-12-24: Asciimuse, trying the ASCII mastery research

Applied from [[02-Research/ASCII-Art-Mastery-Hub|ASCII-Art-Mastery-Hub]]: inner lines, dark gaps behind overlaps, slash slope correction, fewer light steps, built-material letters, true black.

What the test showed:
- Inner lines everywhere hurt soft folds, glowing signs and readable words. They need a crowding limit, a brightness limit and an off switch per object.
- The main axis of the edge dots in a cell worked for picking line direction, without extra Sobel reads.
- Five weights of light worked better here than two or three.
- 3D reprojection was not worth it: 0 to 2 percent of letters flipped straight back per frame.

- Eye rewritten as one 500-line script that places every letter, nothing behind it. Mason set six clips as the new minimum; only the eye passes so far. Faster letters dial joined.
- New asciimuse test piece: the sea, version 1. Improved again as we learn.
- Asciimuse sea v2. Reworked the figure, raised the character limit and checked the reach in motion. 73 tests passed.
- Asciimuse now runs continuously until stopped. Verified all 11 scenes and kept video export optional.
- Asciimuse step one done: numpy-style Python is traced into one compute program per part. Sea 67 to 5 ms and eye 80 to 11 ms a frame at full detail. Lessons: prepare the programs while opening, and look random values up in a table so they match numpy.
- Asciimuse step two, first part: hand sculpted from bones, face redrawn in profile. Notes in [[02-Research/Drawing-People-in-Code-Hands-and-Faces|Drawing-People-in-Code]].
- Asciimuse: pieces now switch inside the window through a gallery. The sea scene was dropped. Lesson: draw thumbnails in a low-priority second process and cache them by content hash.
- Asciimuse: score sheet and shared toolbox built, with a trial lily made only from the toolbox. Lesson: no measured number ranked the pieces the way the eye does, so measurements only show what differs.
- Bouquet rewritten as one long script (about 650 lines): buds open one by one, a gust takes petals, they land as "for you". 111 tests, slowest frame 12.6 ms. Next: Mason's verdict, then the recipe page.
- Asciimuse: recipe page written, and the blue flower rebuilt by it: seeds become stars that draw the flower as a constellation. 113 tests, slowest frame 6.7 ms. Next: the spider lily.
- Asciimuse: spider lily rebuilt with a blue lotus as its reflection; the two worlds turn over live. A second agent removed the timeline and added a "follow pointer" box. 117 tests. Lesson: put static background detail on the graphics card too, 14.5 to 9.4 ms a frame.
- Asciimuse: haunted house rebuilt as the first full scene, about 1,280 lines; its windows become eyes that follow the pointer. 119 tests. Lesson: build every solid thing once as a list of letters with place, facing, colour and lamp, then only move camera and light: a whole scene in 6 ms a frame.
- Asciimuse: new piece, a Porsche 911 GT3 RS in a tunnel, about 1,245 lines, 8 to 10 ms a frame, 124 tests. Notes in [[02-Research/Porsche-911-GT3-RS-992-Specs-Shape-and-Story|Porsche-911-GT3-RS]]. Lesson: lay the model over straight press pictures before writing a letter, and light paint by what it mirrors.
- Asciimuse: GT3 RS second round: every part traced from press photos through a fitted camera. The letters dial flows now: a helper process makes each size ahead of time, slowest frame 20 ms instead of 1,650. 126 tests. Lesson: heavy Python work belongs in a second process, a thread still stops the picture.
- Asciimuse: GT3 RS third round: headlights with real depth behind a clear cover, and body lines pressed into the nose. 126 tests. Lesson: for something behind glass, put letters on the glass and trace the line of sight through each one.
- Asciimuse: neon city rebuilt as a full scene (street in the rain, power cut, signs return one by one), a phoenix built by a fresh helper from one sentence plus the recipe, and a real export card (size, length, folder). 159 tests. Lesson: on long walls keep the letter size in steps so rows line up, or bricks turn into speckle; and let a blind first user test the recipe, it named 16 gaps.
- Asciimuse: fixed freezes and slowness: slow work now runs beside the window, 60 pictures a second on a 240 Hz screen, memory freed between pieces. 164 tests. Lesson: a window that does not answer for 5 seconds is "not responding" to Windows, so load beside it; and vsync on a fast screen is no speed limit.
- Asciimuse: koi rebuilt as a full scene (garden pond, two koi circle the moon, the whirl bursts into a dragon), 1,230 lines, about 9 ms a frame, 168 tests. Lesson: bend only a spine and let every letter blend between its two nearest pieces, or bends tear into stripes.
- Asciimuse: New Year tree rebuilt as a full scene (toy train, light climbing the tree, fireworks, 2026 balloons), 960 lines, about 7 ms a frame, 171 tests; the building kit is now part of the toolbox. Lesson: with many lamps, store per letter how much light each colour throws on it, then a frame only sets four brightnesses.
- Asciimuse: DNA rebuilt as a full scene (a strand grows, a ring opens it, two whole copies wind up into an X chromosome), 540 lines, about 5 ms a frame; nine finished pieces are now held to a measured profile by tests. Lesson: to turn one shape into another made of the same letters, sort both by height and then by angle, so letters travel in streams instead of as dust.
- Asciimuse: extra piece, two painted hands with a turning rifle between their fingers, 760 lines, about 3 ms a frame, 178 tests. Lesson: a surface seen almost edge-on needs far more slack before it counts as hidden, or a turning model falls apart; and very dark sides still need a little light, or they are not drawn at all.
- Asciimuse: eye and blue flower rebuilt as full scenes by two helpers and finished by the lead (about 1,090 and 1,370 lines, 6 and 8 to 9 ms a frame), 188 tests; the engine notes sums faster, so every piece gained. Lesson: things that lie on each other like cards, such as petals, need one depth for each whole thing, not one for each letter, or they hide parts of themselves.
