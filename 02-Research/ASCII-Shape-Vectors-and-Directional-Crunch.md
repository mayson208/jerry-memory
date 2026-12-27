# ASCII Shape Vectors, Directional Contrast Crunch, and O(1) GPU Lookup Tables

**Topic:** ASCII & drawing in code
**Researched:** 2026-12-23
**Why:** Documenting the mathematical pipeline behind ultra-sharp structural character matching — from Jan Hubička's `AAlib` and Xu & Wong's SIGGRAPH 2010 *Structure-based ASCII Art* to Alex Harri's 6D staggered shape vectors, external directional contrast crunch, and single-fetch GPU LUTs.
**Related:** [[ASCII-Art-Mastery-Hub]] · [[ASCII-Edge-Extraction-DoG-Sobel-and-ETF]] · [[ASCII-ANSI-Composition-Negative-Space-and-Palettes]] · [[ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]]
**Asked as:** sharper ASCII letters · ASCII looks blurry · pick the right character · letters follow the shape

---

## Summary

When a cell is not overridden by an explicit `/ \ | -` contour vote ([[02-Research/ASCII-Edge-Extraction-DoG-Sobel-and-ETF|ASCII-Edge-Extraction-DoG-Sobel-and-ETF]]), or when rendering fine-grained pieces (`75–100%` letter density), picking characters solely by **average cell brightness** treats every glyph as a blurry gray square. Naive 32-pixel MSE matching (`sum((L[i] - G[i])^2)`) is better, but still produces **soft, staircased edges** for two mathematical reasons:
1. **Mean-centered contrast** (`tone + (L[i] - mean) * sharp`) lifts black sub-regions toward gray when a cell is half-lit, matching bulky midtone characters (`+`, `o`, `#`) instead of crisp asymmetric characters (`'`, `,`, `L`, `7`, `J`, `r`).
2. **Cell-blind sampling** ignores what lies *immediately outside* the cell border, causing neighboring cells along a diagonal boundary to staircase.

Alex Harri (*"ASCII characters are not pixels"*) solved both in real time using **6D staggered shape vectors**, **max-normalized power crunch**, **10-region external neighbor crunch**, and **quantized integer LUTs**.

---

## 1. 6D Staggered-Circle Shape Vectors (Why 6 Beats 32)

Instead of a rigid `4×8` rectangular sub-grid (32 dimensions, expensive to search over 95 characters per cell), divide the `1×2` character cell into **6 overlapping circular/Gaussian regions** arranged in 2 columns × 3 rows, with **vertical stagger**:

- Left column centers (`x = 0.28`): `y ∈ {0.20, 0.53, 0.84}`
- Right column centers (`x = 0.72`): `y ∈ {0.16, 0.47, 0.80}`
- Radius `r ≈ 0.28` (normalized to cell width = `1.0`, height = `1.0`)

**Why stagger vertically?** Unstaggered horizontal rows create blind seams at `y = 0.33` and `y = 0.66`; a slowly rising line snaps abruptly between rows. Staggering offsets left and right samples by `~4%` of cell height so diagonal slopes transition smoothly through characters like `.` → `,` → `/` → `'`.

For every printable ASCII glyph `c ∈ [32..126]`, precompute its 6D coverage vector $\mathbf{g}_c \in [0, 1]^6$ from a high-resolution (`4×` supersampled) font render, normalized by the maximum component across the entire alphabet so the densest glyph peaks at `1.0`.

---

## 2. Two-Stage Contrast Enhancement ("The Secret Sauce")

### Stage A — Internal Global Power Crunch (Max-Normalized)
Never subtract the mean before shape matching. Instead, normalize the cell's 6D sample vector $\mathbf{v} = (v_0, \dots, v_5)$ by its **own local maximum** $v_{\max} = \max_i v_i$, apply an exponent $k_{\text{int}} \in [2.0, 3.5]$, and restore the scale:

$$v'_i = \begin{cases} \left(\dfrac{v_i}{v_{\max}}\right)^{k_{\text{int}}} \cdot v_{\max} & \text{if } v_{\max} > 10^{-4} \\ 0 & \text{otherwise} \end{cases}$$

- **What this does:** If the top-left of a cell hits a bright petal (`0.9`) and the bottom-right catches faint spillover (`0.3`), `k_int = 3.0` crushes `0.3` down to `(0.3/0.9)^3 * 0.9 = 0.033` while keeping `0.9` untouched! The matcher immediately picks a razor-sharp corner glyph (`'` or `` ` ``) instead of a muddy full-cell glyph (`*`).

### Stage B — External Directional Crunch (10 Neighbor Reach-Out Samples)
Sample **10 external points** just outside the cell boundary (top-left, top-right, bottom-left, bottom-right, and 3 points each along the left and right outer edges). Each internal component $i \in \{0..5\}$ maps to its 2–3 nearest external neighbors $\mathcal{N}_{\text{ext}}(i)$. Let:

$$e_i = \max\!\left(v'_i,\; \max_{j \in \mathcal{N}_{\text{ext}}(i)} u_j\right)$$

Then apply directional suppression with exponent $k_{\text{ext}} \in [2.0, 4.0]$:

$$v''_i = \left(\frac{v'_i}{e_i}\right)^{k_{\text{ext}}} \cdot v'_i$$

- **Why this eliminates staircasing:** Suppose a bright diagonal object barely grazes the right edge of a mostly dark cell (`v'_right = 0.25`), while the cell to its right is blazing bright (`u_right = 0.95`). Without external crunch, `0.25` is the local max inside the dark cell, so Stage A leaves it at `0.25` and draws a stray `.` or `:` halo outside the object! With Stage B, `e_right = 0.95` crushes `0.25` to `(0.25/0.95)^3 * 0.25 = 0.0045` (empty black space!), carving the silhouette cleanly to sub-cell accuracy.

---

## 3. O(1) GPU Character Matching via a `512×512` Quantized 6D LUT

Looping over 95 glyphs × 6 floats in every fragment cell costs ~1,200 ALU ops per cell. Because 6D vectors have only 6 components in `[0, 1]`, quantizing each component to **8 levels (3 bits: `0..7`)** yields:

$$8^6 = 2^{18} = 262{,}144 \text{ possible states} = 512 \times 512 \text{ pixels!}$$

You precompute the nearest glyph index once in Python (~40 ms with NumPy broadcasting, cached on disk or `@lru_cache`) and upload a tiny **256 KB `512×512` `R8` texture**. On the GPU, full 95-character shape-aware matching becomes **zero loops and 1 `texelFetch`**!

### Python Precomputation (`letters_lut.py` pattern)

```python
import numpy as np

def build_6d_lut(glyph_vectors_6d: np.ndarray) -> np.ndarray:
    """
    glyph_vectors_6d: float32 array of shape (N_glyphs, 6) in [0, 1].
    Returns a (512, 512) uint8 texture mapping any 3-bit-per-axis 6D vector -> best glyph index.
    """
    # Generate all 8^6 = 262,144 quantized query points in [0, 1]^6
    idx = np.arange(262_144, dtype=np.int32)
    q = np.stack([((idx >> (3 * k)) & 7) / 7.0 for k in range(6)], axis=1).astype(np.float32)

    # Squared Euclidean distance via fast matrix multiply: ||q - g||^2 = ||q||^2 + ||g||^2 - 2 q.g^T
    q_norm = np.sum(q * q, axis=1, keepdims=True)                  # (262144, 1)
    g_norm = np.sum(glyph_vectors_6d ** 2, axis=1, keepdims=True).T # (1, N)
    dists = q_norm + g_norm - 2.0 * (q @ glyph_vectors_6d.T)       # (262144, N)

    best = np.argmin(dists, axis=1).astype(np.uint8)
    return best.reshape(512, 512)
```

### GLSL `#version 330` Single-Fetch Lookup (`CELL_FS` pattern)

```glsl
// v is the crunched 6D vector in [0, 1]^6: float v[6]
int lookup_shape_glyph(usampler2D u_lut512, float v[6]) {
    int code = 0;
    for (int k = 0; k < 6; k++) {
        int q = int(clamp(floor(v[k] * 7.0 + 0.5), 0.0, 7.0));
        code |= (q << (3 * k));
    }
    ivec2 uv = ivec2(code & 511, code >> 9);
    return int(texelFetch(u_lut512, uv, 0).r);
}
```

---

## 4. Tone-Insensitive Structure Bonus (SIGGRAPH 2010 Insight)

Xu, Zhang & Wong (*SIGGRAPH 2010*) showed that human ASCII artists draw **dim structural details with the same crisp `/` or `(` stroke as bright ones**—controlling brightness via **character color**, not by swapping `/` for a faint `.`!
In a colored GPU ASCII engine:
- Before running the 6D LUT lookup on edge-heavy cells, **scale `v''` so `max(v'')` is boosted toward `[0.65..1.0]`** (so structural geometry always gets full-stroke characters like `/`, `)`, `V`, `L`), while multiplying the **output RGB color** by the true unboosted cell luminance!
- Flat interior regions (`variance(v) < eps`) can bypass shape-locking and blend controlled pseudo-random writing variety or embedded `words` so large fills still read as living code rather than repeating `#####` wallpaper.

---

## Related Notes in the Web
- Central Blueprint: [[02-Research/ASCII-Art-Mastery-Hub|ASCII-Art-Mastery-Hub]]
- Explicit Contour Override Pass: [[02-Research/ASCII-Edge-Extraction-DoG-Sobel-and-ETF|ASCII-Edge-Extraction-DoG-Sobel-and-ETF]]
- Value Grouping & Material Palettes for Flat Regions: [[02-Research/ASCII-ANSI-Composition-Negative-Space-and-Palettes|ASCII-ANSI-Composition-Negative-Space-and-Palettes]]
- Rendering the Chosen Glyph Sharply at Any Size: [[02-Research/ASCII-MSDF-Glyphs-and-Black-Floor-Bloom|ASCII-MSDF-Glyphs-and-Black-Floor-Bloom]]

## Sources
No links were saved when this note was written. Check a number elsewhere before relying on it.
