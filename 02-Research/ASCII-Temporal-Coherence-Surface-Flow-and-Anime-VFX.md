# Temporal Coherence, Surface-Flow Letters, and Anime Fight Clip Conversion

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-23
**Why:** Eliminating character boiling and the NPR "shower-door effect" in moving 3D ASCII art, placing surface-attached streamline letters on living creatures, and architecting the video-to-ASCII pipeline for high-speed 60s anime fight clips.
**Related:** [[ASCII-Art-Mastery-Hub]] · [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]] · [[ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]] · [[ASCII-Animation-in-Python]]
**Asked as:** anime fight clip · turn a video into ASCII · ASCII flicker · letters swim · optical flow · letters stick to the surface

---

## Summary

Static ASCII stills are forgiving; **60 fps moving ASCII** exposes every temporal flaw immediately. Veterans who build animated textmode demos, games (*Stone Story RPG*, *Cogmind*), and stylized NPR animations solve three distinct motion problems:
1. **Killing the "Shower-Door Effect" & Boundary Boiling** on rotating 3D meshes.
2. **Flow-Aligned `Loose` Typography** that rides along living anatomy, wind currents, and energy slashes.
3. **High-Speed Video-to-ASCII Mastery (Anime Fight Clips)** — where raw frame-by-frame conversion boils uncontrollably without bilateral cel-filtering, optical-flow state advection, and beat-synced **Yutapon Impact Frames**.

---

## 1. Killing Flicker & the "Shower-Door Effect" via 3D Motion Reprojection

### Why Naive Screen-Space Hysteresis Still Swims
Comparing the current cell `(x, y)` against `texelFetch(u_prev, cell, 0)` at the **same screen coordinate `(x, y)`** only stabilizes *stationary* objects. When a 3D bouquet, tree, or cottage rotates:
- Screen cell `(80, 40)` was covering **Petal A** on Frame $t-1$, and covers **Petal B** on Frame $t$—comparing against fixed `(80, 40)` resists valid motion (leaving trailing ghost characters) while `hash(vec2(cell))` pins a frozen random texture onto the monitor glass as the 3D object slides behind it (**the classic NPR shower-door effect**).

### The Veteran Fix: Reproject World Position With `u_prev_vp`
Pass the previous frame's view-projection matrix `u_prev_vp` (and camera `u_inv_vp` to reconstruct 3D world position `w` from cell center depth `z` in `u_nd`). Project `w` into **last frame's screen grid** to look up what character *that actual 3D surface point* carried one frame ago, AND seed variety hashes in **quantized object/local space** rather than screen `(x, y)`:

```glsl
// Reconstruct world pos of the cell's dominant front subpixel, then find where it was on Frame t-1
vec4 clip_now  = vec4(cell_uv * 2.0 - 1.0, ndc_z, 1.0);
vec4 world_h   = u_inv_vp * clip_now;
vec3 world_pos = world_h.xyz / world_h.w;

vec4 clip_prev = u_prev_vp * vec4(world_pos, 1.0);
vec2 uv_prev   = (clip_prev.xy / max(clip_prev.w, 1e-4)) * 0.5 + 0.5;
ivec2 prev_cell = ivec2(floor(uv_prev * vec2(u_grid)));

// Only trust history if depth matches (prevents disocclusion ghosts when petals uncover background!)
float old_level = step_now;
if (prev_cell.x >= 0 && prev_cell.x < u_grid.x && prev_cell.y >= 0 && prev_cell.y < u_grid.y) {
    float z_expected = length(u_prev_eye - world_pos);
    float z_prev     = texelFetch(u_prev_nd, prev_cell * u_sub + u_sub / 2, 0).w;
    if (abs(z_prev - z_expected) / max(z_expected, 0.1) < 0.06) {
        old_level = texelFetch(u_paux, prev_cell, 0).w;
    }
}
// Schmitt-trigger hysteresis: hold previous ramp step unless brightness shifted by > 0.5 + u_hold
float level = abs(step_now - old_level) < (0.5 + u_hold) ? old_level : floor(step_now + 0.5);
```

- **For ramp variety (`*x*`, `#8#`):** Seed the 3-way character choice from **object-local position** (`hash(floor(local_pos * 18.0))` passed in an aux channel, or `reprojected prev_glyph`) so the typography *turns in 3D space with the rose or tree* instead of sticking to the screen!

---

## 2. Surface-Flow & Streamline `Loose` Letters (Living Things & Ghibli Wind)

Grid-locked letters look architectural and digital; **living creatures (swimming koi, a Ghibli forest spirit, wind-rippled hillside grass, fluttering laundry)** feel magical when key strokes break off the grid and **lie tangent to the body or wind field**:

1. **Parametric Spine / UV Streamline Placement:**
   On any `tube`, `ribbon`, or `lathe` surface parameterized by `(u, v)` (where `u` runs head-to-tail or root-to-tip, and `v` wraps around circumference):
   - Sample fixed `(u_i, v_j)` anchor points directly on the mesh surface every frame.
   - Set `in_at = P(u_i, v_j)` and `in_way = normalize(dP / du)` (the exact 3D tangent along the body or grass blade!).
   - Cull back-facing anchors gently (`dot(N, V) < -0.05`) in vertex/CPU prep so back-side letters don't z-fight through thin fins or ears.
2. **Moving Bands of Wind Light (Studio Ghibli Grass & Clouds Recipe):**
   - **Ghibli Grass:** Layer 2,000–4,000 short instanced `Loose` strokes (`/` `|` `\` `,` `'`) anchored to hillside points. Drive their lean angle `in_way` AND a warm golden brightness boost from a **traveling 2D Perlin/Simplex wind-gust wave** `gust(x - v_wind * t, z * 0.4)`: when a gust sweeps across the hill, the `/` characters physically tilt toward `-` and flash warm sunlit chartreuse (`#c8f560`) over deep emerald shadow (`#1d5c38`)!
   - **Painted Cumulus Clouds:** Combine 3–5 overlapping metaball/SDF spheres flattened at a crisp horizontal condensation base (`y = y_base`), shaded in **3 hard cel-bands** (warm cream top `#fff4d8`, periwinkle mid-shadow `#7b8db8`, slate underbelly `#3d4b73`) with `~` and `o` edge letters.

---

## 3. Action VFX & Converting 60s Anime Fight Clips Into a Visual Masterpiece

Turning a real 60-second anime fight video into a breathtaking ASCII work (rather than noisy webcam-filter soup) requires a **hybrid 2D-video + 3D/procedural VFX overlay architecture**:

### Stage A — Video Pre-Conditioning (Why Raw Video Boils in ASCII)
1. **Edge-Preserving Bilateral / Guided Filter (3×3 or 5×5):** Strips H.264/MP4 mosquito noise and film grain *inside* cel-shaded color flats while keeping 1-pixel ink outlines razor-sharp. This alone cuts background character boiling by ~80%.
2. **adaptive CLAHE + Saturation Boost + Dark-Floor Crush:** Anime backgrounds often sit at muted `15–25%` gray-brown. Push dark luma below a dynamic scene floor down to `#000000` (or `10%` dim ambient grid) while boosting high-saturation character colors (hair, eyes, energy beams, sword arcs) by `1.35×` so fighters pop off the background.
3. **Structure Tensor + ETF + XDoG Line Pass:** Extract the animator's hand-drawn ink lines via [[02-Research/ASCII-Edge-Extraction-DoG-Sobel-and-ETF|Structure Tensor ETF + XDoG]] so character faces, eyes, fingers, and blades always get crisp `/ \ | -` contour characters even at `50–75%` letter sizes.
4. **Optical-Flow Temporal Advection (`cv2.calcOpticalFlowFarneback` or `RAFT`):** Warp `u_prev` cell state by `(flow_x, flow_y)` between video frames so characters travel *with* a swinging arm or panning camera instead of flickering across stationary grid cells!

### Stage B — Procedural ASCII Action Layering (Hits, Beams & Yutapon Impact Frames)
Pure video conversion is passive; **masterpiece edits layer procedural `Loose` + shader action ingredients on top of detected combat peaks**:

| Action Ingredient | Trigger / Motion Math | ASCII Visual Signature |
|-------------------|-----------------------|------------------------|
| **Yutapon Impact Frame** | Frame-to-frame luma spike + optical-flow divergence peak (2–3 frames only!) | Instant **stark black/white inversion** (`u_invert = 1.0`), thresholded high-contrast XDoG silhouette, and radial `/ \| \ -` speed lines exploding from impact centroid `(cx, cy)`. |
| ** Crescent Sword Slash** | Swept polar arc `r ∈ [r0, r1], θ ∈ [θ0(t), θ1(t)]` tapered at both tips | White-hot core spelling `"SLASH"` / `# @` bordered by curved `/` `(` `)` `\` edge strokes + decaying trail (`TRAIL_FS`). |
| **Shockwave Ring** | Expanding radius `R(t) = R_max * (1 - (1-t)^3)` in `GLYPH_VS` | Radial grid displacement (`u_wave`) that physically pushes neighboring letters outward + a bright 1-cell ring of `o * +` characters. |
| **Energy Beam & Aura** | Scrolling longitudinal noise along beam axis + rising flame curl around silhouette | High-velocity `=` `-` `#` `@` core characters streaming along beam vector with electric sparks (`DOTS_GS` + flying `* + .` `Loose` letters). |
| **Hit Sparks & Debris** | Ballistic velocity `p(t) = p0 + v0*t + 0.5*g*t^2` + drag | Bright white-to-amber `Loose` punctuation (`'` `,` `*` `+` `/`) aligned along instantaneous velocity `in_way = v(t)`. |

---

## Related Notes in the Web
- Central Blueprint: [[02-Research/ASCII-Art-Mastery-Hub|ASCII-Art-Mastery-Hub]]
- Structure Tensor & ETF Math for Anime Linework: [[02-Research/ASCII-Edge-Extraction-DoG-Sobel-and-ETF|ASCII-Edge-Extraction-DoG-Sobel-and-ETF]]
- SDF Glyphs for Crisp Rotated `Loose` Letters & Slash Debris: [[02-Research/ASCII-MSDF-Glyphs-and-Black-Floor-Bloom|ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]]
- Foundational Python ASCII Pipeline: [[02-Research/ASCII-Animation-in-Python|ASCII-Animation-in-Python]]

## Sources
No links were saved when this note was written. Check a number elsewhere before relying on it.
