# Retro JDM Style Car Modeling & Design Hub

**Category:** Tools & Libraries
**Researched:** 2026-12-22
**Why:** Permanent master design bible in JERRY's memory backing up everything from Rachel's retro-JDM / Ferrari F40-style 3D car modeling project: exact visual style specs, the `/car-model-creation` skill & headless Blender 5.3 QA test suite, best-selling vs. viral social media specs for all 9 cars, acoustics, drop-lighting, and semi-hyper-realistic PBR texturing references.

---

## Summary
This hub consolidates the complete visual, geometric, acoustic, and QA architecture for Rachel's 9-car lineup (**Ferrari F40** baseline + **8 cars** from `01-Projects/Car-Aero-Project-List.md`). Every car follows the **exact Ferrari F40 retro-JDM cel-shaded + electric-cyan-outline aesthetic** (`carkit.py` + `make_sheet.py`) by default, backed by a **zero-token headless Blender 5.3 pre-render QA suite (`verify_car_pre_render.py`)** that mathematically validates chassis proportions, side-silhouette IoU, wheel rotation, stationary brake calipers, and rotation-locked textures *before* any image is rendered.

---

## Key Findings

### 1. Locked Retro-JDM / Ferrari F40 Graphic Style Spec (Default Pipeline)
- **Pipeline:** `C:\Users\Rachel\Desktop\Coding\jerry\tools\blender\cars\carkit.py` + `make_sheet.py` (Blender `5.3+`, Pillow, NumPy) and `export_f40.py` for companion `.glb` toon exports.
- **Turnaround Sheet Format:** `3000 × 1400` PNG (`3 × 2` grid of `1000 × 700` cells) in exact order:
  - Top row: `Front three-quarter` (`front34`), `Front` (`front`), `Side` (`side`)
  - Bottom row: `Rear three-quarter` (`rear34`), `Rear` (`rear`), `Top` (`top`)
  - Clean small top-left view label (`+26, +14`) per cell.
- **Exact Color & Edge-Line Standards:**
  - **Background:** Solid dark navy **`#0c0e1b`** (`RGB 12, 14, 27`).
  - **Outer Silhouette Rim:** Electric cyan **`#109cff`** (`RGB 16, 156, 255`, `4.2 px` dilated silhouette border).
  - **Interior Crease / Panel Lines:** Deep electric blue **`#097ad6`** (`RGB 9, 122, 214`, `1.6 px` drawn from part-ID transitions & depth jumps `> 12 mm`; suppressed inside wheel spokes/rivets via `id == 4095` so fine rims stay readable).
  - **Shading & Underglow:** Flat/stepped cel-shaded toon colors, dark-blue tinted glass, warm amber-yellow headlights, red taillights, and optional JDM road underglow (`underglow` hex soft-blurred `34 px` wide pool + `11 px` bright core screened onto the background under the car, tucked `30–40 mm` inboard of rockers so tire contact stays grounded).

### 2. Automated Pre-Render QA Skill (Zero-Token Verification Before Rendering)
- **Live Global Skill:** [SKILL.md](file:///C:/Users/Rachel/.claude/skills/car-model-creation/SKILL.md) (`/car-model-creation`)
- **Executable Headless Test Runner:** [verify_car_pre_render.py](file:///C:/Users/Rachel/.claude/skills/car-model-creation/scripts/verify_car_pre_render.py)
- **Full QA Design Note:** [Car-Model-Creation-Skill-and-QA-Checklist.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/02-Research/Car-Model-Creation-Skill-and-QA-Checklist.md)
- **5 Blocking Pre-Render Suites (`~1.1s`, ~15 lines of plain text, 0 vision tokens):**
  1. **Chassis Dimensions & 19-Station BVH Scan:** `Length`, `Body Width (excl. mirrors)`, `Roof Height`, `Wheelbase` (`±2%` / `±20 mm`), closed bodywork continuity, `< 8 mm` bilateral left/right symmetry, and optional `--profile-json` station accuracy.
  2. **`15ms` BVH Side-Silhouette IoU (`--ref-side-image`):** Projects 3D car onto an orthographic BVH ray grid and scores `IoU >= 0.88` across `front_third`, `cabin_mid`, and `rear_third` against any side reference photo.
  3. **Grounding & Circularity:** 4 tires at `Z = 0.0 m ± 3.5 mm`, circularity `< 8 mm`, chassis clearance `35–300 mm`.
  4. **Live `37°` & `90°` Wheel Spin + Stationary Calipers (`--require-rotatable-wheels`):** Hub origin within `2.0 mm` of radial center (`transform_apply(location=False, ...)`!), radial wobble `< 4.5 mm`, local vertex drift `< 0.05 mm`, and **`0.0 mm` caliper movement**.
  5. **Anti-Swimming Texture & Shader Audit:** Applied `(1, 1, 1)` scale, valid `Material Output`, clamped paint micro-bumps (`<= 0.065`), wheel-locked `TexCoord` (no `Camera`/`Window` or chassis-pinned `Object`), and axle-aligned brake-rotor `Wave Rings` (`X`/`Y`, never `Z`).

### 3. Complete 9-Car Master Roster (Factory Best-Seller vs. Viral Social Media Build)

| # | Car | Best-Selling Factory Spec | Viral Social Media / Enthusiast Build | Recommended F40-Style Turnaround Spec | Dedicated Vault Dossier |
|---|---|---|---|---|---|
| **0** | **Ferrari F40** *(Baseline)* | **Rosso Corsa (`#C80808`)**, 17" silver 5-spoke Speedline center-locks, stock integrated wing | **F40 LM / Liberty Walk F40:** fixed clear Perspex lamps, deep front splitter + canards, oversized adjustable wing | **Rosso Corsa (`#C80808`)** lowered flush stance + red Brembos *(anchor baseline)* | [[Ferrari-F40-Engine-and-Exhaust-Acoustics]], [[Automotive-CGI-and-Ferrari-F40-Lighting]], [[Ferrari-F40-Micro-Details-and-Realistic-Texturing]] |
| **1** | **2022 S550 Shelby GT500** | **Brittany Blue (`EB`)** w/ white stripes (`~1,249` units), Shadow Black (`398`), Oxford White (`395`); CFTP carbon wheels/GT4 wing | **Code Orange** / **Eruption Green** / **Brittany Blue** on brushed-bronze **HRE / BC Forged** 20s, GT4 carbon wing + splitter wickers | **Code Orange (`#E04618`)** or **Brittany Blue w/ White Stripes**, carbon GT4 wing & bronze/carbon 20s | [[Ford-Mustang-Shelby-GT500-S550-Specs-Lighting-Details]] |
| **2** | **Aston Martin DB12** | **Aston Martin Racing Green / Iridescent Emerald**, Aluminite Silver; 21" forged Y-spokes, titanium vaned grille | **Mansory / Q-Bespoke:** **AMR Green** or **Satin Liquid Mercury**, forged-carbon aero pack (splitter/skirts/lip), 22" gloss-black/bronze forged wheels | **Iridescent Emerald (`#0E5A42`)** + satin-bronze forged Y-spokes + bronze CCB calipers + subtle carbon lip | [[Aston-Martin-DB12-Specs-Lighting-Details]] |
| **3** | **Toyota MR2 Turbo (`SW20`)** | **Super Red II (`3E5`)**, Black (`202`), Super White II (`040`); Rev 3+ Kouki tails, hoop wing | **90s JDM `TRD 2000GT` / `Bomex` + `Border`:** Super Red II / Tropical Blue, Bomex front bumper & skirts, TRD widebody/wing, sleepy pop-ups, **Work Meister S1** or **bronze TE37s** | **Super Red II** or **Tropical Blue**, Bomex aero + Rev 3 Kouki tails + deep-dish Work Meister S1 / bronze TE37s | [[Toyota-MR2-SW20-Turbo-Specs-Lighting-Details]] |
| **4** | **BMW M4 Competition (`G82`/`G80`)** | **Brooklyn Grey** (volume) & **Isle of Man Green** (hero); stock vertical kidneys, CFRP roof, 826M bi-color wheels | **Isle of Man Green** or **Brooklyn Grey** w/ **Adro bumper** or **Vorsteiner carbon grille**, **Yellow CSL DRLs**, CSL laser tails, bronze forged multi-spokes | **Isle of Man Green (`#0E5B45`)** (or São Paulo Yellow) + Vorsteiner/CSL grille + Yellow DRLs + bronze forged wheels | [[BMW-G82-G80-M4-Specs-Lighting-Details]] |
| **5** | **Nissan 350Z (`Z33`)** | **Silverstone**, Super Black, Pearl White; **Le Mans Sunset** copper-orange hero paint | **Pandem / Rocket Bunny** widebody + ducktail **OR Nismo V3** OEM+ in Pearl White / Nardo Grey / Copper, slammed on **deep-dish Work Meister S1** or **TE37s** + single burnt-Ti exit | **Le Mans Sunset Copper (`#D95B1A`)** or **Pearl White**, Nismo V3 / Pandem ducktail + deep-dish Work Meister S1s + gold Brembos | [[Nissan-350Z-Z33-Specs-Lighting-Details]] |
| **6** | **Toyota GR Supra (`A90`)** | **Absolute Zero White** (top seller), Nocturnal Black, Renaissance Red 2.0; stock 19" forged wheels | **Absolute Zero White**, **Phantom Matte Gray**, or **Nocturnal Black** w/ **StreetHunter** notched carbon duckbill/wing or **Adro** aero, **Work Meister S1 3P (silver/polished lip)** or **Work VS-XX (black mesh/bronze lip)**, burnt-Ti dual tips, `#a63cff` purple underglow | **Phantom Matte Gray** or **Absolute Zero White** + notched carbon duckbill + Work Meister S1 / bronze-lip VS-XX + `#a63cff` purple underglow | [[Toyota-GR-Supra-A90-Specs-Lighting-Details]] |
| **7** | **Nissan GT-R (`R35`)** | **Super Black (`KH3`)**, Ultimate Metal Silver (`KAB`), Dark Metal Gray (`KAD`), Pearl White (`QX1`) | **Bayside Blue**, **Millennium Jade**, or Pearl White w/ **Liberty Walk `LB-Silhouette Works`** or **Varis `Kamikaze-R` / NISMO** carbon aero, TE37 Ultra / 3-piece wheels, orange Brembos, burnt-Ti quad tips | **Bayside Blue (`#1552B8`)** or **Millennium Jade**, NISMO/Varis carbon aero + 4-ring afterburner tails + orange Brembos + burnt-Ti quad tips | [[Nissan-GTR-R35-Specs-Lighting-Details]] |
| **8** | **Kia Soul (`SK3 GT-Line`)** | **Snow White Pearl** & **Gravity Gray**; signature **Two-Tone Surf Blue or Inferno Red + Fusion Black Roof** (`GT-Line`) | **Ironic Viral "Bagged VIP / Street Box":** **Alien Green (`#78C832`)** or **Two-Tone Surf Blue + Black Roof**, slammed on air w/ deep-dish chrome/bronze VIP multi-spokes, GT-Line red sill blades, center dual exhaust, neon underglow | **Two-Tone Surf Blue** (or **Alien Green**) + **Fusion Black Floating Roof**, GT-Line center dual exhaust + Boomerang LEDs + slammed VIP bronze/silver multi-spokes | [[Kia-Soul-SK3-GT-Line-Specs-Lighting-Details]] |

### 4. Supporting Reference Guides in `02-Research/`
- **Best-Seller vs. Viral Social Media Full Breakdown:** [Car-Specs-Best-Selling-vs-Social-Media-Builds.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/02-Research/Car-Specs-Best-Selling-vs-Social-Media-Builds.md)
- **Optional Photoreal PBR & Automotive Drop-Lighting Rig:** [Automotive-CGI-and-Ferrari-F40-Lighting.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/02-Research/Automotive-CGI-and-Ferrari-F40-Lighting.md)
- **Optional Semi-Hyper-Realistic PBR Micro-Detailing:** [Ferrari-F40-Micro-Details-and-Realistic-Texturing.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/02-Research/Ferrari-F40-Micro-Details-and-Realistic-Texturing.md)
- **General Blender QA, Edge Smoothing, Neon & Animation:** [Blender-Model-QA-and-Polish-Prompting.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/02-Research/Blender-Model-QA-and-Polish-Prompting.md), [Blender-Neon-and-Selective-Emission-Terms.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/02-Research/Blender-Neon-and-Selective-Emission-Terms.md), [Blender-Animation-Fundamentals-and-Prompting.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/02-Research/Blender-Animation-Fundamentals-and-Prompting.md)

### 5. Master Copy-Paste Prompt (For Any Future Car in This Project)
> *"Use `/car-model-creation` to build/revamp the **[Car Name]** in the **exact Ferrari F40 retro-JDM turnaround graphic style** (`make_sheet.py`: `3000×1400` 6-view sheet, `#0c0e1b` dark navy, `#109cff` outer / `#097ad6` inner cyan-blue outlines). Apply the **[Factory Best-Seller / Viral Social Media]** spec from `Retro-JDM-Style-Car-Modeling-Design.md` (color, body kit/wing, multi-piece wheels, brake calipers, and optional tucked JDM underglow). Before running `make_sheet.py`, run `verify_car_pre_render.py` in headless Blender 5.3 with published `--length`, `--width`, `--height`, `--wheelbase` (plus `--ref-side-image` / `--require-rotatable-wheels` as applicable) and fix every `[FAIL]` in plain text until `exit code 0`."*

---

## Important Details / Gotchas
- **Keep Dark Navy Contrast High:** Avoid gloss-black body paint as the primary hue on `#0c0e1b` turnaround sheets unless paired with strong contrasting aero/lip/wheel colors or JDM road underglow—vibrant jewel tones (`Code Orange`, `Brittany Blue`, `Iridescent Emerald`, `Isle of Man Green`, `Le Mans Sunset`, `Bayside Blue`, `Surf Blue` / `Alien Green`, `Absolute Zero White` / `Phantom Matte Gray`) pop cleanly against the `#109cff` cyan outlines.
- **Zero-Token Discipline:** Always iterate on chassis curves, wheel pivots, and material node graphs via `verify_car_pre_render.py` (`~1.1s` plain text) before burning tokens inspecting `3000×1400` sheet renders.

---

## Relevant Links
- [Car-Aero-Project-List.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/01-Projects/Car-Aero-Project-List.md)
- [SKILL.md](file:///C:/Users/Rachel/.claude/skills/car-model-creation/SKILL.md)
- [verify_car_pre_render.py](file:///C:/Users/Rachel/.claude/skills/car-model-creation/scripts/verify_car_pre_render.py)
- [make_sheet.py](file:///C:/Users/Rachel/Desktop/Coding/jerry/tools/blender/cars/make_sheet.py)

---

## How This Applies to Rachel's Projects
- Serves as the permanent single-entry index in JERRY's memory for Rachel's retro-JDM car-modeling, turnaround-sheet, companion `.glb`, and future aerodynamics visualization projects.
