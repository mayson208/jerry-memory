"""Toon turnaround sheets: build a car as triangles, rasterise six views, ink the edges.

A point is (s, w, h) in metres: s back from the nose, w out from the centre line, h up.
Cars are symmetric, so decals are written for one side and tested against |w|.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont

BG, OUTER, INNER = (12, 14, 27), (16, 156, 255), (9, 122, 214)
# name: (lit, mid, shade); flat materials repeat one colour
MATS = {
    "paint": ((180, 2, 20), (160, 1, 18), (128, 0, 16)),
    "glass": ((0, 50, 132), (0, 42, 114), (0, 32, 92)),
    "black": ((3, 6, 22),) * 3,
    "trim": ((12, 18, 48), (9, 14, 38), (6, 10, 28)),
    "silver": ((168, 180, 222), (140, 152, 198), (108, 120, 168)),
    "lens": ((172, 200, 232),) * 3,
    "drl": ((240, 246, 255),) * 3,
    "blue": ((45, 120, 255),) * 3,
    "green": ((24, 120, 86),) * 3,
    "housing": ((24, 36, 76),) * 3,
    "taildark": ((110, 6, 26),) * 3,
    "glow": ((255, 112, 96),) * 3,
    "lamp": ((250, 228, 145),) * 3,
    "amber": ((247, 164, 58),) * 3,
    "red": ((243, 58, 66),) * 3,
    "tyre": ((9, 12, 28), (7, 10, 23), (5, 7, 17)),
    "disc": ((62, 70, 112), (50, 58, 96), (38, 44, 76)),
    "caliper": ((214, 24, 34), (190, 20, 30), (160, 14, 24)),
}


def curve(points):
    """Monotone cubic through (s, value) points."""
    xs = np.array([p[0] for p in points], float)
    ys = np.array([p[1] for p in points], float)
    d = np.diff(ys) / np.diff(xs)
    m = np.empty_like(ys)
    m[0], m[-1] = d[0], d[-1]
    for i in range(1, len(xs) - 1):
        m[i] = 0 if d[i - 1] * d[i] <= 0 else 2 / (1 / d[i - 1] + 1 / d[i])

    def f(x):
        x = float(np.clip(x, xs[0], xs[-1]))
        i = min(int(np.searchsorted(xs, x, "right")) - 1, len(xs) - 2)
        span = xs[i + 1] - xs[i]
        t = (x - xs[i]) / span
        return float(ys[i] * (1 + 2 * t) * (1 - t) ** 2 + m[i] * span * t * (1 - t) ** 2
                     + ys[i + 1] * t * t * (3 - 2 * t) + m[i + 1] * span * t * t * (t - 1))

    return f


# ---------- geometry ----------
class Mesh:
    def __init__(self):
        self.tris, self.normals, self.u, self.part = [], [], [], []
        self.parts = []  # (material, kind)
        self.warp = None  # optional reshaping applied to every part as it is added

    def add(self, verts, faces, mat, kind="solid", u=None, crease=38):
        """faces are polygons of vertex indices; normals are smoothed below the crease angle."""
        verts = np.asarray(verts, float)
        if self.warp is not None:
            verts = self.warp(verts)
        tris = [(f[0], f[i], f[i + 1]) for f in faces for i in range(1, len(f) - 1)]
        tris = np.array(tris)
        p = verts[tris]
        fn = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
        keep = np.linalg.norm(fn, axis=1) > 1e-10
        tris, p, fn = tris[keep], p[keep], fn[keep]
        # wind closed solids outward
        q = p - verts.mean(0)
        volume = (q[:, 0] * np.cross(q[:, 1], q[:, 2])).sum()
        if volume < -1e-9:
            tris, p, fn = tris[:, ::-1], p[:, ::-1], -fn
        unit = fn / np.linalg.norm(fn, axis=1)[:, None]
        # weld by position so that lofts smooth across their seams
        _, weld = np.unique(np.round(verts, 4), axis=0, return_inverse=True)
        weld = weld.reshape(-1)
        around = {}
        for t, tri in enumerate(tris):
            for v in tri:
                around.setdefault(weld[v], []).append(t)
        limit = np.cos(np.radians(crease))
        normals = np.empty((len(tris), 3, 3))
        for t, tri in enumerate(tris):
            for c, v in enumerate(tri):
                near = around[weld[v]]
                pick = [k for k in near if unit[k] @ unit[t] > limit]
                n = fn[pick].sum(axis=0)
                normals[t, c] = n / (np.linalg.norm(n) or 1)
        us = np.zeros((len(tris), 3)) if u is None else np.asarray(u, float)[tris]
        self.parts.append((mat, kind))
        self.tris.append(p)
        self.normals.append(normals)
        self.u.append(us)
        self.part.append(np.full(len(tris), len(self.parts) - 1))

    def done(self):
        return (np.concatenate(self.tris), np.concatenate(self.normals),
                np.concatenate(self.u), np.concatenate(self.part))


def loft(mesh, rings, mat, kind="solid", u=None, crease=38, caps=True):
    n = len(rings[0])
    verts = [v for r in rings for v in r]
    faces = []
    for k in range(len(rings) - 1):
        for i in range(n):
            j = (i + 1) % n
            faces.append([k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i])
    if caps:
        faces += [list(range(n))[::-1], [(len(rings) - 1) * n + i for i in range(n)]]
    mesh.add(verts, faces, mat, kind, None if u is None else list(u) * len(rings), crease)


def prism(mesh, a_ring, b_ring, mat, crease=30, kind="solid"):
    loft(mesh, [a_ring, b_ring], mat, kind, crease=crease)


def side_prism(mesh, outline, w0, w1, mat):
    """outline is (s, h), extruded across w."""
    prism(mesh, [(s, w0, h) for s, h in outline], [(s, w1, h) for s, h in outline], mat)


def top_prism(mesh, outline, h0, h1, mat):
    """outline is (s, w), extruded upward."""
    prism(mesh, [(s, w, h0) for s, w in outline], [(s, w, h1) for s, w in outline], mat)


def ellipsoid(mesh, c, radii, mat, n=20, squash=0.7):
    rings = []
    for j in range(1, n // 2 + 3):
        a = -np.pi / 2 + np.pi * j / (n // 2 + 3)
        ring = []
        for i in range(n):
            b = 2 * np.pi * i / n
            v = (np.cos(a) * np.cos(b), np.cos(a) * np.sin(b), np.sin(a))
            ring.append(tuple(c[k] + radii[k] * np.sign(v[k]) * abs(v[k]) ** squash for k in range(3)))
        rings.append(ring)
    loft(mesh, rings, mat, crease=50)


def tube(mesh, p0, p1, radius, mat, n=28):
    """A closed cylinder from p0 to p1."""
    p0, p1 = np.array(p0, float), np.array(p1, float)
    axis = (p1 - p0) / np.linalg.norm(p1 - p0)
    a = np.cross(axis, (0, 0, 1) if abs(axis[2]) < 0.9 else (1, 0, 0))
    a /= np.linalg.norm(a)
    b = np.cross(axis, a)
    ring = [radius * (a * np.cos(t) + b * np.sin(t)) for t in np.linspace(0, 2 * np.pi, n, endpoint=False)]
    loft(mesh, [[p0 + r for r in ring], [p1 + r for r in ring]], mat)


# ---------- views ----------
def basis(f, r):
    f, r = np.array(f, float), np.array(r, float)
    f /= np.linalg.norm(f)
    r /= np.linalg.norm(r)
    return r, np.cross(f, r), f


def views():
    def quarter(end, az=42, el=17):
        a, e = np.radians(az), np.radians(el)
        return basis((end * np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)),
                     (-np.sin(a), end * np.cos(a), 0))

    def head(end, el=5):
        e = np.radians(el)
        return basis((end * np.cos(e), 0, np.sin(e)), (0, end, 0))

    return [  # label, basis, camera distance (0 = parallel), max width, max height in cell pixels
        ("Front three-quarter", quarter(-1), 14, 825, 525),
        ("Front", head(-1), 30, 700, 538),
        ("Side", basis((0, 1, 0), (-1, 0, 0)), 0, 894, 525),
        ("Rear three-quarter", quarter(1), 14, 825, 525),
        ("Rear", head(1), 30, 700, 538),
        ("Top", basis((0, 0, 1), (-1, 0, 0)), 0, 894, 525),
    ]


def raster(data, view, cell, ss, arch, parts):
    tris, normals, us, part = data
    (r, u, f), dist, max_w, max_h = view[1], view[2], view[3], view[4]
    flat = tris.reshape(-1, 3)
    centre = (flat.min(0) + flat.max(0)) / 2
    rel = flat - centre
    depth = rel @ f  # larger is nearer
    k = dist / (dist - depth) if dist else np.ones(len(depth))
    x, y = (rel @ r) * k, (rel @ u) * k
    scale = min(max_w / (x.max() - x.min()), max_h / (y.max() - y.min())) * ss
    X = cell[0] * ss / 2 + (x - (x.max() + x.min()) / 2) * scale
    Y = cell[1] * ss * 0.54 - (y - (y.max() + y.min()) / 2) * scale
    X, Y, K, Z = X.reshape(-1, 3), Y.reshape(-1, 3), k.reshape(-1, 3), depth.reshape(-1, 3)

    W, H = cell[0] * ss, cell[1] * ss
    zbuf = np.full((H, W), -1e9)
    tid = np.full((H, W), -1, np.int32)
    bary = np.zeros((H, W, 3))
    arch_part = np.array([kind == "body" for _, kind in parts])[part]
    for t in range(len(tris)):
        xs, ys = X[t], Y[t]
        x0, x1 = max(int(xs.min()), 0), min(int(xs.max()) + 2, W)
        y0, y1 = max(int(ys.min()), 0), min(int(ys.max()) + 2, H)
        if x0 >= x1 or y0 >= y1:
            continue
        area = (xs[1] - xs[0]) * (ys[2] - ys[0]) - (xs[2] - xs[0]) * (ys[1] - ys[0])
        if abs(area) < 1e-9:
            continue
        gx = np.arange(x0, x1) + 0.5
        gy = (np.arange(y0, y1) + 0.5)[:, None]
        b1 = ((gx - xs[0]) * (ys[2] - ys[0]) - (xs[2] - xs[0]) * (gy - ys[0])) / area
        b2 = ((xs[1] - xs[0]) * (gy - ys[0]) - (gx - xs[0]) * (ys[1] - ys[0])) / area
        b0 = 1 - b1 - b2
        hit = (b0 >= -1e-6) & (b1 >= -1e-6) & (b2 >= -1e-6)
        if not hit.any():
            continue
        iy, ix = np.nonzero(hit)
        b = np.stack([b0[hit], b1[hit], b2[hit]], 1)
        z = b @ Z[t]
        if dist:  # perspective-correct weights
            b = b * K[t]
            b /= b.sum(1)[:, None]
            z = b @ Z[t]
        iy, ix = iy + y0, ix + x0
        near = z > zbuf[iy, ix]
        if arch_part[t] and near.any():
            near &= ~arch(b @ tris[t])
        if near.any():
            iy, ix = iy[near], ix[near]
            zbuf[iy, ix] = z[near]
            tid[iy, ix] = t
            bary[iy, ix] = b[near]
    return zbuf, tid, bary


def inside(a, b, poly):
    hit = np.zeros(a.shape, bool)
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        cross = (y0 > b) != (y1 > b)
        if cross.any():
            hit[cross] ^= a[cross] < x0 + (b[cross] - y0) / (y1 - y0) * (x1 - x0)
    return hit


def shade(data, car, view, cell, ss):
    tris, normals, us, part = data
    zbuf, tid, bary = raster(data, view, cell, ss, car.in_arch, car.mesh.parts)
    H, W = tid.shape
    on = tid >= 0
    t, b = tid[on], bary[on]
    pos = np.einsum("ni,nij->nj", b, tris[t])
    nor = np.einsum("ni,nij->nj", b, normals[t])
    nor /= np.linalg.norm(nor, axis=1)[:, None] + 1e-12
    uu = (b * us[t]).sum(1)
    pid = part[t]
    r, u, f = view[1]
    facing = nor @ f
    nor = np.where((facing < 0)[:, None], -nor, nor)  # two-sided

    names = list(MATS)
    mat = np.array([names.index(m) for m, _ in car.mesh.parts])[pid]
    kind = np.array([k for _, k in car.mesh.parts])[pid]
    region = pid + 1
    s, w, h = pos[:, 0], np.abs(pos[:, 1]), pos[:, 2]
    s = car.unwarp(s, w)  # decals are written for the car before its nose and tail are rounded
    outward = np.where((facing < 0)[:, None], -nor, nor)
    next_id = len(car.mesh.parts) + 1
    for plane, colour, poly, opt in car.decals:
        kinds = opt.get("on", ("body",))
        m = np.isin(kind, kinds)
        ny = np.abs(outward[:, 1])
        if plane == "front":
            a, c = w, h
            m &= (s < opt.get("smax", 0.95)) & (nor[:, 0] < -opt.get("n", 0.22))
        elif plane == "rear":
            a, c = w, h
            m &= (s > car.length - opt.get("smax", 0.95)) & (nor[:, 0] > opt.get("n", 0.22))
        elif plane == "side":
            a, c = s, h
            m &= ny > opt.get("n", 0.42)
        else:
            a, c = s, w
            m &= (nor[:, 2] > opt.get("n", 0.45)) & (h > opt.get("hmin", 0.4))
        if "umin" in opt:
            m &= uu >= opt["umin"]
        if "umax" in opt:
            m &= uu <= opt["umax"]
        idx = np.nonzero(m)[0]
        if not len(idx):
            next_id += 1
            continue
        xs, ys = [p[0] for p in poly], [p[1] for p in poly]
        ai, ci = a[idx], c[idx]
        box = (ai >= min(xs)) & (ai <= max(xs)) & (ci >= min(ys)) & (ci <= max(ys))
        idx = idx[box]
        idx = idx[inside(a[idx], c[idx], list(poly))]
        if colour:
            mat[idx] = names.index(colour)
        if not opt.get("noline"):
            region[idx] = next_id
        next_id += 1

    light = f + 0.75 * u - 0.35 * r
    light /= np.linalg.norm(light)
    d = nor @ light
    band = np.where(d > 0.66, 0, np.where(d > 0.36, 1, 2))
    table = np.array([MATS[n] for n in names], np.uint8)
    img = np.empty((H, W, 3), np.uint8)
    img[:] = BG
    colours = table[mat, band]
    colours[(facing < -0.05) & (kind == "body")] = (3, 6, 22)  # the inside of the shell, seen through an arch
    img[on] = colours

    # ink: between regions, at jumps in depth, at hard creases
    rid = np.zeros((H, W), np.int32)
    rid[on] = region
    nmap = np.zeros((H, W, 3), np.float32)
    nmap[on] = nor
    z = np.where(on, zbuf, -1e3)
    outer = np.zeros((H, W), bool)
    inner = np.zeros((H, W), bool)
    for axis in (0, 1):
        a = [slice(None)] * 2
        c = [slice(None)] * 2
        a[axis], c[axis] = slice(1, None), slice(None, -1)
        a, c = tuple(a), tuple(c)
        sil = on[a] != on[c]
        both = on[a] & on[c]
        jump = both & (np.abs(z[a] - z[c]) > 0.05)
        edge = both & ((rid[a] != rid[c]) | ((nmap[a] * nmap[c]).sum(-1) < 0.86))
        outer[a] |= sil | jump
        inner[a] |= edge
    img[dilate(inner, ss * 0.75)] = INNER
    img[dilate(outer, ss * 1.6)] = OUTER
    return Image.fromarray(img).resize(cell, Image.LANCZOS)


def dilate(mask, radius):
    out = mask.copy()
    n = int(np.ceil(radius))
    for dy in range(-n, n + 1):
        for dx in range(-n, n + 1):
            if (dx or dy) and dx * dx + dy * dy <= radius * radius + 0.5:
                out |= np.roll(mask, (dy, dx), (0, 1))
    return out


def sheet(car, path, ss=3, only=None):
    cell = (1000, 700)
    out = Image.new("RGB", (cell[0] * 3, cell[1] * 2), BG)
    font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 28)
    data = car.mesh.done()
    for i, view in enumerate(views()):
        if only is not None and i not in only:
            continue
        x, y = i % 3 * cell[0], i // 3 * cell[1]
        out.paste(shade(data, car, view, cell, ss), (x, y))
        ImageDraw.Draw(out).text((x + 26, y + 14), view[0], font=font, fill=(214, 218, 245))
    out.save(path)
