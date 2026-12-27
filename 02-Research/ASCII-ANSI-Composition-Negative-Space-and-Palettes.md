# ANSI & Textmode Art Craft: Negative-Space Moats, Value Grouping, and Material Palettes

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-23
**Why:** Translating 20+ years of hand-crafted ANSI/ASCII art rules (Roy/SAC, 16colo.rs, Polyducks, *Stone Story RPG*, Kyzrati's *Cogmind*, and Andreas Gysin's `play.core`) into deterministic GPU shader rules.
**Related:** [[ASCII-Art-Mastery-Hub]] · [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]] · [[ASCII-Shape-Vectors-and-Directional-Crunch]] · [[ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]]
**Asked as:** busy scene noisy ASCII · ASCII colors · ANSI art rules · empty space between shapes

---

## Summary

Great ASCII art is **graphic design, not photography**. Veteran textmode artists who have drawn ANSI/ASCII by hand for 15–25 years follow strict compositional rules that raw 3D lighting shaders violate by default. When a procedural 3D piece looks "busy" (like a noisy cyberpunk city) or "blobby" (like a dark blue flower whose petals fuse together), applying three classic ANSI rules directly in the shader fixes the read immediately:
1. **Subtractive Negative-Space Cutouts ("The Black Moat")**
2. **2-to-3 Stop Value Grouping (Killing Midtone Static)**
3. **Semantic Per-Material Character Vocabularies**

---

## 1. The "Black Moat" Rule (Subtractive Separation Between Overlapping Forms)

In classic Roy/SAC ANSI tutorials (Lord Soth, Halaster) and standardcombo's *Stone Story RPG* ("subtractive animation"), **two overlapping shapes of similar brightness are never allowed to touch midtone-to-midtone**.
- When Petal A overlaps Petal B, or a foreground rooftop overlaps a background tower, a human ASCII artist leaves **1 cell of pure black empty space (or a near-black `.`) on the *occluded* background surface** immediately behind the bright `/ \ | -` contour of the foreground surface.
- Without that 1-cell black moat, the eye cannot tell which side of a `/` character belongs to the front petal and which belongs to the back petal—the `/` just blends into the surrounding `* + #` soup!

### Automatic 1-Cell Asymmetric Occlusion Moat in GLSL (`SHADE_FS` pattern)

Unlike symmetric screen-space ambient occlusion (which darkens *both* sides of an edge and muddies the foreground rim!), an **asymmetric moat** checks neighbor depths within a 1-cell radius and **only carves black into the *farther* surface**:

```glsl
// p = subpixel coord; z_c = linear depth at p; cell_px = subpixels per character cell (e.g. ivec2(8, 16))
// Carves a crisp 1-cell negative-space moat on the FAR side of overlapping geometry.
float asymmetric_black_moat(sampler2D u_nd, ivec2 p, float z_c, ivec2 cell_px) {
    if (z_c >= 999.0) return 1.0;
    ivec2 m = textureSize(u_nd, 0) - 1;
    ivec2 offsets[8] = ivec2[8](
        ivec2( cell_px.x, 0), ivec2(-cell_px.x, 0),
        ivec2(0,  cell_px.y), ivec2(0, -cell_px.y),
        ivec2( cell_px.x,  cell_px.y), ivec2(-cell_px.x,  cell_px.y),
        ivec2( cell_px.x, -cell_px.y), ivec2(-cell_px.x, -cell_px.y)
    );
    float moat = 0.0;
    for (int i = 0; i < 8; i++) {
        float z_n = texelFetch(u_nd, clamp(p + offsets[i], ivec2(0), m), 0).w;
        // Positive rel_drop means neighbor is CLOSER than us -> we are the occluded background!
        float rel_drop = (z_c - z_n) / max(z_c, 1e-3);
        moat = max(moat, smoothstep(0.025, 0.075, rel_drop));
    }
    // Multiply surface luminance by (1.0 - 0.92 * moat) -> carves pure black trough behind front edge!
    return 1.0 - 0.92 * moat;
}
```

**Visual impact:** Every overlapping flower petal gets a bright `/` or `)` rim backed by a 1-cell pure-black gap before the next petal begins. Overlapping city signs and haunted-house eaves pop apart immediately.

---

## 2. 2–3 Stop Value Grouping (Why Smooth Gradients Look Like TV Static)

In pixel art or photography, a smooth cosine light falloff (`dot(N, L)`) across a curved sphere looks soft. In ASCII at `135×72` letters, mapping a continuous gradient across a 10-step character ramp (`.,:-=+*S#@`) forces **every adjacent column of 1–2 letters to switch character weights**, creating chaotic visual static where no plane feels solid.

Veteran textmode artists group values into **at most 3 deliberate tonal zones per object**:

| Zone | Share of Object | Luminance Step | Character Density | Role |
|------|-----------------|----------------|-------------------|------|
| **1. Core Shadow / Cutout** | `20–35%` | `0.0` (or `step 1: .`) | Empty black or sparse `.` | Lets the black background breathe *inside* the object so it feels 3D, not like a flat sticker. |
| **2. Graphic Midtone Body** | `45–60%` | Fixed `step 4–6` (`+`, `*`, `=`) | Uniform textile weave | Holds the object's saturated flat hue cleanly without noisy symbol chatter. |
| **3. Hot Rim / Focal Specular** | `15–25%` | `step 9–10` (`#`, `@`, or `words`) | Dense + core-desaturated toward white | Draws the viewer's eye and carries embedded readable words (`"made of you"`, sign text). |

> **Shader Rule for Haunted Houses & Dark Architecture:** Dark objects on a black background fail when walls sit at `lum = 0.05` (empty) and only windows glow. Give dark architectural walls a **graphic rim light (`Fresnel * rim_color`) + a quantized midtone brick/siding step (`lum = 0.28` → `:` / `=` / `|`)** while keeping one shadow face pure black (`0.0`). Architectural silhouette + one lit plane reads instantly.

---

## 3. Semantic Per-Material Character Vocabularies

Kyzrati (*Cogmind* / *REXPaint*), *Stone Story RPG*, and Andreas Gysin (`play.core`) never use the exact same `.:-=+*#%@` ramp for water, fire, leaves, and concrete. Even at a glance, the *shape family* of the interior letters tells the brain what material a surface is made of:

| Material ID | Surface Type | Dim → Mid → Bright Character Ramp | Visual Texture Read |
|-------------|--------------|-----------------------------------|---------------------|
| `0` (Default) | Classic Glow / Solid | `.  :  -  =  +  *  o  %  #  @` | Balanced geometric weave |
| `1` (Organic / Foliage) | Grass, trees, petals, forest spirit | `.  ,  '  "  v  y  w  Y  %  @` | Upward-growing botanical strokes |
| `2` (Fluid / Wind / Cloud) | Water, koi wakes, cumulus clouds, smoke | `.  ~  -  ~  =  s  o  S  &  @` | Horizontal flowing currents |
| `3` (Built / Masonry) | House walls, roof tiles, streets, towers | `.  :  -  =  +  I  H  #  M  W` | Crisp architectural grid & mortar |
| `4` (Energy / Cyber / Sparks) | Beams, lightning, neon, DNA, auras | `.  :  /  +  x  *  0  1  #  @` | High-energy digital / electric |

**Implementation cost:** Store `material_id` (`0..4`) in the integer part or unused channel of `o_aux`, and pass `u_ramps` as a `5 × 10 × 3` uniform/texture table instead of a single `30`-int array. Zero extra render passes, massive jump in artistic personality.

---

## 4. Hierarchy of Detail for Busy Scenes (Neon City Rule)

Why a multi-object scene (like a neon street canyon) looks noisy while a single koi looks clean:
- **Focal Budget:** At `135–180` columns, a 4-letter readable neon sign (`CAFE`, `2077`, `RAMEN`) requires **at least 4–6 columns of width**, meaning each letter of the sign *is* 1 grid cell (`LOOSE_VS` / `words` pinned explicitly to sign world-positions!), NOT 3D geometry tiny enough to collapse into 2 blurry cells!
- **Background Atmospheric Suppression:** Distant buildings (`z > focal_dist`) should drop internal detail ramps down to **silhouette contours (`/ | -`) + sparse `.` windows only**, reserving dense `# @` characters and bright saturation exclusively for the foreground hero plane.

---

## Related Notes in the Web
- Central Blueprint: [[02-Research/ASCII-Art-Mastery-Hub|ASCII-Art-Mastery-Hub]]
- How Contour Lines Pair With Black Moats: [[02-Research/ASCII-Edge-Extraction-DoG-Sobel-and-ETF|ASCII-Edge-Extraction-DoG-Sobel-and-ETF]]
- Matching Sub-Cell Shapes Cleanly: [[02-Research/ASCII-Shape-Vectors-and-Directional-Crunch|ASCII-Shape-Vectors-and-Directional-Crunch]]
- Keeping Black Pure `#000000` Under Heavy Neon Glow: [[02-Research/ASCII-MSDF-Glyphs-and-Black-Floor-Bloom|ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]]

## Sources
No links were saved when this note was written. Check a number elsewhere before relying on it.
