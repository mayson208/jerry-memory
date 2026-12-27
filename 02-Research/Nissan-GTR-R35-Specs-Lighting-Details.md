# Nissan GT-R (R35): size, sound and details

**Topic:** Vehicles: one car each
**Researched:** 2026-12-27
**Why:** Facts for modeling the car and making its engine sound.
**Related:** [[Retro-JDM-Style-Car-Modeling-Design]] · [[Companion-Traffic-Car-Engine-Sounds]] · [[Automotive-CGI-and-Ferrari-F40-Lighting]]
**Asked as:** Nissan GTR · GT-R · the GTR · R35 · GT-R tail lights

---

## Answer first
Four round tail lights that glow as full rings, a sharp kink in the pillar behind the door, two intakes on the hood and four titanium pipes with blue edges. The outer light on each side is a little larger than the inner one. The car sounds mechanical: a dense turbo rush, with gear noise from the gearbox at the back.

## Sizes
| | |
|---|---|
| Length | 4670 mm (early cars, our model), 4710 mm (2017 on) |
| Width / height | 1895 / 1370 mm |
| Wheelbase | 2780 mm |
| Brakes | 390 mm front, 381 mm rear, two-piece and drilled; Brembo, 6 and 4 pistons |
| Wheels | 20 inch, RAYS forged, with a rough inner lip that holds the tire |
| Drag | 0.26 |

## Engine and sound
- VR38DETT: 3799 cc V6, 95.5 x 88.4 mm, 9.0:1, twin turbo. 565 hp from 2017, 600 hp in the NISMO. Limit 7100 rpm.
- Firing order 1-2-3-4-5-6.
- Main note: rpm / 20 in Hz. 32.5 Hz at 650 rpm, 355 Hz at 7100.
- Layers: wide rush of air at 1.5 to 9 kHz that grows with boost, gear whir at low speed, a thump at each shift.

## What makes it a GT-R
- Straight, folded surfaces. Use side lights with a hard upper edge, so the reflection snaps at the pillar.
- 2017 on: zigzag running light in the headlamp, silver diffuser, small vents beside the pipes.
- Copper-orange calipers.
- Tail light rings: Emission Strength 6.5 as a starting value, not tested.

## Our versions
`gtr.py` is stock. `gtr_carbon.py` is pearl white with carbon parts and white TE37 wheels.

## Sources
- [Nissan 2017 GT-R press kit](https://usa.nissannews.com/en-US/releases/us-2017-nissan-gt-r-press-kit), read 2026-12-27 · [GT-R](https://en.wikipedia.org/wiki/Nissan_GT-R) and [VR engine](https://en.wikipedia.org/wiki/Nissan_VR_engine) (Wikipedia)
- Firing order, sound layers and ring sizes: from our first research, no source kept. Compare the rings with a photo
