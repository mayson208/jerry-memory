# Our cartoon car style, and the cars built in it

**Topic:** Vehicles: general
**Researched:** 2026-12-27
**Why:** One place for the look of the car sheets, every car's status and size, and ideas for mods.
**Related:** [[Car-Model-Creation-Skill-and-QA-Checklist]] · [[Automotive-CGI-and-Ferrari-F40-Lighting]] · [[Companion-Traffic-Car-Engine-Sounds]]
**Asked as:** retro JDM · JDM style car · cel-shaded car · cyan outline car · 90s Japanese car look · mod the car · lowered on coilovers · widebody build · car stance · aftermarket wheels · popular car builds · real builds on social media · car list · which cars are finished · body kits · which car color

---

## Answer first
A dark navy sheet with six views, flat cartoon colors and bright cyan outlines. Colors: background `#0c0e1b`, outer line `#109cff` at 4.2 px, inner lines `#097ad6` at 1.6 px. Give each car its own strong color, not red and not black: black disappears on the navy. Build it with `/car-model-creation`, then draw the sheet with `make_sheet.py` in JERRY's repo.

## The sheet
- 3000 x 1400 px, six cells of 1000 x 700. Top: front three-quarter, front, side. Bottom: rear three-quarter, rear, top.
- Inner lines are drawn where a part ends or the depth jumps by more than 12 mm, but not on wheel spokes.
- Dark blue glass, amber headlights, red tail lights.
- Glow under the car, if any: 34 px soft pool with an 11 px core, 30 to 40 mm inside the sills.

## The cars
All are in JERRY's repo under `tools/blender/`: the F40 in `build_f40.py`, the others in `cars/`. They also drive past JERRY's window as `.glb` files.

| Car | Length / width / height, wheelbase in mm | Built version |
|---|---|---|
| [[Ferrari-F40-Modelling-Reference\|Ferrari F40]] | 4358 / 1970 / 1124, 2450 | stock, Rosso Corsa `#C80808` |
| [[Ford-Mustang-Shelby-GT500-S550-Specs-Lighting-Details\|Shelby GT500]] | 4818 / 1950 / 1372, 2720 | Twister Orange |
| [[Aston-Martin-DB12-Specs-Lighting-Details\|Aston Martin DB12]] | 4725 / 1980 / 1295, 2805 | Silver Birch, "exactly on point" |
| [[Toyota-MR2-SW20-Turbo-Specs-Lighting-Details\|Toyota MR2]] | 4170 / 1695 / 1240, 2400 | Super Bright Yellow |
| [[BMW-G82-G80-M4-Specs-Lighting-Details\|BMW M4]] | 4794 / 1887 / 1393, 2857 | Isle of Man Green, chrome 20s |
| [[Nissan-350Z-Z33-Specs-Lighting-Details\|Nissan 350Z]] | 4314 / 1816 / 1324, 2649 | slammed, 2JZ engine |
| [[Toyota-GR-Supra-A90-Specs-Lighting-Details\|Toyota Supra A90]] | 4379 / 1854 / 1292, 2470 | lowered, wing in body color |
| [[Nissan-GTR-R35-Specs-Lighting-Details\|Nissan GT-R]] | 4670 / 1895 / 1370, 2780 | pearl white, carbon, TE37 |
| [[Kia-Soul-SK3-GT-Line-Specs-Lighting-Details\|Kia Soul]] | 4195 / 1800 / 1600, 2600 | stock |
| Lamborghini Aventador SVJ | 4943 / 2098 / 1136, 2700 | yellow |

## Mods that people know
From car communities, not from sales figures.

| Car | Known parts |
|---|---|
| F40 | LM race look: fixed clear lamps, small blades in front, big adjustable wing |
| GT500 | GT4 carbon wing, bronze 20-inch wheels |
| DB12 | Forged carbon lip and skirts, 22-inch wheels. Restraint suits it better |
| MR2 | Bomex bumper and skirts, TRD 2000GT wide body, Work Meister S1 or bronze TE37 |
| M4 | Vorsteiner or CSL grille, yellow running lights, bronze forged wheels |
| 350Z | Pandem or Rocket Bunny wide body with ducktail, or the clean Nismo look; Work Meister S1 |
| Supra | StreetHunter wing or duckbill, Work Meister S1 or VS-XX, purple glow `#a63cff` |
| GT-R | Liberty Walk or Varis wide body, TE37, orange Brembos, blue pipes |
| Kia Soul | Lowered to the ground on air, deep VIP wheels, black roof |

## Sources
- Style and built cars: `carkit.py`, `make_sheet.py` and `README.md` in `tools/blender/cars/` of JERRY's repo. Mason's color rules: said on 2026-12-22
- Sizes: see each car's note. The SVJ's come from its model file
- Mods: from our first research, 2026-12-22, no source kept
