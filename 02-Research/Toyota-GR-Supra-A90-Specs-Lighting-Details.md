# Toyota GR Supra (A90 / J29) — Acoustics, Lighting & Micro-Details

**Category:** Other
**Researched:** 2026-12-22
**Why:** Full reference dossier (engine/exhaust acoustics, Light-Linked studio & drop-lighting, and semi-hyper-realistic PBR micro-detailing) for Mason's automotive project lineup.
**Related:** [[Car-Model-Creation-Skill-and-QA-Checklist]] · [[Car-Specs-Best-Selling-vs-Social-Media-Builds]] · [[Companion-Traffic-Car-Engine-Sounds]]

---

## Summary
The 5th-generation **Toyota GR Supra (`A90` / `J29`, 2020+)** is powered by the **`2,998 cc` (`3.0L`) `B58B30` single twin-scroll turbocharged inline-6** (`382 hp` on `2021+` 6-port `B58B30O1`, `7,000 rpm` redline). Unlike the dual-turbo `S58` M4, the `B58`'s single twin-scroll turbine cleanly merges both 3-cylinder pulse groups into a **velvety, deep, turbine-smooth inline-6 wail** with pronounced turbo induction whoosh and aggressive Sport-mode overrun gunshots; visually, its extreme **double-bubble roof**, wide **rear fender haunches**, **integrated ducktail trunk lip**, and **6-lens LED headlights** are built specifically to bend sweeping studio light ribbons.

---

## Key Findings

### 1. Engine Architecture & Exhaust Acoustics (`B58B30O1` 3.0L Twin-Scroll Inline-6)
- **Mechanical Blueprint:**
  - **Engine:** `2,998 cc` (`82.0 mm × 94.6 mm` long-stroke torque geometry), `10.2:1` CR (`2021+` `382 hp` 6-port cylinder head `B58B30O1`; early `2020` `335 hp` 2-port head `B58B30M1` had `11.0:1` CR), closed-deck aluminum block with wire-arc sprayed iron cylinder walls, `350 bar` direct injection, Valvetronic + Double-VANOS.
  - **Firing Order:** **`1-5-3-6-2-4`** (`120°` intervals). Dominant **3rd engine order**:
    $$f_3 = \frac{\text{RPM}}{20}\text{ Hz} \quad (35\text{ Hz @ }700\text{ rpm idle} \;\rightarrow\; 350\text{ Hz @ }7,000\text{ rpm redline})$$
- **Single Twin-Scroll Smoothness vs. `S58` Rasp:**
  - Separating front cylinders (`1-2-3`) and rear cylinders (`4-5-6`) into two scrolls feeding **one single turbine wheel and single large downpipe** eliminates dual-pipe phase rasp, producing a **creamy, deep baritone howl** reminiscent of the classic `2JZ-GTE`, paired with prominent compressor spool whistle (`2.5–9.5 kHz`), electronic wastegate flutter, and Sport-mode **valved dual-exit overrun pops and ZF `8HP` upshift barks**.

### 2. Car-Specific Studio Lighting & Drop-Lighting Rig
- **Hero Paint (`Stratosphere Blue`, `Renaissance Red 2.0`, or `Phantom Matte Gray`):**
  - *`Stratosphere` / `Renaissance`:* High-depth clearcoat (`Coat Weight 1.0`, `Coat Roughness 0.013`) over rich pigment.
  - *`Phantom Matte Gray`:* Factory satin-matte clearcoat (`Metallic 0.65`, **`Coat Weight 0.85`, `Coat Roughness 0.28`**), which turns harsh lines into liquid silk wraps across the A90's extreme compound curves!
- **Light-Linked Ribbon Scrims:** The A90 has some of the wildest compound fender curves of any modern sports car—angle side gradient ribbon scrims specifically to sweep over the **clamshell front fender arch**, dip into the **deep door-cove channel**, and explode across the **massive rear quarter-panel haunch** up into the **upturned ducktail spoiler**.
- **Overhead Split Drop-Light Bank + Floor Drop Pool:** Align the two parallel overhead drop-light strips (`Z = 2.7 m`) directly over the **two raised domes of the 2000GT-inspired Double-Bubble Roof** so each bubble catches its own distinct longitudinal highlight spine! Pair with a gridded wet-asphalt floor drop-pool and subtle warm/red bounce around the **F1-style center rear LED rain/reverse lamp**.

### 3. Authentic Micro-Details & Semi-Hyper-Realistic PBR Texturing
- **6-Cluster LED Headlight Array & F1 Rear Center Fog/Reverse Lamp:** Each headlight housing contains **6 distinct rectangular jewel-like LED projector lenses** (`3` inner + `3` outer) underlined by a hooked white LED DRL eyebrow strip (`6000K`) inside dark smoked-chrome housings (`IOR 1.49` outer lens); out back, a **Formula-1-style central square LED dot-cluster** sits low between the aggressive matte-gray/textured rear diffuser fins.
- **Authentic Functional vs. Factory-Blocked Mesh Vents (Crucial A90 Tell!):** A famous real-world A90 quirk is that while the lower center/outer cooling intakes have **open hexagonal mesh revealing aluminum radiator/heat-exchanger cores**, the narrow **hood trailing vents, outer headlight teardrop vents, door-edge vents, and rear-bumper exit vents use blind (solid-backed) satin-black ABS hexagonal honeycomb inserts** (`Roughness 0.48`). Modeling that contrast between open radiator grilles and recessed blind honeycomb inserts instantly screams real A90 knowledge!
- **19-Inch Forged Twin-Spoke Wheels, Red `GR Supra` Brembos & Brushed `100 mm` Tips:** Forged 19-inch **two-tone machined/matte-black split 5-twin-spoke wheels** (`2023+` lightweight forged multi-spoke option also valid), **4-piston red Brembo front calipers** with white `Supra` / `GR` script over radially grooved iron discs (`Anisotropy 0.90`), Michelin Pilot Super Sport tires (`Scale 800` rubber grain), and dual **`100 mm` brushed stainless beveled exhaust canons** with carbon-sooted inner bores.

### 4. Copy-Paste Semi-Hyper-Realistic Prompt (Toyota GR Supra A90 3.0 Premium)
> *"Upgrade the Toyota GR Supra (`A90` / `J29` 3.0 Premium) to semi-hyper-realistic PBR quality (`Cycles`, `glossy_bounces=8`, `transmission_bounces=8`, `AgX - Punchy`, `Object` coordinates with `(1,1,1)` scale) and Light-Linked drop lighting:*
> *1. **Compound-Curve Paint, Clamshell Hood & Double-Bubble Roof:** Apply deep `Stratosphere Blue` metallic (`Voronoi` blue-violet micro-flake `Base Normal` `0.013`) under glassy clearcoat (`Coat Weight 1.0`, `Coat Roughness 0.014`, fine orange-peel `Coat Normal` `0.011`) with `0.9 mm` micro-bevels along the wide clamshell hood shut-line, double-bubble roof domes, and upturned integrated ducktail trunk spoiler.*
> *2. **6-Lens Jewel LED Headlights, Open vs. Blind Honeycomb Vents & F1 Rear Lamp:** Inside clear polycarbonate headlamp covers (`IOR 1.49`), build the **6-cluster rectangular jewel LED projector pods** bordered by the hooked white DRL light-guide blade. Open the main lower front cooling grilles to reveal multi-row aluminum radiator/intercooler fins, while accurately giving the teardrop headlight vents, hood extractors, and door-trailing vents **recessed blind satin-black ABS hexagonal honeycomb inserts** (`Roughness 0.48`). Out back, detail the slim wraparound LED taillights and the low center **F1-style multi-dot LED reverse/rain lamp** framed by textured dark diffuser strakes.*
> *3. **19-Inch Forged Wheels, Red Brembos & Brushed `100 mm` Tips:** Shade 19-inch forged bi-color split-spoke wheels (machined alloy faces vs satin-black pockets), red 4-piston Brembo calipers over radially grooved iron brake rotors (`Anisotropy 0.90`), Michelin Pilot Super Sport tires (`Scale 800` vulcanized rubber grain + embossed sidewalls), and dual `100 mm` brushed stainless beveled exhaust tips (`Anisotropy 0.75`) with carbon-sooted bores and `AO` cavity dust.*
> *4. **Drop-Lighting Rig:** Suspend a split overhead gradient drop-light scrim bank (Light-Linked to body/glass so each strip paints a clean highlight down one dome of the **double-bubble roof** and clamshell hood), flank with curved side gradient ribbon scrims sweeping over the massive rear haunches into the ducktail lip, add `55°` wheel/Brembo brushes, and project a gridded overhead drop-pool onto dark wet-asphalt puddles."*

---

## Important Details / Gotchas
- **Clamshell Hood Shut-Line:** The A90 Supra's hood wraps all the way down over the top of the front wheel arches (true clamshell hood)—do not cut traditional high fender-top hood seams, or the front three-quarter reflection continuity breaks.
- **`B58` vs. `S58` Acoustic Distinction:** Even though both are 3.0L BMW-architecture inline-sixes (`1-5-3-6-2-4`), the Supra's single twin-scroll `B58` is noticeably **deeper and creamier** than the M4's dual-mono-scroll `S58` metallic rasp.

---

## Relevant Links
- Toyota GAZOO Racing — GR Supra (`A90` / `B58B30O1`) Technical Specifications
- [Automotive-CGI-and-Ferrari-F40-Lighting.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/02-Research/Automotive-CGI-and-Ferrari-F40-Lighting.md)

---

## How This Applies to Mason's Projects
- Complete `B58` twin-scroll acoustic, compound-curve drop-lighting, and factory micro-detailing reference for **Car #6** in [Car-Aero-Project-List.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/01-Projects/Car-Aero-Project-List.md).
