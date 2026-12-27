# Ferrari F40 — modelling reference

**Topic:** Vehicles: one car each
**Researched:** 2026-12-22
**Related:** [[Ferrari-F40-Micro-Details-and-Realistic-Texturing]] · [[Ferrari-F40-Engine-and-Exhaust-Acoustics]] · [[Automotive-CGI-and-Ferrari-F40-Lighting]] · [[Car-Model-Creation-Skill-and-QA-Checklist]]
**Asked as:** model the F40 · research on the F40 · F40 size · F40 dimensions · F40 blueprint · Ferrari F40

## Answer first
The road car is 4358 mm long, 1970 wide and 1124 high, with a 2450 mm wheelbase, 1594 / 1606 mm track, and 245/40 R17 front and 335/35 R17 rear tires. Build the wedge nose, NACA ducts, tall wing and louvred engine cover from the shape checklist. Check against the four-view drawing before adding detail.

Gathered to build `tools/blender/build_f40.py` in JERRYBOT (branch `feat/companion-animations`).

## Published sizes (1987-92 road car, not LM / Competizione)
| | value |
|---|---|
| Length / width / height | 4358 / 1970 / 1124 mm |
| Wheelbase | 2450 mm |
| Track front / rear | 1594 / 1606 mm (some sources 1595/1605-1610) |
| Overhang front / rear | 1048 / 860 mm |
| Tyres | 245/40 R17, 335/35 R17 |
| Rims | 8J x 17, 13J x 17 |

## Shape checklist
Wedge nose with pop-up lamp lids behind clear lamp covers; two NACA ducts on the front lid, two on the
rear deck; long wedge intake on each door ending behind it; lower NACA duct ahead of the rear wheel;
louvred clear engine cover between red buttresses; tall wing grown out of the fenders; four tail vents
per side; black mesh tail panel with four round lamps (amber outside, red inside); three centre exhaust
pipes; black strip round the whole car; five-window star wheels with 30 rim bolts and a centre nut.

## Brakes
Factory calipers are described as black by owners (LM kit: yellowish). Brembo makes F40 replacement
discs (332 x 32 mm listings). Piston count and drilled-vs-slotted not confirmed from a primary source.
The red Brembo calipers on the model are a styling choice.

## Sources
- https://en.wikipedia.com/wiki/Ferrari_F40
- https://www.auto-data.net/en/ferrari-f40-2.9-i-v8-32v-478hp-6524
- https://ferrari.com/auto/f40
- https://getoutlines.com/blueprints/24814/1991-ferrari-f40-coupe-blueprints (four-view drawing traced; US-spec, not stored in git)
- https://silodrome.com/ferrari-f40-patent-drawings/ (design patent D306,274)
- https://commons.wikimedia.org/wiki/File:F40_Ferrari_20090509.jpg and other Commons F40 photos
- https://www.ferrarichat.com/forum/threads/f40-brakes.79922

## Studio lighting in Blender 5.3 (2026-12-22)

`jerry/tools/blender/stage_f40.py`. What mattered:
- Light linking: `light.light_linking.receiver_collection`; for emissive cards set the same on the mesh
  object. Verify by rendering each linked group alone from above and measuring what it lights.
- Long reflections show every ripple in a lofted body. Relaxing each cross-section toward its
  neighbours (capped at 6 mm) fixed it.
- Wheel brushes need far less power than body scrims (3 W against polished alloy), or rims turn white.
- Khronos PBR Neutral keeps Rosso Corsa (#C80808) red.
- The EXACT boolean can return an empty mesh on a grazing face; retrying with a 0.1 mm shift helps.

## Procedural factory finishes in Blender 5.3 (2026-12-22)
- Bump strength and distance work together: at strengths 0.01–0.03, distance 0.0015–0.03 m gives a visible but not over-bumped surface at 1:1 scale.
- Paint: weave into Principled `Normal`, orange peel into `Coat Normal`, so the lacquer stays glassy.
- Round parts need a per-wheel "offset from hub" vertex attribute once the car is joined into one object; it drives lathe anisotropy tangents and concentric rings.
- The engine bay floor of the lofted body rises from 0.65 m at the centre to 0.76 m at 0.35 m out; anything lower there is hidden.
