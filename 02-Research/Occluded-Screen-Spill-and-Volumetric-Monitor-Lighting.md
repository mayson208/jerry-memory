# Occluded Screen Spill & Volumetric Monitor Lighting (Seen From Behind)

**Topic:** Blender: models, animation & light
**Researched:** 2026-12-22
**Why:** Mason needs exact cinematography/3D terminology and high-specificity prompts to make light visibly project off the front of a computer monitor (or phone/screen prop) when the camera only sees the dark back of the monitor.
**Related:** [[Blender-Neon-and-Selective-Emission-Terms]] · [[Blender-Dramatic-Character-and-Drop-Lighting]]
**Asked as:** light from a monitor · screen glow on the face · computer screen light · light from a phone screen

---

## Summary
When a camera sees only the dark rear housing of a monitor while light projects out from its hidden front face onto a subject, desk, and surrounding air, the setup combines **Occluded Practical Lighting (Motivated Screen Spill)** with a **Rectangular Volumetric Light Frustum** and **Bezel Rim/Halo Spill**. Implementing it cleanly differs between offline path tracers (Blender Cycles/EEVEE) and stylized real-time WebGL scenes (Three.js `MeshToonMaterial`, which completely ignores `THREE.RectAreaLight`).

## Key Findings

### 1. Exact Terminology (What to Name in Prompts)
| Term | Discipline | What It Describes |
| --- | --- | --- |
| **Occluded Practical Light / Motivated Screen Spill** | Cinematography | An in-scene prop light source (monitor/phone) whose glowing face is hidden from the camera, judged purely by the light it casts onto subjects and surfaces. |
| **Rectangular Volumetric Frustum (Screen Light Cone)** | 3D VFX / Game Art | A 4-sided truncated pyramid of visible atmospheric light projecting outward from the 4 edges of the hidden screen face. |
| **Bezel Rim Spill / Contre-Jour Edge Halo** | Cinematography & Shading | Soft light bleeding around the outer edges of the dark rear monitor bezel, separating the black silhouette from a dark background. |
| **Additive Fresnel Frustum Mesh ("Fake God-Ray Cone")** | Real-Time / Stylized 3D | A zero-noise open 4-sided pyramid mesh with `AdditiveBlending`, `depthWrite: false`, distance alpha falloff, and view-angle Fresnel edge softening so polygon corners never show. |
| **Interactive Bounce & Rectangular Catchlights** | Lighting / Character Polish | Cool cyan/blue key fill hitting the subject facing the screen (face, paws, chest), Desk/ground light pool, and crisp rectangular screen reflections in the subject's eyes. |

### 2. Blender Implementation (Cycles & EEVEE 4.3–5.3)
- **Hidden Emitter + Rectangular Area Light:** Give the hidden front screen face an `Emission` shader (`Strength 3–8`) AND place a flush `Area Light` (`Shape = 'RECTANGLE'`, matching screen `W × H`, pointing along screen forward normal). In Cycles, tighten `Spread` (`65°–105°`) so the spill stays directional instead of flooding `180°`.
- **Visible Air Projection (Two Options):**
  - *Physical Volumetrics (Cycles / PBR):* Enclose only the desk/monitor zone in a localized `Principled Volume` cube (`Density 0.02–0.05`, `Anisotropy 0.5–0.7` for strong forward scattering).
  - *Stylized / Fast EEVEE Frustum (Recommended for Retro-JDM Toon Style):* Extrude the 4 screen corners outward (`0.3–0.8 m`) and wider (`1.3×–1.6×`) into an open-ended 4-sided frustum shell using an `Emission` + `Transparent BSDF` mix driven by `UV/Generated Z` distance fade and `Layer Weight → Facing` edge fade.

### 3. Three.js / React Three Fiber Implementation (`MeshToonMaterial` Gotcha)
- **Critical Gotcha — `RectAreaLight` Fails on Toon Materials:** In Three.js (`threejs.org` docs), `THREE.RectAreaLight` relies on Linearly Transformed Cosines (`RectAreaLightUniformsLib`) and **only illuminates `MeshStandardMaterial` and `MeshPhysicalMaterial`**. Any character or prop using `MeshToonMaterial` (such as JERRY in `companion/src/scene/materials.ts`) **will receive zero light from a `RectAreaLight`**.
- **Correct Three.js Stylized Stack (4 Layers):**
  1. **Actual Subject Illumination:** Place a wide, soft `THREE.SpotLight` (`angle: 0.85–1.1`, `penumbra: 0.9`, `decay: 1.5–2`) or `PointLight` just in front of the hidden screen face aimed toward the viewer/character so `MeshToonMaterial` steps light up accurately.
  2. **Visible Screen Light Frustum:** Add an open 4-sided tapered frustum mesh (`BufferGeometry` or `CylinderGeometry(rTop, rBottom, len, 4, 1, true)` rotated `45°`) parented to the front of the screen with custom `ShaderMaterial` (`transparent: true`, `depthWrite: false`, `blending: AdditiveBlending`):
     - Fade alpha from `0.28` at the screen bezel down to `0.0` at full reach.
     - Multiply by `pow(abs(dot(normalize(vNormal), normalize(vViewPosition))), 1.6)` so the 4 pyramid creases dissolve softly from every camera angle.
  3. **Bezel Halo / Back-Edge Rim:** Add a thin back-bezel rim glow or bloom-thresholded (`> 0.9` only if bloom is desired, `< 0.85` for soft non-blooming cyan spill) inner bezel strip peeking 1–2 mm around the frame silhouette.
  4. **Desk / Floor Spill Pool:** Project a soft additive radial/trapezoid gradient plane onto the floor/puddle/desk directly in front of the monitor.

## Important Details / Gotchas
- **Avoid Hard Pyramid Corners:** A raw `MeshBasicMaterial` cone/pyramid looks like solid plastic glass unless its fragment shader fades out at grazing view angles (`dot(N, V)` Fresnel term) and fades smoothly to `0.0` before the far cap (leave both front and far caps open/deleted).
- **Keep Rear Monitor Housing Dark:** To sell the contrast that you're behind the monitor, keep the back casing matte dark (`#0a0d18` to `#14192b`) with zero front light leaking *through* the back—either enable shadows or position the `SpotLight` 5–10 mm forward of the screen plane pointing away from the back casing.
- **Subtle Screen Activity:** Modulating light intensity/tint by `±5–8%` with slow dual-sine waves (simulating scrolling code or UI changes) immediately tells the viewer the hidden screen is alive.

## Sources
- Three.js `RectAreaLight` documentation (LTC limitation to `MeshStandardMaterial` / `MeshPhysicalMaterial`): https://threejs.org/docs/#api/en/lights/RectAreaLight
- Blender Manual — Area Light (`Rectangle` shape & `Spread` beam-angle control): https://docs.blender.org/manual/en/latest/render/lights/light_object.html

## How This Applies to Rachel's Projects

### Grunge CRT Worker Cards (`Codex` / `Claude` Low-Poly Bedroom Scenes)
When the monitor is a **chunky 90s/Y2K CRT** viewed from the rear-side foreground in a dark, rainy, smoky grunge bedroom (low-poly PS1-era characters with headphones, chunky mechanical keyboard, energy drink can, ashtray smoke, posters):
- **Specific CRT Grunge Lighting Terms:**
  - **CRT Phosphor Key Spill & Inverse-Square Falloff:** Carve strong directional contrast so the CRT is the dominant key light—hot phosphor glare on the front of the character's face/snout, paws, top/front bevels of the mechanical keycaps, and a razor-sharp vertical specular highlight down the aluminum energy-drink can, while the back of the head/headphones drops into deep shadow (kissed only by purple/magenta rainy-window rim light).
  - **Smoky Tyndall Light Shafts / Dusty Phosphor Frustum:** Break up the clean rectangular frustum cone with scrolling **3D Perlin/Simplex smoke & dust-mote noise** so cigarette/ashtray haze visibly drifts *through* the CRT beam rather than looking like a clean sci-fi hologram.
  - **CRT Scanline Shimmer & RGB Phosphor Flicker:** Modulate the projected beam and face spill with subtle `60 Hz` / stepped low-FPS CRT refresh flicker, faint horizontal scanline banding near the curved glass bezel, and slight cyan/violet (`Codex`) or warm-amber/cool-CRT contrast (`Claude`) color separation.
  - **Curved Bezel Inner-Lip Bounce:** Brighten the recessed plastic inner bezel frame around the curved CRT glass sliver while keeping the outer plastic CRT shell dark and grimy.

### JERRY Companion (`research` mode & `rarri` phone)
- Both `researchProps.ts` floating screens/monitors and the `rarri.ts` phone are viewed from behind while facing JERRY. Pairing a soft `SpotLight` (compatible with JERRY's `MeshToonMaterial`) + an additive Fresnel-faded 4-sided light frustum + subtle UI flicker makes hidden screens unmistakably read as active glowing displays without ever showing the screen pixels.
