# Toyota MR2 Turbo (SW20) — Acoustics, Lighting & Micro-Details

**Category:** Other
**Researched:** 2026-12-22
**Why:** Full reference dossier (engine/exhaust acoustics, Light-Linked studio & drop-lighting, and semi-hyper-realistic PBR micro-detailing) for Mason's automotive project lineup.
**Related:** [[Car-Model-Creation-Skill-and-QA-Checklist]] · [[Car-Specs-Best-Selling-vs-Social-Media-Builds]] · [[Companion-Traffic-Car-Engine-Sounds]]

---

## Summary
The 2nd-generation **Toyota MR2 Turbo (`SW20`, 1990–1999)** mounts a transverse **`1,998 cc` (`2.0L`) `3S-GTE` twin-scroll turbocharged inline-4** (`200–245 PS`, `7,000–7,200 rpm` redline) directly behind the driver's seats. Its short mid-ship exhaust plumbing produces a punchy, mechanical iron-block 2nd-order bark layered with 1990s **`CT26` / `CT20b` twin-entry turbo whistle** and diverter/BOV flutter; visually, its Ferrari-esque cab-forward wedge, **pop-up headlights**, **T-bar glass roof**, **raised turbo engine lid**, and **Rev 3+ *Kouki* round taillights** shine with crisp retro-90s optical detailing.

---

## Key Findings

### 1. Engine Architecture & Exhaust Acoustics (`3S-GTE` Mid-Ship Turbo I4)
- **Mechanical Blueprint:**
  - **Engine:** `1,998 cc` (`86.0 mm × 86.0 mm` dead-square geometry), `8.5:1` CR (Gen 2 `CT26` ceramic/steel twin-entry turbo @ `~0.75–0.9 bar`, `200 hp` US / `225 PS` JDM; Gen 3 Rev 3+ `CT20b` turbo @ `~0.9–1.0 bar`, `245 PS` @ `6,000 rpm`), cast-iron block + Yamaha-co-developed aluminum 16-valve DOHC head.
  - **Firing Order:** **`1-3-4-2`** (`180°` flat inline-4 crank). Dominant **2nd engine order**:
    $$f_2 = \frac{\text{RPM}}{30}\text{ Hz} \quad (26.7\text{ Hz @ }800\text{ rpm idle} \;\rightarrow\; 240\text{ Hz @ }7,200\text{ rpm redline})$$
- **Mid-Engine Short-Runner Exhaust & 90s Turbo Acoustics:**
  - Because the `3S-GTE` sits transversely inches ahead of the rear bumper, the downpipe-to-muffler path is under `1.5 m`—preserving raw, un-smeared exhaust pulses and prominent **turbo turbine whistle (`2.8–10 kHz`)** right through the twin rear tips.
  - **Twin-Entry Scavenging (`1-4` vs `2-3`):** Separating paired exhaust scrolls prevents pulse interference, giving the `3S-GTE` a clean, punchy midrange growl (far smoother than unequal-length Subaru boxers) punctuated by classic 1990s **compressor surge flutter / pneumatic BOV whoosh** right behind the right-side quarter intake scoop on throttle lift.

### 2. Car-Specific Studio Lighting & Drop-Lighting Rig
- **Hero Paint (`Super Red II 3E5` / `Tropical Blue Metallic` / `Solar Yellow`):** Classic 1990s single-stage or early clearcoat gloss (`Coat Weight = 1.0`, `Coat Roughness = 0.018`, authentic period spray orange-peel `Noise` `Scale 260`, `Strength 0.016`) contrasted against **satin-black (`Roughness 0.45`) beltline rub-strips** (Zenki) or color-matched Kouki mouldings.
- **Light-Linked Ribbon Scrims:** Aim horizontal side gradient scrims to connect the **low pop-up nose wedge**, **deep side air-intake coves** ahead of the rear wheels, and **swept-back Rev 3+ hoop rear spoiler**.
- **Overhead Split Drop-Light Bank + T-Top Glass Speculars:** Position the overhead split drop-light bank (`Z = 2.6 m`) so the two dark-tinted **removable T-Top bronze/smoke glass panels** catch crisp twin specular bars along the roof's center T-bar spine, while a gridded overhead floor drop-pool and warm `2700K` halogen fog/pop-up beams reflect in wet nocturnal Tokyo-expressway asphalt puddles.

### 3. Authentic Micro-Details & Semi-Hyper-Realistic PBR Texturing
- **Pop-Up Headlights & Fluted 1990s Koito Glass Lenses:** Half-sleepy or deployed rectangular pop-up buckets with black powder-coated side shrouds, exposed pivot linkage dark cavities, and **authentic rectangular Fresnel-fluted glass sealed-beam/H4 lenses** (`Wave: Bands` vertical + horizontal optical grid refraction, warm `3100K` halogen filament glow—NOT modern blue LEDs) plus clear/amber bumper turn-signal diffuser lenses with exposed Phillips mounting screws.
- **Raised Turbo Engine Lid, Side Intake Scoops & T-Top Seals:** Iconic **dual-hump raised `3S-GTE` rain-guard engine lid** with slotted heat-extractor vents revealing the aluminum intercooler/intake plumbing beneath; passenger/driver rear-quarter **side intake scoops** with recessed stone-guard grilles; and thick **extruded EPDM matte rubber weatherstripping seals** (`Roughness 0.65`) around the T-Top glass panels.
- **Rev 3+ *Kouki* Round Taillights & Exhaust:** Deep-set 3D circular *Kouki* red/amber tail lamp lenses (`Voronoi`/concentric prismatic retro-reflector inner bump) flanking the gloss-black center garnish panel (`MR2` badge + keyhole cylinder), over twin polished stainless single-wall exhaust tips (or angled JDM titanium-tip `N1` canister with blue heat-oxidized lip).

### 4. Copy-Paste Semi-Hyper-Realistic Prompt (Toyota MR2 SW20 Turbo)
> *"Upgrade the Toyota MR2 Turbo (SW20 Rev 3+ Kouki spec) to semi-hyper-realistic 1990s JDM PBR quality (`Cycles`, `glossy_bounces=8`, `transmission_bounces=8`, `AgX - Punchy`, `Object` coordinates with `(1,1,1)` scale) and Light-Linked drop lighting:*
> *1. **90s JDM Paint, Trim & T-Top Roof:** Apply deep `Super Red II` (`#C90D0D`, `Roughness 0.28`) under period-authentic clearcoat (`Coat Weight 1.0`, `Coat Roughness 0.018`, subtle spray orange-peel `Noise` `Scale 260` on `Coat Normal` `0.015`) with `1.0 mm` panel micro-bevels. Detail the dark-tinted removable **T-Top glass roof panels** (`IOR 1.51`) framed by thick matte-black extruded EPDM rubber weatherstripping seals (`Roughness 0.65`).*
> *2. **Pop-Up Fluted Halogen Optics, Raised Turbo Lid & Kouki Rear:** Give the pop-up headlights rectangular **Koito Fresnel-fluted glass H4 lenses** (crisscross vertical/horizontal optical refraction ribs + warm `3100K` halogen reflector glow) and ribbed amber/clear bumper turn lenses with countersunk screws. Model the signature **raised twin-bulge `3S-GTE` turbo slotted engine lid**, side quarter-panel air-intake scoops with recessed black wire mesh, and deep-set circular **Rev 3+ Kouki taillights** with internal prismatic retro-reflector grids flanking the center garnish lock cylinder. Detail 16/17-inch 5-spoke JDM alloy wheels, radially grooved iron brake discs (`Anisotropy 0.88`), vulcanized high-sidewall performance tires (`Scale 800` rubber micro-grain), and heat-tinted stainless dual exhaust tips with carbon-sooted bores and `AO` cavity dust.*
> *3. **Drop-Lighting Rig:** Suspend a split overhead gradient drop-light scrim bank (Light-Linked to body/T-Top glass), flank with side gradient ribbon scrims sweeping from the low wedge nose into the rear-quarter intake coves and Rev 3 hoop wing, add `55°` wheel/tire brushes, project warm `3100K` IES halogen headlamp beams, and drop a gridded floor light pool onto dark wet-asphalt puddles."*

---

## Important Details / Gotchas
- **Period-Correct `3100K` Halogen vs. Modern `6000K` LED:** Giving an original 1990s SW20 cold blue-white LED projectors breaks period realism instantly unless explicitly building a restomod; fluted `3000K–3300K` warm tungsten-halogen glass optics sell 90s authenticity immediately.
- **Raised Engine Lid = Turbo Tell:** Flat flush engine slats belong to the naturally aspirated `5S-FE` / `3S-GE`; the `3S-GTE` Turbo is identified instantly by the **twin raised longitudinal vented humps** on the rear decklid.

---

## Relevant Links
- Toyota Heritage — MR2 (`SW20` Revision 1–5 & `3S-GTE` Specifications)
- [Automotive-CGI-and-Ferrari-F40-Lighting.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/02-Research/Automotive-CGI-and-Ferrari-F40-Lighting.md)

---

## How This Applies to Mason's Projects
- Complete mid-ship turbo I4 acoustic, drop-lighting, and 90s JDM micro-detailing reference for **Car #3** in [Car-Aero-Project-List.md](file:///C:/Users/Rachel/Desktop/JERRY-MEMORY/01-Projects/Car-Aero-Project-List.md).
