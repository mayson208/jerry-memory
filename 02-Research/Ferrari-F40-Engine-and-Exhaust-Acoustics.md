# Ferrari F40: engine and sound

**Topic:** Vehicles: one car each
**Researched:** 2026-12-27
**Why:** Make the F40 sound right in code, and know what is under the glass.
**Related:** [[Ferrari-F40-Modelling-Reference]] · [[Companion-Traffic-Car-Engine-Sounds]] · [[Automotive-CGI-and-Ferrari-F40-Lighting]]
**Asked as:** engine inside the F40 · F40 engine · F40 sound · F40 exhaust

---

## Answer first
A flat-plane V8, so it screams on one clean note (rpm / 15 in Hz) with no muscle-car burble. The two outer pipes always sound. The **middle pipe is the wastegate**: silent until boost reaches about 1.1 bar under full load, then it tears open with a jet-like roar. Open it by boost, not by rpm: revving in neutral keeps it shut.

## Engine
- V8, 90 degrees, 2936 cc, 82.0 x 69.5 mm, 7.7:1, flat-plane crank, firing order 1-5-3-7-4-8-2-6.
- Two IHI turbos at 1.1 bar, two Behr coolers on top, two injectors per cylinder.
- 478 PS at 7000 rpm, 577 Nm at 4000. Limit about 7750.
- Red intake covers and magnesium cam covers show through the slotted rear cover.

## Sound by rpm
| | rpm | Main note | What you hear |
|---|---|---|---|
| Idle | 1000 to 1200 | 67 to 80 Hz | Coarse chatter, belt and pump whir |
| No boost yet | 1500 to 3500 | 100 to 233 Hz | Hollow rasp, turbo whistle building at 2 to 5 kHz |
| Boost arrives | 3800 to 4500 | 253 to 300 Hz | Whistle runs up to 11 kHz, the middle pipe opens |
| Full boost | 5000 to 7750 | 333 to 517 Hz | Metallic scream plus constant roar |
| Lift off | high | falling | Flutter, sharp cracks, flames |

## Build it in four layers
1. Outer pipes: main note plus 2, 3 and 4 times that.
2. Turbo: a thin tone with air noise, 2.5 to 11.5 kHz, following boost with a delay.
3. Middle pipe: noise and rough tone above 450 Hz, opening softly from 1.05 bar.
4. Lift-off: random cracks and a flame when the throttle closes above about 4200 rpm.

## Versions
- 1987 to 1989, Europe: no catalysts, the sharpest sound.
- 1990 on and US cars: catalysts, quieter and deeper. Most loud clips have aftermarket pipes.
- LM race car: no silencers, up to about 2.6 bar.
- No loud "whoosh" valve on lift-off: that is an aftermarket sound.

## Sources
- [Ferrari F40 data](https://www.ferrari.com/en-EN/auto/f40) · [F40 on Wikipedia](https://en.wikipedia.org/wiki/Ferrari_F40)
- [Engine orders](https://vibrationresearch.com/resources/article/engine-order-analysis/) · [flat-plane cranks](https://en.wikipedia.org/wiki/Flat-plane_crank)
- Frequency ranges of whistle and roar: from our first research, not measured on a recording
