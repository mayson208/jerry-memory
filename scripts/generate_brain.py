"""
generate_brain.py — Procedurally renders a 3D rotating glowing neural brain GIF
for the JERRY-MEMORY GitHub README (matched to GitHub dark mode #0d1117).

Usage:
    python scripts/generate_brain.py
"""

import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT_PATH = Path(__file__).resolve().parent.parent / "assets" / "jerry-brain.gif"
BG_COLOR = (13, 17, 23)  # GitHub dark mode #0d1117

WIDTH, HEIGHT = 480, 340
FRAMES = 60
FPS = 20


def generate_brain_points(seed: int = 42):
    """Generate a 3D point cloud shaped like a two-hemisphere human brain + cerebellum."""
    rng = np.random.default_rng(seed)
    points = []
    regions = []  # 0 = cortex, 1 = cerebellum, 2 = inner core

    # 1. Left & right cerebral hemispheres (Fibonacci-like + jittered surface)
    n_hemi = 190
    for side in (-1.0, 1.0):
        u = rng.uniform(0, 1, n_hemi)
        v = rng.uniform(0, 1, n_hemi)
        theta = 2 * np.pi * u
        phi = np.arccos(2 * v - 1)

        # Base ellipsoid elongated front-to-back (z) and slightly flattened bottom
        sx = np.sin(phi) * np.cos(theta)
        sy = np.cos(phi)
        sz = np.sin(phi) * np.sin(theta)

        # Keep hemisphere mostly on its side of the longitudinal fissure
        x = abs(sx) * 0.62 + 0.07
        y = sy * 0.68
        z = sz * 0.96

        # Flatten underside of frontal/temporal lobes slightly
        y = np.where(y < -0.15, y * 0.72 - 0.04, y)

        # Taper frontal pole (z > 0) slightly narrower than parietal/occipital
        x = x * (1.0 - 0.14 * np.clip(z, 0, 1))

        # Subtle cortical folds (gyri/sulci)
        fold = 1.0 + 0.065 * np.sin(6.0 * z + 4.0 * y) * np.cos(5.0 * x)
        x = side * x * fold
        y = (y + 0.10) * fold
        z = z * fold

        for px, py, pz in zip(x, y, z):
            points.append((px, py, pz))
            regions.append(0)

    # 2. Cerebellum (lower back)
    n_cereb = 55
    u = rng.uniform(0, 1, n_cereb)
    v = rng.uniform(0, 1, n_cereb)
    theta = 2 * np.pi * u
    phi = np.arccos(2 * v - 1)
    cx = np.sin(phi) * np.cos(theta) * 0.48
    cy = np.cos(phi) * 0.28 - 0.42
    cz = np.sin(phi) * np.sin(theta) * 0.34 - 0.52
    for px, py, pz in zip(cx, cy, cz):
        points.append((px, py, pz))
        regions.append(1)

    # 3. Inner neural core / corpus callosum
    n_core = 35
    pts_core = rng.normal(0, 0.25, size=(n_core, 3))
    pts_core[:, 2] *= 1.5
    pts_core[:, 1] *= 0.7
    for px, py, pz in pts_core:
        points.append((px, py, pz))
        regions.append(2)

    pts = np.array(points, dtype=np.float64)
    regions = np.array(regions, dtype=np.int32)
    return pts, regions


def build_edges(pts: np.ndarray, k: int = 4, max_dist: float = 0.36):
    """Connect each neuron to its k nearest neighbors within max_dist."""
    n = len(pts)
    edges = set()
    for i in range(n):
        dists = np.linalg.norm(pts - pts[i], axis=1)
        order = np.argsort(dists)
        count = 0
        for j in order[1:]:
            if dists[j] > max_dist:
                break
            a, b = (i, int(j)) if i < j else (int(j), i)
            edges.add((a, b))
            count += 1
            if count >= k:
                break
    return list(edges)


def make_background():
    """Create dark #0d1117 background with a soft Obsidian-purple radial glow."""
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH]
    cx, cy = WIDTH / 2.0, HEIGHT / 2.0
    dist = np.sqrt(((xx - cx) / (WIDTH * 0.42)) ** 2 + ((yy - cy) / (HEIGHT * 0.48)) ** 2)
    glow = np.clip(1.0 - dist, 0.0, 1.0) ** 2.4

    r = np.clip(BG_COLOR[0] + glow * 46, 0, 255).astype(np.uint8)
    g = np.clip(BG_COLOR[1] + glow * 20, 0, 255).astype(np.uint8)
    b = np.clip(BG_COLOR[2] + glow * 88, 0, 255).astype(np.uint8)
    return Image.fromarray(np.stack([r, g, b], axis=-1), mode="RGB")


def render_gif():
    pts, regions = generate_brain_points(seed=42)
    edges = build_edges(pts, k=4, max_dist=0.35)
    bg_base = make_background()

    # Pre-assign pulse phases to nodes for synaptic firing effect
    rng = np.random.default_rng(7)
    node_phase = rng.uniform(0, 2 * np.pi, len(pts))
    is_cyan_node = rng.uniform(0, 1, len(pts)) < 0.24

    frames = []
    tilt_x = math.radians(16)
    cos_tx, sin_tx = math.cos(tilt_x), math.sin(tilt_x)
    cam_dist = 3.55
    scale = 345.0

    for f in range(FRAMES):
        angle = 2 * math.pi * (f / FRAMES)
        cos_a, sin_a = math.cos(angle), math.sin(angle)

        # Rotate around Y, then tilt around X
        rx = pts[:, 0] * cos_a + pts[:, 2] * sin_a
        rz0 = -pts[:, 0] * sin_a + pts[:, 2] * cos_a
        ry = pts[:, 1] * cos_tx - rz0 * sin_tx
        rz = pts[:, 1] * sin_tx + rz0 * cos_tx

        # Perspective projection
        factor = scale / (cam_dist - rz)
        px = WIDTH / 2.0 + rx * factor
        py = HEIGHT / 2.0 - ry * factor

        # Depth normalized 0 (back) -> 1 (front)
        depth_norm = np.clip((rz + 1.15) / 2.3, 0.0, 1.0)

        # Draw on RGBA glow layer + crisp layer
        frame = bg_base.copy().convert("RGBA")
        glow_layer = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
        sharp_layer = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
        gdraw = ImageDraw.Draw(glow_layer)
        sdraw = ImageDraw.Draw(sharp_layer)

        # Subtle holographic orbital ring at base
        ring_pts = []
        for k_idx in range(64):
            ra = 2 * math.pi * k_idx / 64.0 + angle * 0.5
            rrx = 1.28 * math.cos(ra)
            rrz0 = 1.28 * math.sin(ra)
            rry = -0.78 * cos_tx - rrz0 * sin_tx
            rrz = -0.78 * sin_tx + rrz0 * cos_tx
            rf = scale / (cam_dist - rrz)
            ring_pts.append((WIDTH / 2.0 + rrx * rf, HEIGHT / 2.0 - rry * rf))
        sdraw.line(ring_pts + [ring_pts[0]], fill=(124, 58, 237, 45), width=1)

        # Sort edges back-to-front
        edge_depths = [(0.5 * (depth_norm[a] + depth_norm[b]), a, b) for a, b in edges]
        edge_depths.sort(key=lambda t: t[0])

        pulse_time = 2 * math.pi * (f / FRAMES) * 2.0  # 2 pulse cycles per rotation
        for d, a, b in edge_depths:
            pulse = 0.5 + 0.5 * math.sin(pulse_time + 0.5 * (node_phase[a] + node_phase[b]))
            alpha = int(28 + d * 125 + pulse * 40)
            if is_cyan_node[a] and is_cyan_node[b]:
                col = (56, 189, 248, min(255, alpha))
            else:
                # Obsidian violet -> bright lavender gradient by depth
                r_c = int(124 + d * 68)
                g_c = int(58 + d * 78)
                b_c = int(237 + d * 18)
                col = (r_c, g_c, b_c, min(255, alpha))

            line_xy = [(px[a], py[a]), (px[b], py[b])]
            sdraw.line(line_xy, fill=col, width=1)
            if d > 0.65 and pulse > 0.72:
                gdraw.line(line_xy, fill=(col[0], col[1], col[2], 95), width=2)

        # Sort nodes back-to-front
        node_order = np.argsort(rz)
        for idx in node_order:
            d = float(depth_norm[idx])
            pulse = 0.5 + 0.5 * math.sin(pulse_time + node_phase[idx])
            radius = 1.2 + d * 2.1 + (0.7 if pulse > 0.8 else 0.0)
            x0, y0 = float(px[idx]), float(py[idx])

            if is_cyan_node[idx]:
                col = (56, 189, 248, int(90 + d * 165))
                core = (224, 242, 254, int(110 + d * 145))
            elif regions[idx] == 1:
                col = (168, 85, 247, int(80 + d * 160))
                core = (243, 232, 255, int(100 + d * 140))
            else:
                col = (139, 92, 246, int(85 + d * 170))
                core = (237, 233, 254, int(100 + d * 155))

            if d > 0.45:
                gr = radius * 2.3
                gdraw.ellipse((x0 - gr, y0 - gr, x0 + gr, y0 + gr), fill=(col[0], col[1], col[2], int(65 + pulse * 60)))

            sdraw.ellipse((x0 - radius, y0 - radius, x0 + radius, y0 + radius), fill=col)
            if d > 0.55:
                cr = max(0.8, radius * 0.45)
                sdraw.ellipse((x0 - cr, y0 - cr, x0 + cr, y0 + cr), fill=core)

        # Composite bloom + sharp layers
        glow_blurred = glow_layer.filter(ImageFilter.GaussianBlur(radius=3.5))
        frame = Image.alpha_composite(frame, glow_blurred)
        frame = Image.alpha_composite(frame, sharp_layer)
        frames.append(frame.convert("RGB").quantize(colors=128, method=Image.Quantize.MEDIANCUT))

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        OUT_PATH,
        save_all=True,
        append_images=frames[1:],
        duration=int(1000 / FPS),
        loop=0,
        optimize=True,
    )
    size_kb = OUT_PATH.stat().st_size / 1024
    print(f"[generate_brain] Saved {OUT_PATH} ({size_kb:.1f} KB, {FRAMES} frames)")


if __name__ == "__main__":
    render_gif()
