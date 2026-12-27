# ASCII UI Filters, Physical Media Looks, and Workbench Micro-Controls

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-24
**Why:** Designing a studio-grade ASCII filter and look system where every pixel comes strictly from characters (zero painted backdrops), every look translates a real physical or display medium across both grid-rasterized 3D meshes and free-placed procedural glyphs, and minimal Workbench micro-controls give artists real creative agency.
**Related:** [[ASCII-Art-Mastery-Hub]] · [[ASCII-ANSI-Composition-Negative-Space-and-Palettes]] · [[ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]] · [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]]
**Asked as:** ASCII filters · ASCII look presets · CRT look · retro terminal look · Risograph look

---

## Summary

In amateur ASCII generators, "filters" are cheap post-processing tints slapped over a single text pass—a flat green multiply for "Terminal", a modulo string wrap for "Words", or opaque pastel rectangles on cream for "Ink". Worse, hybrid engines that mix 3D grid-cell shaders with free-placed instanced glyphs (`Loose` / procedural character arrays) often forget to route style uniforms into the instanced glyph pipeline, causing filter buttons to break, turn pitch-black, or wash out into white-on-cream ghosts.

Best-in-class creative tools (**Efecto**, **Studio AAA's Dither Boy**, **Andreas Gysin's `play.core`**, **Lucas Pope's *Return of the Obra Dinn***, **Kyzrati's *REXPaint***, and **TouchDesigner** textmode networks) follow three foundational laws:
1. **Pure Character Integrity (Zero Backdrop Cheat):** Nothing lies behind the letters. Empty space is pure `#000000` light-trap black (emissive looks) or bare textured paper (subtractive print looks)—never a downsampled raster image or solid cell-background blocks.
2. **Authentic Medium Physics Across Every Glyph Pipeline:** Each look models the actual transfer function of a physical or optical medium—**Dual-Ink Neon**, **P31/P3 Vector CRT Phosphor**, **Rutt-Etra Oscilloscope Scan-Row Trace**, **Structural Code-Weave Typography**, and **Two-Tone Risograph / Intaglio Print**—unified across both grid-sampled 3D meshes and free-placed instanced glyphs.
3. **Curated Presets + 3 High-Leverage Micro-Controls:** Presets configure a complete medium, while 2–3 ruled monospaced sliders (**Tone / Crunch**, **Glow / Ink**, **Edge / Relief**) transform static buttons into a responsive creative instrument.

---

## 1. Why ASCII Filter Presets Feel Sloppy (The 5 Root Causes)

| Failure Mode | Visual Symptom | Professional Fix |
|--------------|----------------|------------------|
| **1. Painted-Backdrop Overlay** | Overlaying semi-transparent digits (`1–9`) or characters onto a full-res shaded image feels like a watermarked video, and renders **100% blank black** when a scene emits pure procedural characters without meshes. | Retire backdrop-dependent modes; replace with pure character **Oscilloscope / Rutt-Etra Trace** or **CAD Blueprint** where displaced glyphs *are* the geometry. |
| **2. Free-Glyph (`Loose`) Style Amnesia** | Instanced/rotated glyphs bypass grid-cell shaders, ignoring monochrome CRT phosphors, word weaving, and ink luminance inversion (producing invisible white letters on cream paper!). | Route unified medium uniforms (`u_style`, `u_mono`, `u_ink`, `u_trace`, `u_tone`, `u_edge`) into **both** grid-card and free-card vertex/fragment shaders before bloom/paper compositing. |
| **3. Contour & Moat Collapse** | Switching away from the default look disables `/ \ \| _ -` edge voting and 1-cell black occlusion moats, collapsing crisp 3D petals and architecture into blurry character soup. | Keep **structural edge extraction + asymmetric black moats** active across *all* looks (`glow`, `terminal`, `trace`, `words`, `ink`), changing how edges are *inked*, not deleting them. |
| **4. Naive Tint & Cell-Box Wash** | "Terminal" multiplies RGB by `#39ff7a * cos(y)` (flat, muddy); "Ink" paints `85%` opaque pastel rectangles behind every glyph cell (blocky low-res mosaic). | Model real **P31 phosphor beam blow-out + aperture grille** for CRT, and **zero-box subtractive luminance inversion + 2-ink Riso registration** on bare paper for Ink. |
| **5. Dead Static Preset Buttons** | Clicking 1–5 offers zero fine-tuning; users cannot tighten tonal bands, boost contour ink, or dial bloom/bleed per piece. | Add **3 compact ruled micro-dials** (`tone`, `glow`, `edge`) + polarity/frame controls in the coding workbench panel. |

---

## 2. Lessons From Best-in-Class Creative Filter Tools

### Studio AAA (*Dither Boy*) & *Efecto*
- **Why they feel like pro instruments:** Presets are never isolated shader hacks; selecting a preset loads a coordinated tuple of *(tonal quantization curve, structural edge weight, palette/ink transfer, optical finish)*, while keeping primary sliders live so the artist can immediately push contrast or bleed for a specific subject.
- **Tonal Pre-Conditioning Beats Post-Tinting:** Changing input contrast and step count *before* glyph selection alters character density and negative space—producing dramatic graphic shifts that post-hoc RGB tinting can never achieve.

### Lucas Pope (*Return of the Obra Dinn*)
- **Separate Structure From Tone:** *Obra Dinn* keeps 1-bit dithering legible in motion by rendering explicit wireframe/normal-crease contours on a dedicated structural path while snapping surface lighting into hard tonal bands. Applied to ASCII looks, **contours (`/ \ | _ -`) must survive every filter mode**, acting as ink keylines in print looks and bright vector strokes in CRT/oscilloscope looks.

### Andreas Gysin (`play.core`) & Kyzrati (*REXPaint*)
- **The Ruled Coding Workbench:** Minimalist textmode tools reject skeuomorphic knobs, nested cards, and drop shadows. Every control lives in a strict monospaced table divided by `1 px` hairlines: `name | hairline track + square handle | numeric value`, keeping live code visible right below the controls.

---

## 3. Five Authentic Media Translations Into Pure Character Art

All five looks below obey the **Zero-Backdrop Law**: every lit or inked pixel on screen comes strictly from a rendered glyph (or its tight optical bloom / paper contact).

### Look 1 — Signature Dual-Ink Neon (`glow`)
- **Medium:** High-voltage gas-discharge neon & crisp ANSI graphic illustration on `#000000` void.
- **Mechanics:**
  - **Stepped flat hues** (`1.3×` chroma boost, 5 quantized value bands) separated by 1-cell asymmetric black moats ([[02-Research/ASCII-ANSI-Composition-Negative-Space-and-Palettes|ASCII-ANSI-Composition-Negative-Space-and-Palettes]]).
  - **Dual-ink contour Pop:** Contour strokes (`/ \ | _ -`) lift toward white-hot or complementary electric rim highlights (`u_edge` micro-control dials contour brightness & crispness), while bright interior strokes desaturate at their spine toward white (`RGB 1, 1, 1`) with tight black-floor bloom ([[02-Research/ASCII-MSDF-Glyphs-and-Black-Floor-Bloom|ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]]).
  - **No muddy cell boxes:** Eliminate heavy rectangular cell-background fills so pure `#000000` breathes cleanly between every row and character.

### Look 2 — Vector P31 Phosphor CRT (`terminal`)
- **Medium:** Tektronix 4010 / IBM 5151 P31 green (`522 nm`) phosphor vector-raster monitor with high-voltage beam bloom, aperture mask, and short phosphor persistence.
- **Mechanics:**
  - **Non-Linear P31 Emission Curve (Not a Green Multiply):** Real P31 phosphor shifts chromaticity with beam current—deep emerald-cyan in dim shadows, vivid `522 nm` green in midtones, and pale chartreuse-white where high beam current saturates the phosphor grain:
    ```glsl
    vec3 p31_phosphor(float lum) {
        float e = pow(max(lum, 0.0), 0.85);
        vec3 deep = vec3(0.02, 0.24, 0.14);   // dim persistence toe
        vec3 main = vec3(0.16, 1.00, 0.44);   // 522nm P31 peak
        vec3 core = vec3(0.86, 1.00, 0.88);   // saturated beam blowout
        return mix(deep, main, smoothstep(0.0, 0.55, e)) * e
             + core * smoothstep(0.68, 1.35, e) * 0.75;
    }
    ```
  - **Beam-Widened Scanlines & Sub-Pixel Grille:** Instead of multiplying the whole screen by `0.5 + 0.5 * cos(y)` (which kills bright highlights by 50%), modulate scanline gap depth by `(1.0 - smoothstep(0.6, 1.2, lum) * 0.65)` so white-hot electron beams physically widen across scanline gaps, paired with a subtle `3 px` vertical phosphor triad modulation (`0.88..1.06`).
  - **Structural Contours Preserved:** Keeps directional `/ \ | _ -` edge voting active so 3D geometry reads like a razor-sharp defense/CAD terminal, framed by subtle corner reticle ticks in `FINAL_FS`.

### Look 3 — Rutt-Etra Oscilloscope / Cybernetic Trace (`trace`)
- **Medium:** 1973 Rutt-Etra analog video synthesizer / Joy Division *Unknown Pleasures* stacked pulsar plot / cyanotype CAD elevation—built **100% out of displaced characters** on pure `#000000` (replacing obsolete painted-backdrop digit modes).
- **Mechanics:**
  - **Luminance-Displaced Character Scan-Rows:** Both grid cards (`GLYPH_VS`) and free-placed glyphs (`LOOSE_VS`) compute local stroke luminance $L$ and vertically deflect character Y-positions upward proportionally to relief (`pos.y += L * relief_amp`), while quantizing row brightness into crisp horizontal trace waves (`sin(row_phase)`) so horizontal topography ridges emerge across every form!
  - **Dual-Ink Electric Cyan & Ice-White Palette:** Low-elevation carrier rows glow deep blueprint sapphire (`#1b6cff`), mid-slopes shine electric cyan (`#3df5ff`), and peak ridges + `/ \ | -` contours snap to blazing ice-white (`#f0fbff`) with tight vector bloom.
  - **Works Universally:** Because deflection operates on character instances directly in `GLYPH_VS` and `LOOSE_VS`, both 3D meshes (`lily`, `dna`) and written-out `Loose` pieces (`eye`, `sea`, `koi`) transform instantly into undulating 3D topographic character reliefs with zero backdrop pixels.

### Look 4 — Structural Code-Weave Typography (`words`)
- **Medium:** Concrete poetry & live-code calligrammes (Apollinaire, TouchDesigner Text-TOP weaves) where readable words form the light and volume of the subject without losing its silhouette.
- **Mechanics:**
  - **Contours First, Words Inside:** External and internal `/ \ | _ -` contour cells remain crisp structural lines so petals, faces, and architecture never lose their edges.
  - **Tonal Word Gating (No Space-Hole Punching):** Interior lit cells index into the piece's poetic `words` stream (or automatically fall back to live identifiers/lines from the scene's own vocabulary rather than generic filler). If the stream lands on a space `' '` inside a bright highlight (`level >= 6`), substitute a subtle typographic bridge (`.` or `·` / `-`) or advance `+1` so words stay readable while highlights never suffer random black bullet holes.
  - **Universal `Loose` Weaving:** For written-out `Loose` pieces (`eye`, `sea`), non-contour mid-to-bright characters deterministically weave characters from the text stream seeded by quantized local coordinates, turning petals, waves, and irises into living typographic calligrammes while keeping their original color and motion intact.

### Look 5 — Two-Tone Risograph & Botanical Intaglio Print (`ink`)
- **Medium:** Soy-ink Risograph zine & copperplate botanical etching on warm archival cotton paper (`#f4efe4` dark-frame / `#faf6ee` light-frame).
- **Mechanics:**
  - **Zero Cell-Box Wash (`fill = 0.0`):** Every grain of color on the paper is a crisp character glyph—never a translucent rectangle behind the letter. Bare paper is untouched highlight (`0` glyphs).
  - **True Subtractive Luminance Inversion (Grid + `Loose` Unified):**
    - On 3D meshes *and* `Loose` procedural pieces alike, high light intensity maps to delicate sparse stippling (`.` `,` `'`) or bare archival paper, while shadows, creases, and contours map to dense crosshatched ink strokes (`#`, `%`, `@`, `/`, `\`, `|`).
    - For `Loose` pieces (whose scripts emit bright additive colors on black, e.g., white sclera or sunlit waves), the `LOOSE_FS` ink shader converts color into **subtractive pigment** (`ink_density = clamp(1.15 - lum * 0.72, 0.18, 1.0)` for lit forms, boosted on structural darks and outlines, tinted by deepened pigment chroma `pow(hue, 1.35) * 0.42`) composited via standard alpha-over onto paper—eliminating the "invisible white letters on cream paper" bug completely!
  - **Two-Tone Risograph Registration & Paper Grain:** Deep contours and shadow cores print in **Sumi Indigo / Charcoal (`#161b2e`)**, while midtone body glyphs carry rich **Riso Botanical Spot Ink** (deepened crimson, Prussian blue, burnt sienna, or emerald derived from each part's hue) with a subtle `0.75 px` dual-plate registration micro-shift and tactile uncoated paper fiber noise (`3.5%` dual-band grain, zero glow/trails).

---

## 4. Minimal Workbench UI Micro-Controls

To keep a ruled, monospaced coding aesthetic (`420 px` side panel, live syntax-highlighted script always on display) while giving the artist real tactile control, avoid sprawling node graphs or per-filter modal dialogs. Instead, pair the **5 Look rows (`1`–`5`)** with a compact **3-row micro-control group** right beside the `letters` dial:

| Control Row | Range / Default | Key / Mouse | What It Shapes Across All 5 Looks |
|-------------|-----------------|-------------|-----------------------------------|
| **`letters`** | `0 – 100` (`scene`) | Drag / `Up` `Down` | Character grid density (`45×24` bold symbols → `360×192` fine weave). |
| **`tone`** | `0 – 100` (`50`) | Drag / `[` `]` | Contrast & tonal step crunch (`0` = soft gradations, `100` = punchy high-contrast graphic cel bands). |
| **`glow`** *(or **`ink`** in Look 5)* | `0 – 100` (`50`) | Drag / `-` `=` | Medium intensity: neon bloom (`glow`), beam halation & persistence (`terminal`), wave relief height (`trace`), word contrast (`words`), or pigment weight & registration (`ink`). |
| **`edge`** | `0 – 100` (`50`) | Drag / `,` `.` | Structural contour strength & stroke crispness (`0` = soft tonal weave, `100` = bold dual-ink keylines). |

**UX Details That Signal "Precision Studio Instrument":**
- **Context-Aware Dynamic Label:** Row 2 under `letters` automatically labels its physical meaning (or shows a crisp tooltip in the bottom status strip, e.g., *"how strong the neon glow / phosphor bloom / wave relief / ink weight is"*).
- **Double-Click / One-Key Reset (`0`):** Resets micro-dials (`tone`, `glow`, `edge`) cleanly back to `50` (the calibrated look default) so experimentation is fearless.
- **Dark & Light Frame Harmony (`L`):** Every look's accent color (`ACCENTS`) has an intentional high-contrast pair for both Dark Frame (`#07070a` smoked glass) and Light Frame (`#f1eee7` warm editorial paper glass), with the softened 32×32 art-lit glass backdrop subtly adapting to each look's palette.

---

## Related Notes in the Web
- Central Blueprint: [[02-Research/ASCII-Art-Mastery-Hub|ASCII-Art-Mastery-Hub]]
- Structural Contours & Per-Cell Voting: [[02-Research/ASCII-Edge-Extraction-DoG-Sobel-and-ETF|ASCII-Edge-Extraction-DoG-Sobel-and-ETF]]
- Sub-Cell 6D Shape Matching: [[02-Research/ASCII-Shape-Vectors-and-Directional-Crunch|ASCII-Shape-Vectors-and-Directional-Crunch]]
- Negative-Space Moats & 3-Stop Value Grouping: [[02-Research/ASCII-ANSI-Composition-Negative-Space-and-Palettes|ASCII-ANSI-Composition-Negative-Space-and-Palettes]]
- SDF Glyphs & Black-Floor Neon Bloom: [[02-Research/ASCII-MSDF-Glyphs-and-Black-Floor-Bloom|ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]]
- Temporal Stability & Streamline `Loose` Motion: [[02-Research/ASCII-Temporal-Coherence-Surface-Flow-and-Anime-VFX|ASCII-Temporal-Coherence-Surface-Flow-and-Anime-VFX]]

## Sources
No links were saved when this note was written. Check a number elsewhere before relying on it.
