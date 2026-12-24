# 2026-12-24: Asciimuse, trying the ASCII mastery research

Applied from [[02-Research/ASCII-Art-Mastery-Hub|ASCII-Art-Mastery-Hub]]: inner lines, dark gaps behind overlaps, slash slope correction, fewer light steps, built-material letters, true black.

What the test showed:
- Inner lines everywhere hurt soft folds, glowing signs and readable words. They need a crowding limit, a brightness limit and an off switch per object.
- The main axis of the edge dots in a cell worked for picking line direction, without extra Sobel reads.
- Five weights of light worked better here than two or three.
- 3D reprojection was not worth it: 0 to 2 percent of letters flipped straight back per frame.

- Eye rewritten as one 500-line script that places every letter, nothing behind it. Rachel set six clips as the new minimum; only the eye passes so far. Faster letters dial joined.
- New asciimuse test piece: the sea, version 1. Improved again as we learn.
- Asciimuse sea v2. Reworked the figure, raised the character limit and checked the reach in motion. 73 tests passed.
- Asciimuse now runs continuously until stopped. Verified all 11 scenes and kept video export optional.
