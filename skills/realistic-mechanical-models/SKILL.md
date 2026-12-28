---
name: realistic-mechanical-models
description: Build engines, gearboxes, suspension and other working machines in 3D so the sizes and the motion match the real one. Use when Mason wants a real machine or its moving parts modeled, animated, pulled apart or made more accurate.
---

# Realistic mechanical models

The numbers come first and the shapes second. A machine that looks good and moves wrong gets rebuilt, and a rebuild costs more than the whole number sheet. For car bodies use `car-model-creation`; for bevels and shading use `blender-hardsurface-modeling`.

## Steps
1. **Write the number sheet.** One file holds every size, in mm, with a source beside each: published, measured on a photo, or guess. Models read from it; no size is typed anywhere else. *Done when* the overall length, width and height, the spacing of the repeated parts, and every size that sets the motion have a source.
2. **Stop at a missing size.** If the overall size or the spacing cannot be found, look for a drawing, then measure a straight-on photo against a known size, then ask Mason for a picture. Small sizes may be guesses, marked as guesses. *Done when* no size from step 1 is a guess.
3. **Name the variant.** Write down year, engine code and side of the car, and which facts come from a sister model. *Done when* every borrowed fact says where it is from.
4. **Block it out.** Plain boxes and cylinders at the right places. Compare the total length and the spacing with the real ones before any detail. *Done when* the check script passes on `sizes`.
5. **Make it move on paper.** Write the motion as formulas from one angle: crank, then pistons, then cams at half speed, then valves. *Done when* the check script passes on `motion` for two full crank turns.
6. **Build the parts that pass force.** Follow it from the first part to the last (piston, pin, rod, crank; chain, cam, rocker, valve). Each part touches the next one. *Done when* you can name what holds, pushes and guides every part.
7. **Add the shell and the small parts,** then materials and wear. Hide the shell to show the inside; do not leave it out.
8. **Look once, from six sides** and from one close view per moving group, at four crank angles. At most three Blender jobs at a time on this PC.

## Mistakes already made
- **Spacing made up to fit the parts.** The first GR86 engine had 170 mm between cylinders. The real one has 113, so the whole engine was too long and had to be redone.
- **Cams set in cylinder order** (1-2-3-4) when the engine fires 1-3-2-4. It looked fine standing still and opened the wrong valves when it turned.
- **A part left out because it was hard to see.** Cams pushed the valves straight down, and the real engine has rocker arms between them.
- **Left and right parts mirrored** although the real ones are shifted. Boxer and V engines have one side further forward.
- **Every valve the same length.** Intake and exhaust parts differ; look up both.
- **Parts floating or cutting into each other** where they meet. Mason has corrected this on four models.

## Check before showing it
Numbers, without Blender or a render:

```powershell
python "C:/Users/Rachel/Desktop/JERRY-MEMORY/skills/realistic-mechanical-models/scripts/check_mechanism.py" sheet.json
```

It compares every size with the real one, turns the crank two full turns, and fails if a piston is not at the top when its cylinder fires, or a valve opens in the wrong stroke. `--example` prints a sheet to fill in. Then, by eye:
- Total length is right with everything mounted, not only the block.
- At four crank angles nothing passes through anything, and chains and belts stay on their wheels.
- Hand Mason a list of what is still a guess.

## Notes
- `02-Research/Toyota-GR86-FA24-Engine-Parts-and-Motion.md`: a finished example of steps 1, 3 and 5, with the errors of version 1.
- `02-Research/Blender-Model-QA-and-Polish-Prompting.md`: finding floating parts and glitching surfaces, for step 8.
- `02-Research/Car-Model-Creation-Skill-and-QA-Checklist.md`: measuring from photos, for step 2.

All in `C:/Users/Rachel/Desktop/JERRY-MEMORY/`.
