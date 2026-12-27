# ASCII Edge Extraction: DoG, Sobel Directional Voting, and Edge Tangent Flow

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-23
**Why:** Explaining how veteran real-time ASCII shaders (Garrett Gunnell's `AcerolaFX_ASCII` and Winnemöller/Kang's XDoG + ETF) extract crisp internal and external contour characters (`/ \ | _ -`) where naive depth-thresholding fails.
**Related:** [[ASCII-Art-Mastery-Hub]] · [[ASCII-Shape-Vectors-and-Directional-Crunch]] · [[ASCII-ANSI-Composition-Negative-Space-and-Palettes]] · [[ASCII-Temporal-Coherence-Surface-Flow-and-Anime-VFX]]
**Asked as:** petals merge · walls vanish · ASCII edges · ASCII outlines · shapes blend together in ASCII

---

## Summary

Drawing contour strokes with `/ \ | _ -` is the signature difference between muddy "text-filtered video" and authentic ASCII art. Beginners detect edges only where foreground geometry meets empty background (`depth < cut`), or estimate slope from the centroid of front subpixels. Both break on real 3D subjects:
1. **Overlapping geometry at similar depth** (flower petals layered `1–3%` apart, window frames on a house wall, painted letters on a neon sign) has full cell coverage (`100%` front subpixels) and **zero silhouette cut**, so internal lines vanish completely.
2. **Thin features bisecting a cell** leave equal subpixels on both sides of center, averaging the centroid offset to `(0, 0)` and picking the wrong angle or no line at all.

Professionals solve both by separating **Pass A: Multi-Buffer Subpixel Edge & Tangent Extraction** from **Pass B: Per-Cell Directional Histogram Voting**.

---

## 1. Multi-Buffer Edge Fusion (Depth + Normals + Albedo XDoG)

When you control the 3D G-buffer (`color`, `normal + linearDepth`), you never rely on luminance alone or depth alone. Combine three complementary signals at subpixel resolution:

1. **Scale-Invariant Depth Discontinuity (Silhouettes & Overlaps):**
   Use a 4-tap or 8-tap symmetric second-difference (Laplacian) normalized by center depth `z`, so a `1 cm` petal overlap close to the camera triggers as reliably as a `2 m` building edge far away:
   $$E_{\text{depth}} = \text{smoothstep}\!\left(0.006,\; 0.025,\; \frac{|z_L + z_R - 2z_C| + |z_U + z_D - 2z_C|}{z_C}\right)$$
   *(Why Laplacian beats one-sided `dz`: tilted flat planes like walls or streets have a constant linear slope `z_L - z_C == z_C - z_R`, so their Laplacian is **zero** — flat walls never false-trigger as edges, allowing a `4×` tighter overlap threshold!)*

2. **View-Normal Crease Detection (Architectural Corners & Folds):**
   Catches 90° house walls, roof ridges,cube corners, and petal folds even where depth is continuous (`dz == 0`):
   $$E_{\text{normal}} = \text{smoothstep}\!\left(0.22,\; 0.55,\; 1.0 - \min\big(\mathbf{n}_C \cdot \mathbf{n}_R,\; \mathbf{n}_C \cdot \mathbf{n}_U\big)\right)$$

3. **Difference of Gaussians / XDoG on Luminance (Signs, Surface Markings, Video):**
   Isolates painted neon text, window mullions, eyes, and 2D textures without triggering on smooth shading gradients (Holger Winnemöller, *XDoG*, 2012):
   $$D = G_{\sigma}(I) - \gamma \cdot G_{k\sigma}(I), \qquad k \approx 1.6,\; \gamma \approx 0.98$$
   $$E_{\text{xdog}} = \begin{cases} 0 & \text{if } D < \varepsilon \\ \tanh\!\big(\phi \cdot (D - \varepsilon)\big) & \text{if } D \ge \varepsilon \end{cases}$$

Fuse all three into one clean scalar edge strength `E = max(E_depth, max(0.85 * E_normal, 0.75 * E_xdog))` stored in an auxiliary channel before cell quantization.

---

## 2. Acerola's Per-Cell Sobel Angle Quantization & Histogram Voting

In Garrett Gunnell's **`AcerolaFX_ASCII.fx`**, each character cell covers an `N × M` block of subpixels (e.g., `8×8` or `4×8`). Instead of averaging colors or centroids across the cell and hoping an edge survives:

1. Every subpixel runs a **3×3 Sobel operator** on the fused edge/luminance field to get gradient `(gx, gy)`.
2. The **edge tangent** (direction *along* the stroke, perpendicular to the gradient) is `tangent = vec2(-gy, gx)`.
3. Map `atan(tangent.y, tangent.x)` into `[0, π)` (since `/` going up-right and `/` going down-left use the exact same glyph!) and quantize into **4 structural bins**:
   - **Bin 0 (`-` / `_` / `~`):** Horizontal (`0°–22.5°` or `157.5°–180°`) — sub-split into `_` (bottom third), `-` (middle), `~`/`^` (top third) using the average `y` offset of voting subpixels!
   - **Bin 1 (`/`):** Rising diagonal (`22.5°–67.5°`, corrected for cell aspect ratio `cell_w / cell_h`!)
   - **Bin 2 (`|`):** Vertical (`67.5°–112.5°`)
   - **Bin 3 (`\`):** Falling diagonal (`112.5°–157.5°`)
4. **Thresholded Plurality Vote:** Each subpixel whose edge magnitude exceeds `u_edge_thresh` adds `1` vote (or weighted vote `E`) to its directional bin. If total votes across the `4×8` subpixels exceed a minimum quorum (e.g., `>= 5.0` out of `32`), the bin with the highest vote wins the cell!

### Drop-In GLSL `#version 330` Snippet (Subpixel Sobel + 4-Way Aspect-Corrected Voting)

```glsl
#version 330
// Evaluates a 4x8 subpixel cell and votes on directional contour glyphs.
// u_edge_tex.r = fused edge strength [0..1] from Depth Laplacian + Normal Crease + XDoG
// u_draw = [ '|', '_', '-', '~', '/', '\\' ] glyph indices

int pick_edge_glyph(sampler2D u_edge_tex, ivec2 cell_origin, ivec2 u_sub, vec2 cell_aspect,
                    float vote_quorum, int u_draw[6]) {
    ivec2 tex_max = textureSize(u_edge_tex, 0) - 1;
    float votes[4] = float[4](0.0, 0.0, 0.0, 0.0); // 0:horiz, 1:slash(/), 2:vert(|), 3:backslash(\)
    float total_votes = 0.0;
    float y_accum = 0.0;

    for (int sy = 0; sy < 8; sy++) {
        for (int sx = 0; sx < 4; sx++) {
            ivec2 p = cell_origin + ivec2(sx * u_sub.x / 4 + u_sub.x / 8,
                                          sy * u_sub.y / 8 + u_sub.y / 16);
            float e_c = texelFetch(u_edge_tex, clamp(p, ivec2(0), tex_max), 0).r;
            if (e_c < 0.25) continue;

            // 3x3 Sobel on the fused edge/luminance map around subpixel p
            float tl = texelFetch(u_edge_tex, clamp(p + ivec2(-1,  1), ivec2(0), tex_max), 0).r;
            float tc = texelFetch(u_edge_tex, clamp(p + ivec2( 0,  1), ivec2(0), tex_max), 0).r;
            float tr = texelFetch(u_edge_tex, clamp(p + ivec2( 1,  1), ivec2(0), tex_max), 0).r;
            float ml = texelFetch(u_edge_tex, clamp(p + ivec2(-1,  0), ivec2(0), tex_max), 0).r;
            float mr = texelFetch(u_edge_tex, clamp(p + ivec2( 1,  0), ivec2(0), tex_max), 0).r;
            float bl = texelFetch(u_edge_tex, clamp(p + ivec2(-1, -1), ivec2(0), tex_max), 0).r;
            float bc = texelFetch(u_edge_tex, clamp(p + ivec2( 0, -1), ivec2(0), tex_max), 0).r;
            float br = texelFetch(u_edge_tex, clamp(p + ivec2( 1, -1), ivec2(0), tex_max), 0).r;

            float gx = (tr + 2.0 * mr + br) - (tl + 2.0 * ml + bl);
            float gy = (tl + 2.0 * tc + tr) - (bl + 2.0 * bc + br);

            // Tangent along the stroke, scaled by character cell aspect (e.g. vec2(1.0, 0.5) for 1:2 cells)
            // because a '/' glyph in a 6x12 cell actually rises at ~63 degrees in pixel space!
            vec2 tangent = vec2(-gy * cell_aspect.x, gx * cell_aspect.y);
            float mag = length(tangent);
            if (mag < 1e-4) continue;

            float ang = atan(tangent.y, tangent.x);
            if (ang < 0.0) ang += 3.14159265; // Fold [-pi, pi] -> [0, pi)

            // Quantize [0, pi) into 4 sectors of width pi/4, shifted by pi/8
            int bin = int(floor((ang + 0.39269908) / 0.78539816)) & 3;
            votes[bin] += e_c;
            total_votes += e_c;
            y_accum += (float(sy) - 3.5) * e_c;
        }
    }

    if (total_votes < vote_quorum) return 0; // Not an edge cell -> fall back to tone/shape ramp

    int best_bin = 0;
    for (int b = 1; b < 4; b++) {
        if (votes[b] > votes[best_bin]) best_bin = b;
    }

    if (best_bin == 0) {
        float mean_y = y_accum / total_votes; // [-3.5 .. +3.5]
        return mean_y < -1.1 ? u_draw[1] : (mean_y > 1.1 ? u_draw[3] : u_draw[2]); // '_', '~', '-'
    }
    if (best_bin == 2) return u_draw[0]; // '|'
    return best_bin == 1 ? u_draw[4] : u_draw[5]; // '/' or '\'
}
```

> **Crucial Detail — Aspect-Ratio Slope Correction:** Monospace cells are typically `1:2` (`6×12` px), so the physical `/` stroke in `CascadiaMono` has a pixel slope of `~2.0` (`63.4°`), not `45°`! Scaling `tangent` by `vec2(1.0, cell_w / cell_h)` before `atan` aligns the transition boundary with the actual angle of the font's `/` and `\` strokes.

---

## 3. Structure Tensor & Edge Tangent Flow (ETF) for Noisy Video / Complex Organic Art

Raw 3×3 Sobel gradients jitter on textured surfaces or compressed anime video frames (Stage 4 clips). Veteran NPR pipelines (Kang, Lee & Chui 2007, *Coherent Line Drawing*) replace raw Sobel with the **Smoothed Structure Tensor**:

1. Compute gradient outer product per pixel: `J = vec3(gx * gx, gx * gy, gy * gy)`.
2. Blur `J` with a small Gaussian (`σ = 1.5–2.5` subpixels). Unlike blurring `(gx, gy)` directly—where opposite-sign gradients on two sides of a thin line cancel to zero!—squared tensor components **reinforce** parallel thin lines instead of cancelling!
3. Extract the coherent minor eigenvector (the **Edge Tangent Flow** vector) analytically in 6 lines of GLSL:

```glsl
vec2 structure_tensor_tangent(vec3 J) {
    // J = (Jxx, Jxy, Jyy) after 5x5 Gaussian blur
    float diff = J.x - J.z;
    float disc = sqrt(max(diff * diff + 4.0 * J.y * J.y, 0.0));
    float lambda1 = 0.5 * (J.x + J.z + disc); // Major eigenvalue (gradient direction)
    // Tangent is perpendicular to major eigenvector:
    vec2 t = vec2(J.y, lambda1 - J.x);
    return dot(t, t) > 1e-8 ? normalize(t) : vec2(1.0, 0.0);
}
```

Feeding `structure_tensor_tangent(J)` into the 4-bin cell voter produces **unbroken, calligraphic `/ \ | -` chains** around complex flower petals, cottage roof tiles, and fast-moving anime silhouettes.

---

## Related Notes in the Web
- Central Blueprint: [[02-Research/ASCII-Art-Mastery-Hub|ASCII-Art-Mastery-Hub]]
- Next Step After Edge Detection (Interior & Boundary Shape Matching): [[02-Research/ASCII-Shape-Vectors-and-Directional-Crunch|ASCII-Shape-Vectors-and-Directional-Crunch]]
- Separating Overlapping Edges With Dark Cutouts: [[02-Research/ASCII-ANSI-Composition-Negative-Space-and-Palettes|ASCII-ANSI-Composition-Negative-Space-and-Palettes]]
- Applying ETF to Real Anime Video: [[02-Research/ASCII-Temporal-Coherence-Surface-Flow-and-Anime-VFX|ASCII-Temporal-Coherence-Surface-Flow-and-Anime-VFX]]

## Sources
No links were saved when this note was written. Check a number elsewhere before relying on it.
