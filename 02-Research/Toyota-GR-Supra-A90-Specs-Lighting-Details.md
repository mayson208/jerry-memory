# Toyota GR Supra (A90): size, sound and details

**Topic:** Vehicles: one car each
**Researched:** 2026-12-27
**Why:** Facts for modeling the car and making its engine sound.
**Related:** [[Retro-JDM-Style-Car-Modeling-Design]] · [[Companion-Traffic-Car-Engine-Sounds]] · [[Automotive-CGI-and-Ferrari-F40-Lighting]]
**Asked as:** A90 Supra · Toyota Supra · Supra taillights · mod the Supra · Supra engine sound

---

## Answer first
Short and very wide at the back, with a roof that has two humps, a hood that wraps down over the front wheels, and an upturned tail. **Several of its vents are fake**: give the hood, headlamp and door vents a solid black honeycomb, and open only the lower front grilles. It sounds deeper and smoother than the BMW M4, because one turbo collects all six cylinders.

## Sizes
| | |
|---|---|
| Length / width / height | 4379 / 1854 / 1292 mm |
| Wheelbase | 2470 mm |
| Tires (3.0) | Michelin Pilot Super Sport, 255/35 ZR19 and 275/35 ZR19 |
| Brakes (3.0) | 348 x 36 mm front with 4 pistons, 345 x 24 mm rear |

## Engine and sound
- BMW B58: 2998 cc straight six, 82.0 x 94.6 mm, one twin-scroll turbo, limit 7000 rpm.
- 335 hp with 11.0:1 in 2020, and still so in Europe. 382 hp with 10.2:1 in the US from 2021.
- Firing order 1-5-3-6-2-4.
- Main note: rpm / 20 in Hz. 35 Hz at 700 rpm, 350 Hz at 7000.
- Layers: turbo whistle at 2.5 to 9.5 kHz, weak pops on lift-off when stock.

## What makes it a Supra
- No seam on top of the fender: the hood is one shell that wraps over the front wheels and ends above the arch. A hood line cut on top of the fender breaks the reflections at the front.
- Light it with two long strips above, one along each hump of the roof, and a soft strip from each side. With one flat light the render looks flat.
- Six small lamps per headlight under a hooked light strip.
- A small square lamp low in the middle of the rear, like a Formula 1 rain light.
- Two 100 mm pipes, red front calipers.
- Matte gray (Phantom): Coat Weight 0.85, Coat Roughness 0.28.

## Our versions
`supra.py` is stock. `supra_opus.py` is the built one: lowered, wing in body color, Work Meister S1 style wheels, titanium tips. The stock model came out 71 mm too wide in the check, so measure before reusing it.

## Sources
- [Toyota UK, GR Supra technical data (PDF, 2024)](https://media.toyota.co.uk/wp-content/uploads/sites/5/pdf/240429-GR-Supra-Tech-Specs.pdf), read 2026-12-27 · [GR Supra](https://en.wikipedia.org/wiki/Toyota_GR_Supra), with the fake vents, and [B58 engine](https://en.wikipedia.org/wiki/BMW_B58) (Wikipedia)
- Lamp details, whistle range and paint values: from our first research, no source kept
