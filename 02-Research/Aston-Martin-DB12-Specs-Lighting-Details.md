# Aston Martin DB12: size, sound and details

**Topic:** Vehicles: one car each
**Researched:** 2026-12-27
**Why:** Facts for modeling the car and making its engine sound.
**Related:** [[Retro-JDM-Style-Car-Modeling-Design]] · [[Companion-Traffic-Car-Engine-Sounds]] · [[Automotive-CGI-and-Ferrari-F40-Lighting]]
**Asked as:** Aston Martin · DB12 · carbon ceramic brakes in Blender

---

## Answer first
A long, smooth grand tourer: 4725 mm, one big grille with fine vanes, thin C-shaped tail lights. Its paint is flatter and deeper than on a normal car, so keep the orange peel at half strength. Mason called the restrained Silver Birch build "exactly on point": factory body, polished wheels, no added wings.

## Sizes
| | |
|---|---|
| Length / width / height | 4725 / 1980 (2135 with mirrors) / 1290 to 1295 mm |
| Wheelbase | 2805 mm |
| Overhang front / rear | 925 / 995 mm (DB12 S) |
| Wheels | 21 inch, 9.5J and 11.5J |
| Tires | Michelin Pilot Sport S 5, 275/35 ZR21 and 325/30 ZR21 |
| Carbon brakes (DB12 S) | 410 x 38 mm front with 6 pistons, 360 x 38 mm rear with 4 |

## Engine and sound
- 4.0 L twin-turbo V8 (Mercedes-AMG M177), 83 x 92 mm, 8.6:1. 680 PS at 6000 rpm, 800 Nm. The DB12 S has 700 PS.
- The turbos sit between the two rows of cylinders, so boost comes early.
- Main note: rpm / 15 in Hz. 43 Hz at 650 rpm, 453 Hz at 6800. Cross-plane crank, so some low first and second order under it.
- Reviews call it creamy, with a bark at high revs and muffled by filters. Dry and deep, not a muscle car boom.
- Firing order 1-5-4-2-6-3-7-8 is the usual one for this engine family. No source kept.

## Shading it
- Paint: Coat Weight 1.0, Coat Roughness 0.008 to 0.014, orange peel 0.005 to 0.008.
- Carbon-ceramic discs are not bright metal: dark gray `#242629`, Metallic 0.35, Roughness 0.18 to 0.30 in uneven patches, no rings.
- Long side lights, about 7.5 m. Shorter ones break up on the curves.

## What makes it a DB12
- Wide grille with thin metal vanes, vents in the hood, a slim intake strake behind the front wheel.
- Frameless mirrors, flush door handles.

## Our versions
`db12.py` is stock. `db12_silver.py` is Silver Birch with polished 21s, bronze calipers and 18 mm lower.

## Sources
- [Aston Martin, DB12 S data](https://www.astonmartin.com/en/models/db12-s), read 2026-12-27 · [DB12 on Wikipedia](https://en.wikipedia.org/wiki/Aston_Martin_DB12) · [M177 engine](https://en.wikipedia.org/wiki/Mercedes-Benz_M176/M177/M178_engine)
- Sound: [Evo review](https://www.evo.co.uk/aston-martin/db12/205981/new-2023-aston-martin-db12-review) · [Car Throttle review](https://www.carthrottle.com/reviews/aston-martin-db12-review-forget-all-about-db11-way-better)
- Shading values: working values from our first research, not measured
