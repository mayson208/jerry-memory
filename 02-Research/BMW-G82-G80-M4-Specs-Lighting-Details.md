# BMW M4 Competition (G82) and M3 (G80): size, sound and details

**Topic:** Vehicles: one car each
**Researched:** 2026-12-27
**Why:** Facts for modeling the car and making its engine sound.
**Related:** [[Retro-JDM-Style-Car-Modeling-Design]] · [[Companion-Traffic-Car-Engine-Sounds]] · [[Automotive-CGI-and-Ferrari-F40-Lighting]]
**Asked as:** BMW M4 · BMW M3 · G82 · G80 · Isle of Man green · BMW grille · BMW color · M4 engine sound

---

## Answer first
**G82 is the two-door M4, G80 is the four-door M3.** Same engine, same nose. It must have tall frameless kidney grilles, a carbon roof with two raised lines, and, for Mason, **yellow running lights**. The sound is a straight six with a metallic edge, because it has two turbos with their own pipes instead of the Supra's single one.

## Sizes
| | |
|---|---|
| Length / width / height | 4794 / 1887 / 1393 mm (2024 facelift: 4801 long, 1398 high) |
| Wheelbase | 2857 mm |
| Pipes | Four, 100 mm |

## Engine and sound
- S58: 2993 cc, 84 x 90 mm, 9.3:1, two single-scroll turbos, limit 7200 rpm. 503 hp in the first Competition.
- Firing order 1-5-3-6-2-4, one bang every 120 degrees.
- Main note: rpm / 20 in Hz. 37.5 Hz at 750 rpm, 360 Hz at 7200.
- Rasp: cylinders 1-2-3 and 4-5-6 have separate turbos and pipes. Add a rough layer at 900 to 2400 Hz, slightly out of step between the two halves, plus a light injector tick at idle.
- The Supra's engine ([[Toyota-GR-Supra-A90-Specs-Lighting-Details]]) is deeper and smoother.

## What makes it an M4
- Grille with flat horizontal bars and no frame; you can see the crash bar and coolers behind it.
- Carbon weave on the roof, mirror caps, front ducts and diffuser.
- CSL tail lights: three thin glowing threads **inside** a dark housing, behind a separate clear lens. Model them as real curves, not as a red picture.
- Yellow running lights come from the CSL and CS.
- Forged wheels with thin split spokes, machined face and black pockets.

## Our versions
`m4.py` is stock. `m4_swiss.py` is Isle of Man Green with chrome deep-dish 20s, titanium pipes and Swiss plates, with its own sound (`m4_swiss_sound.py`).

## Sources
- [BMW M4](https://en.wikipedia.org/wiki/BMW_M4) and [S58 engine](https://en.wikipedia.org/wiki/BMW_B58) (Wikipedia), read 2026-12-27
- Sizes: [auto-data](https://www.auto-data.net/en/bmw-m4-g82-competition-3.0-510hp-steptronic-41300) · [BMW UK technical data](https://www.bmw.co.uk/en_GB/all-models/m-series/m4-series/m4-series-coupe-2024-g82-technical-data.html/bmw-m4-cs.bmw)
- Rasp range and tail light details: from our first research, no source kept
