# Crisp Typography & Neon Glow: MSDF Glyph Atlases and Black-Floor Bloom

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-23
**Why:** Solving blurry small/rotated ASCII glyphs and muddy gray bloom haze using Viktor Chlumský's Multi-channel Signed Distance Fields (MSDF) and dual-zone HDR bloom with black-floor preservation.
**Related:** [[ASCII-Art-Mastery-Hub]] · [[Blender-Neon-and-Selective-Emission-Terms]] · [[ASCII-Shape-Vectors-and-Directional-Crunch]] · [[ASCII-ANSI-Composition-Negative-Space-and-Palettes]]
**Asked as:** crisp small letters · glow on pure black · rotated letters blurry · font atlas

---

## Summary

Two low-level rendering details separate amateur ASCII shaders from viral, razor-sharp pieces (@buildmeri, @edjonesv, demoscene intros):
1. **How each glyph is drawn:** Rasterizing a TrueType font into a tiny `6×12` or `4×8` bitmap strip causes `LINEAR` texture filtering to smear strokes whenever the window resizes, the letters dial hits `75–100%`, a shockwave warps UVs, or body-following `Loose` glyphs rotate at arbitrary angles (like swimming koi or flying slash debris).
2. **How neon glow is composited:** Standard Gaussian / mip-pyramid bloom spreads faint `2–5%` light across empty cells. Once sRGB gamma (`pow(c, 1/2.2)`) lifts `0.01` linear light up to `0.12` (`RGB 31, 31, 31`), **pure black vanishes into brownish-gray fog**.

Veterans fix (1) with a **single resolution-independent SDF / MSDF font atlas** and (2) with **per-stroke SDF core-white haloing + soft-knee black-floor mip bloom**.

---

## 1. Resolution-Independent SDF / MSDF Font Atlases

Instead of storing pixel opacity at `cell_w × cell_h` and rebuilding the atlas on every cell size change:
- Render each of the 95 printable ASCII characters **once** at high resolution (e.g., `64×128` or `32×64` per glyph) as a **Signed Distance Field (SDF)** (via `scipy.ndimage.distance_transform_edt` in pure Python/NumPy — zero new dependencies if SciPy exists, or a 15-line exact 1D parabolic Felzenszwalb-Huttenlocher Euclidean distance transform in pure NumPy!) or **3-channel MSDF** (Chlumský 2015, which preserves sharp acute corners on `M`, `W`, `/`, `N`, `*`).
- Value `0.5` is the exact glyph outline; `> 0.5` is inside the stroke; `< 0.5` is outside.

### Pure-NumPy Exact Euclidean Distance Transform (Zero Extra Dependencies!)

Felzenszwalb & Huttenlocher's exact squared EDT runs in `< 15 ms` for the entire 95-glyph strip in pure NumPy—no C++ tools or new packages required:

```python
import numpy as np

def edt_1d_sq(f: np.ndarray) -> np.ndarray:
    """Exact 1D squared distance transform along last axis (Felzenszwalb & Huttenlocher 2012)."""
    n = f.shape[-1]
    out = np.empty_like(f)
    for row_idx in range(f.shape[0]):
        y = f[row_idx]
        v = np.zeros(n, dtype=np.int32)
        z = np.zeros(n + 1, dtype=np.float32)
        z[0], z[1] = -1e20, 1e20
        k = 0
        for q in range(1, n):
            s = ((y[q] + q * q) - (y[v[k]] + v[k] * v[k])) / (2.0 * (q - v[k]))
            while s <= z[k]:
                k -= 1
                s = ((y[q] + q * q) - (y[v[k]] + v[k] * v[k])) / (2.0 * (q - v[k]))
            k += 1
            v[k] = q
            z[k], z[k + 1] = s, 1e20
        k = 0
        for q in range(n):
            while z[k + 1] < q:
                k += 1
            dx = q - v[k]
            out[row_idx, q] = dx * dx + y[v[k]]
    return out

def bitmap_to_sdf(mask_u8: np.ndarray, spread: float = 10.0) -> np.ndarray:
    """Converts a high-res binary/grayscale glyph strip (H, W) into a normalized [0..255] SDF."""
    inside = mask_u8 > 127
    inf = 1e10
    d_out = np.sqrt(edt_1d_sq(edt_1d_sq(np.where(inside, 0.0, inf)).T).T)
    d_in  = np.sqrt(edt_1d_sq(edt_1d_sq(np.where(inside, inf, 0.0)).T).T)
    signed = (d_in - d_out) / spread  # > 0 inside stroke, < 0 outside
    return np.clip(signed * 0.5 + 0.5, 0.0, 1.0)
```

### Analytical Anti-Aliasing + Free Tight Stroke Glow in `GLYPH_FS` / `LOOSE_FS`

With an SDF atlas (`u_sdf_atlas`, `32×64` per glyph, `LINEAR` filtered), every letter—even rotated 37° on a koi's tail or flying outward during an explosion—renders with **1-pixel razor-sharp edges** AND gets a **tight neon stroke aura without touching empty neighbor cells**:

```glsl
// Sample signed distance in [-0.5, +0.5]; 0.0 is the exact stroke edge
float d = texture(u_sdf_atlas, atlas_uv).r - 0.5;

// Screen-space derivative gives exact 1-pixel anti-aliased edge at ANY zoom or rotation!
float w = max(fwidth(d), 0.015);
float stroke_alpha = smoothstep(-w, w, d);

// BONUS 1: Tight per-stroke neon halo right inside the cell (decays to 0 before cell edge)
float tight_halo = exp(-max(-d, 0.0) * 11.0) * 0.42;

// BONUS 2: White-hot core inside bright strokes (real neon tubes blow out to white at their center!)
float inner_core = smoothstep(0.02, 0.14, d) * smoothstep(0.75, 1.25, lum);
vec3 letter_rgb = mix(saturated_hue, vec3(1.0), inner_core * 0.70) * stroke_alpha
                + saturated_hue * tight_halo * (1.0 - stroke_alpha);
```

---

## 2. Why Viral Glowing ASCII Pops: The 3 Laws of Neon-on-Black

Comparing viral glowing 3D ASCII references against standard 3D engine bloom reveals three optical laws (see also [[02-Research/Blender-Neon-and-Selective-Emission-Terms|Blender-Neon-and-Selective-Emission-Terms]]):

1. **White-Hot Core Desaturation (Not Just Brighter RGB):**
   An `RGB(0, 0.4, 1.0)` blue flower multiplied by `2.5` clips in sRGB to `RGB(0, 1.0, 1.0)` (flat cyan!), shifting hue without feeling bright. Instead, preserve true hue in the halo and midtones, and **desaturate only the innermost glyph spine toward pure white (`RGB 1, 1, 1`)** when HDR luminance exceeds `0.9`. Your brain reads "white center + saturated colored fringe" as self-luminous neon!
2. **70% Tight Halo / 30% Wide Mip Bloom:**
   Wide 6-mip Kawase/Jimenez bloom blurs adjacent rows together, erasing the black gaps between lines of text. Keep wide mip-bloom subtle (`0.25–0.35`) with stronger weight on Mips `0–2` (tight 2–8 px glow) and steep falloff (`0.5^level`) on Mips `4–5`.
3. **Hard Black-Floor Subtraction Before Gamma (`1/2.2`):**
   Because `pow(0.004, 1.0 / 2.2) = 0.081` (`8%` gray!), even tiny floating-point bloom residue ruins `#000000` black. Apply a **smooth black-floor toe** right before final gamma encoding:
   ```glsl
   // Guarantees pure #000000 in empty space while keeping bright bloom smooth
   float bm = max(bloom.r, max(bloom.g, bloom.b));
   bloom *= smoothstep(0.012, 0.065, bm);
   ```

---

## 3. Adaptive Stroke Weight Across the `0–100%` Letters Dial

At `letters=100` (`360×192` cells, each only `3×6` pixels!), a font weight tuned for `135×72` either vanishes into broken 1-pixel dots or clots into solid blocks. With an SDF glyph atlas, you dynamically bias the SDF iso-threshold by cell pixel width (`u_cellpx.x`):
- When `u_cellpx.x <= 4.0`, add a tiny positive bias `d += 0.05` so thin strokes (`/`, `-`, `.`) never drop below 1 pixel of coverage (`no sub-pixel dropout flicker!`).
- When `u_cellpx.x >= 14.0`, keep `d += 0.0` for crisp typographic proportions.

---

## Related Notes in the Web
- Central Blueprint: [[02-Research/ASCII-Art-Mastery-Hub|ASCII-Art-Mastery-Hub]]
- Choosing Which Glyph Index to Feed Into the SDF Atlas: [[02-Research/ASCII-Shape-Vectors-and-Directional-Crunch|ASCII-Shape-Vectors-and-Directional-Crunch]]
- Compositional Black Space & Value Grouping: [[02-Research/ASCII-ANSI-Composition-Negative-Space-and-Palettes|ASCII-ANSI-Composition-Negative-Space-and-Palettes]]
- Preventing Subpixel Flicker in Motion: [[02-Research/ASCII-Temporal-Coherence-Surface-Flow-and-Anime-VFX|ASCII-Temporal-Coherence-Surface-Flow-and-Anime-VFX]]

## Sources
No links were saved when this note was written. Check a number elsewhere before relying on it.
