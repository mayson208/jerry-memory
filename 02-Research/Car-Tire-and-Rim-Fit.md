# Fitting a tire to its rim on a 3D car

**Topic:** Vehicles: general
**Researched:** 2026-12-27
**Why:** Mason saw that the GR86's tires did not fill the rims, and wants every tire right the first time.
**Related:** [[Car-Model-Creation-Skill-and-QA-Checklist]] · [[Toyota-GR86-FA24-Engine-Parts-and-Motion]]
**Asked as:** tire does not fit the rim · tire on the rim · gap between tire and rim · full rim · stretched tires · model with a tire · tire too narrow

## Answer first
The tire's edges (beads) come from the rim, never from the tire size. Half the rim width in mm is `inches x 12.7`; do not halve it again. Both beads press against the inner faces of the rim flanges, all the way round. Steps are in the `/car-model-creation` skill under "Tires". Before any picture, run its `check_tire_fit.py`: it measures every wheel and must end in `RESULT: PASSED`.

## Sizes
| What | How to get it |
|---|---|
| Rim width (`9.5J`) | Between the inner faces of the flanges. 9.5 in = 241.3 mm, so 120.65 mm to each side of the middle |
| Whole rim, outside to outside | About 1 in more: a 6.5 in rim measures about 7.5 |
| Rim diameter (`18`) | Where the bead sits, not the edge you see. 18 in = 228.6 mm radius |
| Tire width (`225`) | The wall at its widest on the maker's measuring rim. Not the bead and not the tread |
| Wall height (`/40`) | 40% of 225 = 90 mm, so a 225/40R18 has a radius of 318.6 mm |
| On another rim | The tire gets about 0.2 in (5 mm) wider for every 0.5 in more rim |

**Stretch:** the rim is wide for the tire, so the wall leans in from the lip to the tread. The bead still touches the flange. A gap is never stretch. Makers give a range: one 255/35R18 allows 8.5 to 10 in and is measured on 9.

## What went wrong on the GR86
| Looks like | Cause | Fix |
|---|---|---|
| A black ring between the shiny lip and the rubber | `rim * 12.7 / 2`: half the width, halved again. The bead was 59 mm short of the flange on each side | `rim * 12.7` |
| The clash check passed anyway | It looks for parts that hit each other, not for parts that should touch | A separate check for the gap |
| The inner wheel arch was too narrow as well | The same mistake in a second place, `rim * 6.35` | One place for the rim's half width; everything reads it |

After a fix the wall sits further out, so fender, liner, strut and steering clearance must be checked again.

## The check
Every 5 degrees, on both sides of each wheel, at three heights on the flange. It fails on more than 1 mm of gap, more than 3 mm of overlap, or a rim more than 4 mm off its real width. These limits are our choice.

**Tested on the real GR86 (Blender 5.3):** the old tire fails on all four wheels with 58.8 to 59.2 mm open. The fixed one passes on all four, pressed 0.7 to 1.3 mm into the flange.

**If it fails with a gap that swings from minus to plus round one wheel** (-4 to +7 mm on the GR86), it may have taken the steering wheel's rim for part of a road wheel. Name the parts: `--rim-names "lip|barrel"`. Seen on the GR86, 2026-12-27.

## Traps
- Bushings and boots are rubber too. The check picks round, wheel-sized parts by name first, and materials only when there are none.
- Do not take the axle from the tire: it is flat at the road. Take it from the tops of the two rim flanges. Otherwise good front tires measured 7 mm open.

## Sources
- [Tire Rack: measuring rim width](https://www.tirerack.com/upgrade-garage/what-is-the-measuring-rim-width-for-a-tire) and [section width](https://www.tirerack.com/upgrade-garage/how-to-determine-the-section-width-of-a-tire): 0.2 in per 0.5 in. Read as search extracts, 2026-12-27
- [Discount Tire: measuring rim width](https://www.discounttire.com/learn/measuring-rim-width): how a rim is measured. Read as a search extract
- [Radar Dimax R8+ 255/35R18](https://www.tires-easy.com/255-35-18/radar-tires/dimax-r8+/tirecode/DSC0089): rim range
- Measured on Mason's PC, 2026-12-27: the GR86 of the car trailer project
