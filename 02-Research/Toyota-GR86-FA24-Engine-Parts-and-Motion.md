# Toyota GR86 engine (FA24D): construction, moving parts and how they move

**Topic:** Vehicles: one car each
**Researched:** 2026-12-27
**Why:** Mason asked for every working part inside the 2026 GR86 engine, for our own 3D model of the car
**Related:** [[Ferrari-F40-Engine-and-Exhaust-Acoustics]] · [[Car-Model-Creation-Skill-and-QA-Checklist]]
**Asked as:** GR86 · GR86 engine · FA24 · boxer engine · how an engine moves · pistons and crank · Subaru BRZ · model an engine

## Answer first
The 2026 GR86 uses Subaru's FA24D: a 2.4 L flat four, no turbo, 228 hp. Two pairs of pistons lie flat and punch
outward and inward together, like a boxer's fists. One crank turns two timing chains, four camshafts and 16 valves.
The engine did not change for 2026, so everything on the 2022 and later GR86 and BRZ applies.

**How sure each fact is:** [24] = published for the FA24. [20] = Toyota's repair manual for the FA20, the 2.0 L engine
it grew from; the layout carried over, but exact sizes may not. [calc] = worked out here. [guess] = not confirmed.

## Main numbers

| | |
|---|---|
| Layout | Flat four, 16 valves, two camshafts per side [24] |
| Bore x stroke | 94.0 x 86.0 mm, 2,387 cc [24] |
| Compression | 12.5:1 [24]; about 52 cc left above each piston at the top [calc] |
| Power, torque | 228 hp at 7,000 rpm; 184 lb-ft (250 Nm) at 3,700 rpm [24] |
| Top engine speed | about 7,450 rpm [24] |
| Firing order | 1-3-2-4, one every 180 degrees of crank [24] |
| Weight | about 165 kg [24, one website] |

Ignore pages that say peak torque is at 6,400 rpm. That was the old 2.0 L.

## Fixed parts (the shell)
- **Block:** two aluminum halves bolted together with the crank between them. Cast-in iron cylinder liners [24]. Each half
  is 205.0 mm from crank center to head face [20]. The FA24 parts add up to the same: 43 + 129.3 + 32.7 = 205.0 [calc].
- **Cylinder spacing:** 113 mm between the two cylinders on one side [20, search summary]. The right side sits a little further forward.
- **Deck:** open, meaning coolant surrounds the top of the cylinders [24, one website]. Another site says semi-closed,
  but it gets other sizes wrong. Tuners sell closed-deck versions as an upgrade.
- **Heads:** aluminum, one per side. On top sits a separate cam housing that carries both camshafts [20].
- **Covers:** plastic valve covers [24]. A front cover hides the chains and contains the oil pump [20].
- **Oil pan:** two pieces. The big upper one stiffens the block; the small lower one holds the pickup [20].

## Moving parts

| Part | How many | What it does | Size |
|---|---:|---|---|
| Crankshaft | 1 | Turns piston push into rotation. Five main bearings | Main journals 68.0 mm, rod journals 50.0 mm [24 and 20] |
| Connecting rods | 4 | Link pistons to crank | 129 mm center to center [24, aftermarket] |
| Pistons | 4 | Slide in and out 86 mm | About 94 mm wide, 367 g; pin to crown about 32.7 mm [24, partly aftermarket] |
| Piston pins | 4 | Hinge between piston and rod, held by two snap rings | 22 mm [24, aftermarket] |
| Piston rings | 3 per piston | Two seal gas, one three-piece ring scrapes oil | |
| Crank sprocket | 1 | Drives both chains | |
| Timing chains | 2 | One per side, each turning that side's two cams | |
| Tensioners and slippers | 2 each | Oil pressure pushes a curved arm to keep the chain tight | |
| Chain dampers | 2 | Fixed curved guide on each chain's other run | |
| Cam timing gears | 4 | Oil pressure twists each cam earlier or later | |
| Camshafts | 4 | Lobes open the valves. Turn at half crank speed | Journals 26 mm; lobe 34.0 mm round, 40.8 to 40.9 mm at the tip [20] |
| Roller rocker arms | 16 | The lobe rolls on them; they push the valves | |
| Rocker pivots and shims | 16 each | Solid pivot at one end, thin shim on the valve tip | |
| Valves | 16 | 8 let air in, 8 let exhaust out | Intake 103.3 mm long, exhaust 95.1 mm; stems about 5.5 mm [20] |
| Valve springs | 16 | Snap the valves shut | 41 mm loose, 33 mm fitted [20] |
| Oil pump | 1 | Pair of toothed rotors in the front cover | |
| Water pump | 1 | Pushes coolant, turned by the outside belt | |
| High-pressure fuel pump | 1 | Pumped by its own lobes on a left-side camshaft | Up to 20 MPa, about 2,900 psi [24] |
| Throttle plate | 1 | Electric flap that lets air in | |
| Flywheel or flexplate | 1 | Smooths rotation and drives the gearbox (manual or automatic) | |

The FA20 automatic also has a brake vacuum pump at the rear of a camshaft [20].

**Changed from the 2.0 L [24]:** rods split straight across instead of at an angle, plus a bigger bore, a shorter and wider
intake, and an oil cooler. The rods go on the crank first, and the piston pins go in last. The engine is about 5 kg lighter.

## How it moves (use this to animate it)
- **Cylinder numbers:** 1 front right, 2 front left, 3 rear right, 4 rear left, seen from the driver's seat.
- **Crank:** pins 1 and 4 line up; pins 2 and 3 are 180 degrees opposite. The manual bolts rods 1 and 4, then 2 and 3.
- **Pistons:** 1 and 2 reach the outside together, while 3 and 4 are at the inside. Then they swap.
- **One full cycle is two crank turns.**

| Crank degrees | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 0 to 180 | **Power** | Intake | Compression | Exhaust |
| 180 to 360 | Exhaust | Compression | **Power** | Intake |
| 360 to 540 | Intake | **Power** | Exhaust | Compression |
| 540 to 720 | Compression | Exhaust | Intake | **Power** |

- **Piston position** from the crank center: `43*cos(a) + sqrt(129^2 - (43*sin(a))^2)` mm, `a` = 0 at the outside.
- **At 7,000 rpm [calc]:** 117 crank turns a second, 58 cam turns, 233 power strokes. Average piston speed 20 m/s. At the
  outer end each piston is pulled back at about 3,100 g.
- **Cam timing gears** turn the cam only a little against its chain sprocket. Never animate them as free spinning.
- **Balance:** opposite pistons cancel each other, so it needs no balance shaft. A slight side-to-side twist remains,
  because opposite cylinders are not exactly in line.

## Oil, fuel and cooling
- **Oil path:** pan, pickup screen, pump in the front cover, filter, block passages, then crank and rod bearings, cams, chain
  tensioners and cam timing gears. About 5.0 L of 0W-20 [24, one website]. A coolant-fed oil cooler was added.
- **Fuel (D-4S):** two injectors per cylinder. One sprays into the port, one straight into the cylinder.
- **Clicking sound:** the direct injectors and high-pressure pump. It is normal.
- **Valve gaps when cold [20]:** intake 0.10 to 0.16 mm, exhaust 0.21 to 0.27 mm (exhaust from a parts maker). Set by shims.

## Known weak points
- **Oil pressure on track:** Hagerty reports drops to the mid-20s psi in hard corners, against about 60 psi normally.
- **Loose sealant** found in some oil pickups. Owners link it to failures; the cause is disputed.
- **Valve spring recall:** some sites say 2022 and 2023 cars were recalled (22V-879). The US recall database does not list it
  for the 2022 to 2024 GR86. The real one, 18V-772, covers 2013 cars. The database gave no answer for 2025 and 2026.

## Measured later, for the model
Sizes from Tomei's FA20 teardown and valvetrain data, unless marked. The FA24 may differ slightly.

| | Intake | Exhaust |
|---|---|---|
| Valve head | 35 mm | 29 mm |
| Valve lift | 10.75 mm | 10.47 mm |
| Cam lobe lift | 6.87 mm | 6.77 mm |

- Rocker ratio 1.5866. Valves stay open 255 crank degrees. Piston rings 1.2 and 1.0 mm, plus a three-piece oil ring. Head gasket 0.5 mm.
- Cam timing gears have 36 teeth (counted on a photo), so the crank sprocket has 18. With 8 mm links [guess] both chains close at 126 links.
- The two camshafts on one side are about 100 mm apart. The front cover is about 809 mm wide. Both measured on a straight-on photo.
- The high-pressure fuel pump sits over the **left intake** camshaft, near the front, seen on the FA20 top photo. Its lobe count is still unknown.
- Bank 1 (right) has its curved chain slipper on the lower run. Bank 2 (left) has it on the upper run [20, manual].

## Our 3D engine (`car-trailer`)
Version 2 (2026-12-27) was rebuilt from this note. It fixed the version 1 faults: cylinder spacing, missing rocker arms, cam angles,
valve sizes, and the missing tensioners, oil pump and fuel pump. Turned through two crank turns, no moving pair it checks hits another.
The sizes live in `scripts/car/fa24.py` there. What is still a guess is in that repo's `docs/STATE.md`.

## Not found
Exact FA24 valve sizes and lift, fuel pump lobe count, oil pump rotor shape, chain link size, piston crown shape and overall engine length.

## Sources
- Toyota 86 / BRZ engine repair manual, FA20, 142 pages: https://www.ft86club.com/files/BRZengine.pdf (read through web.archive.org)
- FA24D design: https://www.motorreviewer.com/engine.php?engine_id=213 · https://autoprove.net/japanese-car/toyota/toyota86/200484/
- Bore, stroke, output (search summary): https://autoexpert.com.au/s/GTP_006514-GR86_Spec-Table_SEPTEMBER-2022.pdf · BRZ: https://www.repairerdrivennews.com/wp-content/uploads/2021/08/22MY_BRZ_-_AAG_-FINAL.pdf
- 2026 model (search summary): https://pressroom.toyota.com/toyota-brightens-the-city-streets-with-new-gr86-yuzu-edition/
- FA20 teardowns: https://dsportmag.com/the-tech/tomei-powered-dissects-the-fa20-flat-four/ (also the photos measured above) · https://ichitaka05.wordpress.com/2015/01/01/break-down-of-fa204u-gse/
- Part sizes (search summaries, pages blocked): bearings https://www.extremepsi.com/acl-race-tri-metal-rod-bearing-set-subaru-fa20-fa24-and-0010-025mm-oversize.html · pistons https://www.flatironstuning.com/sc7411 · rods https://www.boostlineproducts.com/product/connecting-rod-kits/connecting-rod-kits-sport-compact/subaru-fa-series-129-00-mm-length-connecting-rod-set-2/
- Rockers and shims (search summary): https://denstoj.com.au/pages/faq-fa-fb-denstoj-rocker-retainer-kit · Oil pressure (search summary): https://www.hagerty.com/media/news/fa24-engine-failures-dont-daunt-the-brz-and-gr86-faithful/
- Recalls: api.nhtsa.gov, read 2026-12-27
