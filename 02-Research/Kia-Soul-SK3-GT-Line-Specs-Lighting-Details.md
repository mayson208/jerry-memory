# Kia Soul (SK3 GT-Line Turbo) — Acoustics, Lighting & Micro-Details

**Category:** Other
**Researched:** 2026-12-22
**Why:** Full reference dossier (engine/exhaust acoustics, Light-Linked studio & drop-lighting, and semi-hyper-realistic PBR micro-detailing) for Mason's automotive project lineup—giving the boxy Kia Soul the exact same serious supercar-grade CGI & engineering treatment as the Ferrari F40!
**Related:** [[Car-Model-Creation-Skill-and-QA-Checklist]] · [[Car-Specs-Best-Selling-vs-Social-Media-Builds]] · [[Companion-Traffic-Car-Engine-Sounds]]

---

## Summary
The 3rd-generation **Kia Soul (`SK3`, 2020+, specifically the `GT-Line Turbo` trim)** runs Hyundai-Kia's **`1,591 cc` (`1.6L`) `G4FJ` Gamma II T-GDI twin-scroll turbocharged inline-4** (`201 hp @ 6,000 rpm`, `265 Nm` from `1,500 rpm`) mated to a 7-speed dry dual-clutch transmission (`DCT`) and a **center-exit twin-pipe rear diffuser**. Acoustically, it delivers a punchy hot-hatch 2nd-order turbo growl with brisk 7-speed DCT shift puffs; visually, treating its upright **cyberpunk-boxy kei/crossover proportions**, **floating blacked-out "airplane-wing" C-pillar**, **ultra-slim brow LED bar**, and **giant wraparound vertical "Boomerang" LED taillights** with commercial supercar studio drop-lighting produces an awesome, high-contrast industrial-design render.

---

## Key Findings

### 1. Engine Architecture & Exhaust Acoustics (`G4FJ` 1.6L T-GDI Turbo I4 / `2.0L Nu` NA Note)
- **Mechanical Blueprint (`GT-Line Turbo` `1.6T` Flagship Spec):**
  - **Engine:** `1,591 cc` (`77.0 mm × 85.4 mm` undersquare low-end torque geometry), `9.5:1` CR (`G4FJ` Gamma II T-GDI), die-cast aluminum block & 16-valve DOHC Dual-CVVT head, direct fuel injection + twin-scroll turbocharger (`201 hp @ 6,000 rpm`, `6,500 rpm` redline). *(Note: 2023+ facelift US non-turbo models use the `1,999 cc` `G4NH` Smartstream `2.0L` MPI `81.0 × 97.0 mm`, `147 hp`, firing `1-3-4-2` with hidden downturn exhaust—the **`1.6T GT-Line Turbo`** is the definitive enthusiast/visual spec because of its exposed **center dual chrome exhaust** and turbo acoustics!)*
  - **Firing Order:** **`1-3-4-2`** (`180°` flat I4 crank). Dominant **2nd engine order**:
    $$f_2 = \frac{\text{RPM}}{30}\text{ Hz} \quad (25\text{ Hz @ }750\text{ rpm idle} \;\rightarrow\; 216.7\text{ Hz @ }6,500\text{ rpm redline})$$
- **Hot-Hatch Induction & Center-Dual Exhaust Signature:**
  - **GDI Injector Tick + Small-Frame Twin-Scroll Spool:** At idle, high-pressure GDI injectors produce a clean, rhythmic sewing-machine mechanical tick; by `1,500–2,200 rpm`, the compact low-inertia twin-scroll turbo spools rapidly with a bright `3.5–11 kHz` compressor whistle.
  - **Center Dual Exhaust & 7-Speed DCT Shift Puffs:** The centrally routed twin-tip rear muffler gives a surprisingly throaty, WRC-lite `120–220 Hz` chesty 4-cylinder thrum under boost, punctuated by crisp `100 ms` 7-speed DCT ignition-retard shift "puffs" and subtle electronic recirculating-valve "chuff" on lift.

### 2. Car-Specific Studio Lighting & Drop-Lighting Rig
- **Hero Two-Tone Paint (`Inferno Red` / `Surf Blue` / `Gravity Gray` + Contrast `Fusion Black` Floating Roof):**
  - The Soul's upright slab sides, stepped wheel-arch boxes, and flat roof behave completely differently from low wedge supercars—if lit with one huge softbox, boxy panels turn flat!
  - **Box-Volume Sculpting Rule:** Use **narrower, tighter-spread (`Spread = 55°–70°`) gradient ribbon scrims** positioned slightly higher than shoulder height so light catches the **stamped squared fender-blister shelves** ("box-on-box" flares) while falling off cleanly down the tall vertical door skins into deep dramatic shadow.
- **Overhead Split Drop-Light Bank + Boomerang Neon Floor Reflections:**
  - Suspend the split overhead drop-light bank (`Z = 3.0 m`) over the **gloss-black contrasting floating roof** (`Coat Weight 1.0`, `Coat Roughness 0.012`), turning the dark roof into an obsidian mirror panel framed by crisp roof-rail highlights.
  - **Signature Night/Studio Payoff:** The Soul's **full-height wraparound red "Boomerang" LED taillights** and **full-width razor-thin front LED brow bar** look legitimately cyberpunk in a dark wet-asphalt drop-pool—casting tall vertical crimson pillars and a sharp horizontal cyan-white blade across the wet floor puddles!

### 3. Authentic Micro-Details & Semi-Hyper-Realistic PBR Texturing
- **Split-Level Front Optics & GT-Line Honeycomb Grille:** Razor-thin upper **brow LED DRL strip + chrome/satin bridge bar** spanning hood-edge to hood-edge, paired with **stacked twin-pod LED low/high-beam projector cubes** recessed separately inside the lower bumper corners; massive trapezoidal lower **GT-Line two-tone mesh grille** (gloss-black outer frame + satin dark-gunmetal cross-hatch mesh over aluminum radiator/intercooler fins) accented by a **crimson-red lower splitter trim blade**.
- **Floating "Airplane-Wing" C-Pillar & Wraparound Boomerang LED Taillights:** Textured gloss-black C-pillar garnish insert (creating the floating-roof gap, embossed `SOUL` micro-script trim badge), **crimson-red side-sill accent spears**, and massive **3D vertical boomerang LED tail lamps** framing the gloss-black "island" rear hatch glass surround (`IOR 1.51` with ceramic frit border, rear wiper arm, and defroster lines).
- **18-Inch GT-Line Machined-Face Alloy Wheels & Center Dual Chrome Tips:** Intricate **5-split-spoke 18-inch machined-diamond-cut / gloss-black pocket alloy wheels** (red center-cap ring accent on GT-Line), ventilated front iron brake rotors (`Anisotropy 0.88`), `235/45R18` all-season/performance tires (`Scale 800` rubber micro-grain + fine siped tread blocks), and **centrally mounted twin trapezoidal/oval chrome exhaust finishers** integrated into a satin-silver/matte-black rear diffuser valance.

### 4. Copy-Paste Semi-Hyper-Realistic Prompt (Kia Soul SK3 GT-Line Turbo)
> *"Upgrade the Kia Soul (`SK3` `GT-Line Turbo` two-tone spec) to semi-hyper-realistic commercial automotive CGI quality (`Cycles`, `glossy_bounces=8`, `transmission_bounces=8`, `AgX - Punchy`, `Object` coordinates with `(1,1,1)` scale) and Light-Linked supercar-grade drop lighting:*
> *1. **Two-Tone Paint, Squared Fender Blisters & Floating Black Roof:** Apply vibrant `Surf Blue` or `Gravity Gray` metallic (`Base Normal` micro-flake `0.012`) on the lower body paired with a contrasting `Fusion Black` floating roof and C-pillar "airplane-wing" garnish under high-gloss clearcoat (`Coat Weight 1.0`, `Coat Roughness 0.014`, realistic OEM spray orange-peel `Coat Normal` `0.013`) and `1.0 mm` panel micro-bevels. Accent the lower front lip and rocker side-sills with the signature `GT-Line` crimson-red trim blades.*
> *2. **Cyberpunk Brow DRLs, Stacked Bumper Projectors & Boomerang LED Taillights:** Up front, detail the razor-thin hood-line **LED DRL light bar** (`6000K`), lower bumper-mounted **stacked multi-cube LED projector pods** (`IOR 1.49` lenses), and wide trapezoidal `GT-Line` cross-hatch mesh grille exposing the aluminum intercooler and radiator cores behind. Out back, build the massive **full-height wraparound vertical Boomerang LED taillights** (segmented internal red LED diffuseroptics, `Emission Strength 6.5`) framing the gloss-black "island" rear hatch glass (complete with ceramic frit border, defroster lines, and rear wiper) above **center-mounted dual chrome exhaust tips** (carbon-sooted inner bores `Roughness 0.90`) set in a texturedmatte-black/satin rear diffuser.*
> *3. **18-Inch Machined GT-Line Wheels, Brakes & Siped Tires:** Model 18-inch `GT-Line` diamond-cut machined / gloss-black pocket alloy wheels (with red center-cap accent ring), radially grooved iron brake discs (`Anisotropy 0.88`), and `235/45R18` vulcanized rubber tires (`Scale 800` micro-grain bump, multi-sipe tread blocks, embossed sidewalls) with `AO` crevice dust.*
> *4. **Box-Volume Drop-Lighting Rig:** Suspend a split overhead gradient drop-light scrim bank (`Z = 3.0 m`, Light-Linked to body/floating black roof), flank with tight-spread (`60°`) horizontal gradient ribbon scrims positioned to highlight the stamped squared wheel-arch shelves while letting the tall lower doors fall into dramatic high-contrast gradient shadow, add `55°` wheel brushes, and project a gridded overhead drop-pool onto dark wet-asphalt puddles reflecting the front LED brow blade and tall red Boomerang taillights."*

---

## Important Details / Gotchas
- **Boxy Slab Lighting Trap:** Never light the Kia Soul's flat vertical doors with giant wide-spread side softboxes—it turns the entire side profile into a flat billboard. Narrow, sharp-horizon ribbon scrims catching **only the upper shoulder shelf and squared fender-arch blisters** make boxy cars look menacing and sculptural.
- **`GT-Line Turbo` Center Dual Exhaust vs. Base Hidden Pipe:** Standard non-turbo SK3 Souls hide a single downturned pipe behind the bumper; use the **`GT-Line Turbo` twin center-exit diffuser** so rear and rear-3/4 views match the sporty aesthetic of the rest of the 8-car lineup.

---

## Relevant Links
- Kia Media Engineering — 3rd-Gen Soul (`SK3` `GT-Line 1.6T` `G4FJ` Specifications)
- [Automotive-CGI-and-Ferrari-F40-Lighting.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/02-Research/Automotive-CGI-and-Ferrari-F40-Lighting.md)

---

## How This Applies to Mason's Projects
- Complete `1.6T` hot-hatch acoustic, boxy-volume drop-lighting, and cyberpunk-LED micro-detailing reference for **Car #8** in [Car-Aero-Project-List.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/01-Projects/Car-Aero-Project-List.md)—ensuring the Kia Soul sits cohesively right alongside the F40, GT500, DB12, and GT-R!
