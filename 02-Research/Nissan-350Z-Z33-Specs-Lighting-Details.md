# Nissan 350Z (Z33): size, sound and details

**Topic:** Vehicles: one car each
**Researched:** 2026-12-27
**Why:** Facts for modeling the car and making its engine sound.
**Related:** [[Retro-JDM-Style-Car-Modeling-Design]] · [[Companion-Traffic-Car-Engine-Sounds]] · [[Automotive-CGI-and-Ferrari-F40-Lighting]]
**Asked as:** 350Z · Nissan Z33 · VQ35 engine sound · 350Z hood

---

## Answer first
Pick the year first. **2003 to 2006** has the DE engine and a flatter hood. **2007 and 2008** has the HR engine, 7500 rpm, and a bulge in the middle of the hood. Every coupe shows upright metal door handles and, through the rear glass, a metal bar with a Z badge. The sound is a brassy, hollow V6, because both exhaust sides meet in one Y-pipe.

## Sizes
| | |
|---|---|
| Length | 4303 mm (2003 to 2005), 4314 mm (2006 to 2008) |
| Width / height | 1816 / 1318 to 1324 mm (coupe) |
| Wheelbase | 2649 mm |
| Standard wheels, 2007 | 18 inch, 225/45 R18 and 245/45 R18 |
| Grand Touring, 2007 | RAYS forged 5-spoke, 18x9 and 19x10, 245/40 R18 and 265/35 R19, Brembo brakes |

Our model is 14 cm shorter on purpose: photos shorten the ends of a car, so a true flat side view looks too long next to them.

## Engine and sound
| | VQ35DE (to 2006) | VQ35HR (2007 on) |
|---|---|---|
| Compression | 10.3:1 | 10.6:1 |
| Power | 287 to 300 hp | 306 hp at 6800 rpm |
| Limit | 6600 to 7000 rpm | 7500 rpm |

- Both: 3498 cc, 95.5 x 81.4 mm, no turbo.
- Firing order 1-2-3-4-5-6, with 1-3-5 in one row and 2-4-6 in the other.
- Main note: rpm / 20 in Hz. 32.5 Hz at 650 rpm, 375 Hz at 7500.
- Without its silencers it gets a harsh 3 to 4 kHz edge, the "VQ trumpet".

## What makes it a 350Z
- One smooth arch from hood to tail, round wheel arches.
- Upright door handles in brushed aluminum, round Z badge on the front fender.
- LED tail lights, bi-xenon lamps with one glass dome each.

## Our versions
`z350_riced.py`: slammed, tilted wheels, and the engine swapped for a Supra 2JZ. Its sound (`z350_riced_sound.py`) is therefore a turbo straight six, not a VQ.

## Sources
- [Nissan 2007 press kit](https://usa.nissannews.com/en-US/releases/2007-nissan-350z-coupe-and-roadster-press-kit), read 2026-12-27 · [350Z](https://en.wikipedia.org/wiki/Nissan_350Z) and [VQ engine](https://en.wikipedia.org/wiki/Nissan_VQ_engine) (Wikipedia)
- Firing order and the trumpet range: from our first research, no source kept
