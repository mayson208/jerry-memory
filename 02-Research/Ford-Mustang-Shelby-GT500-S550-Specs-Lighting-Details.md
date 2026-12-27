# Ford Mustang Shelby GT500 (S550, 2020 to 2022): size, sound and details

**Topic:** Vehicles: one car each
**Researched:** 2026-12-27
**Why:** Facts for modeling the car and making its engine sound.
**Related:** [[Retro-JDM-Style-Car-Modeling-Design]] · [[Companion-Traffic-Car-Engine-Sounds]] · [[Automotive-CGI-and-Ferrari-F40-Lighting]]
**Asked as:** Mustang GT500 · Shelby GT500 · Ford Mustang · GT500 engine sound

---

## Answer first
A 5.2 L supercharged V8 with a **cross-plane** crank, so it burbles. Do not give it the flat scream of the GT350. The whine of the supercharger follows rpm at once, with no turbo delay. To make the body read as a GT500: a huge open front with mesh, a big vent in the middle of the hood, a tall rear wing and four round pipes.

## Sizes
| | |
|---|---|
| Length / width / height | 4818 / 1950 / 1372 mm, wheelbase 2720 (used for our model) |
| Front brakes | 420 mm, two pieces, 6-piston Brembo, red |
| Rear brakes | 370 mm, 4-piston |
| Tires | Michelin Pilot Sport 4S, or Cup 2 with the Carbon Fiber Track Pack |

## Engine and sound
- 5163 cc, 94.0 x 93.0 mm, 9.5:1, 2.65 L Roots supercharger at about 12 psi. 760 hp, limit 7500 rpm. 7-speed dual clutch, shifts in 80 ms.
- Main note: rpm / 15 in Hz. 50 Hz at 750 rpm, 500 Hz at 7500. Add weaker half and first orders under it: that is the lumpy idle.
- Supercharger whine: about 1.8 to 7.5 kHz, rising straight with rpm and load.
- **Firing order is disputed.** Spec tables give 1-5-4-8-3-7-2-6 for this engine. Wikipedia says that order belongs only to the flat-plane GT350 engine; the related Coyote uses 1-5-4-8-6-3-7-2. Check a Ford manual before relying on it.

## What makes it a GT500
- Open mesh grille above and below, coolers visible behind it, Cobra badge.
- Large slatted vent in the middle of the hood, with hood pins beside it.
- Three slanted lamps per headlight, three upright bars per tail light.
- Track Pack: 20-inch wheels in glossy **carbon**, not metal, GT4 wing, small blades on the front corners.
- Four 5-inch pipes, black inside.

## Our versions
`gt500.py` is stock. `gt500_orange.py` is Twister Orange, 25 mm lower, titanium pipes, with its own sound (`gt500_orange_sound.py`).

## Sources
- [Ford Modular engine](https://en.wikipedia.org/wiki/Ford_Modular_engine) and [Shelby Mustang](https://en.wikipedia.org/wiki/Shelby_Mustang) (Wikipedia), read 2026-12-27
- [Predator details from its engineer](https://fordauthority.com/2019/06/2020-shelby-gt500-predator-engine-details-surface/amp) · [spec table with the other firing order](https://www.mustangspecs.com/2020-mustang-engine-315-predator-v8/) · [brakes](https://www.cjponyparts.com/resources/news/2020-shelby-gt500)
- Whine range and lamp details: from our first research, no source kept
