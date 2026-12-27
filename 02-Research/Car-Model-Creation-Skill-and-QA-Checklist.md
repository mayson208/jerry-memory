# Building a car model and checking it without a render

**Topic:** Vehicles: general
**Researched:** 2026-12-27
**Why:** Looking at renders to find faults costs thousands of tokens per try. A script finds most of them in about a second.
**Related:** [[Retro-JDM-Style-Car-Modeling-Design]] · [[Blender-Model-QA-and-Polish-Prompting]] · [[Automotive-CGI-and-Ferrari-F40-Lighting]]
**Asked as:** start car modeling · make a car model · our own car model · model a car in Blender · cars look like real life · car-model-creation · accurate car model · car wheels spin · car side profile

---

## Answer first
Use the `/car-model-creation` skill: build the stock car first, then add mods on top. Before any picture, run `verify_car_pre_render.py` with the factory length, width, height and wheelbase, and a side photo if there is one. It checks shape, wheels and textures in about 1 second and prints text. Then `check_tire_fit.py` for the tires ([[Car-Tire-and-Rim-Fit]]). Render only when every `[FAIL]` is gone.

## What the check looks at
| Part | Passes when | Catches |
|---|---|---|
| Size | Within 2% or 20 mm | Our Supra was 71 mm too wide |
| Left and right | Less than 8 mm apart, no holes | Bad mirror seam |
| Side outline against a photo | Overlap of 0.88 or more, also per third of the car | Wrong roof line or nose; says which third |
| Wheels | On the ground within 3.5 mm, round within 8 mm, ground clearance 35 to 300 mm | Floating or oval tires |
| Turning wheels 37 and 90 degrees | Center within 2 mm, wobble under 4.5 mm, brake calipers stay still | Wheels that orbit the car |
| Materials | Scale 1, image files present, bump 0.065 or less, textures fixed to the wheel | Patterns that swim while the wheel turns |

Add `--require-rotatable-wheels` for anything that drives. A car joined into one object for a still picture does not need it.

**Side profile without rendering:** the script casts 120 x 48 rays from the side and compares the shape with a side-view reference photo. An overlap (IoU) of 0.88 passes. It is also given for the front, the cabin and the rear, so you see which third looks off.

**Wheels fly around the car, or the brakes turn with them:** the wheel's origin is not in its hub. Put each wheel on its own empty at the hub center, hang the calipers on the body, and tie the tire and rim texture to the wheel object, or the pattern slides while it turns.

## Results on Mason's PC (Blender 5.3)
- Test car with turning wheels: 14 of 14 checks, about 1.0 s.
- A90 Supra: 71,013 faces checked in about 1.2 s, side outline 0.943, wheelbase exact, width failed by 71 mm.

## Traps
- `transform_apply` without `location=False` moves the wheel's center to the middle of the world. The check then said 1018 mm off.
- Brake disc rings must run around the axle (X or Y), never Z.
- Photos shorten the ends of a car, so a true flat side view looks too long next to one.

## Sources
- Tested on Mason's PC, 2026-12-22. The skill is in `~/.claude/skills/car-model-creation`, with the check in its `scripts` folder
