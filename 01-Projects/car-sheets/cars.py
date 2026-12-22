"""The four cars. Drawn by eye, not traced from blueprints. DB12 and M4 proportions and faces follow published
dimensions and Wikimedia Commons photos; lamps on all four were redrawn from photos.

    uv run --no-project --with pillow --with numpy python cars.py              all four sheets
    uv run --no-project --with pillow --with numpy python cars.py gt500 db12   just those

(The system Pillow 9.5 on this PC segfaults on text labels, hence the isolated environment.)
"""
import os
import sys

import numpy as np

from engine import Mesh, curve, ellipsoid, inside, loft, prism, sheet, side_prism, top_prism, tube


class Car:
    """spec: dimensions and the profile curves; add_* put details on it."""

    def __init__(self, length, front_axle, wheelbase, tyre_f, tyre_r, top, fender, under, half,
                 roof, roof_half, base_half, cabin, screen_end, rear_glass, nose=0.0, tail=0.0):
        self.length = length
        self.axles = (front_axle, front_axle + wheelbase)
        self.tyres = (tyre_f, tyre_r)  # (radius, width)
        self.top, self.fender, self.under, self.half = map(curve, (top, fender, under, half))
        self.roof, self.roof_half, self.base_half = map(curve, (roof, roof_half, base_half))
        self.cabin, self.screen_end, self.rear_glass = cabin, screen_end, rear_glass
        self.mesh, self.decals = Mesh(), []
        # plan-view rounding: how far the corners sweep back from the tip of the nose and in from the tail
        self.nose, self.tail = nose, tail
        self.nose_run = front_axle - tyre_f[0] - 0.045  # both stop short of the wheel arches
        self.tail_run = length - self.axles[1] - tyre_r[0] - 0.045
        if nose or tail:
            self.mesh.warp = self.warp
        self.make_body()
        self.make_cabin()
        self.make_arches()

    # ----- shell -----
    def sweep(self, s, w):
        """How far the point at (s, w) slides along the car. The centre line never moves."""
        a = np.minimum(np.abs(w) / self.half(self.nose_run), 1.1) ** 2.5
        front = np.clip(1 - s / self.nose_run, 0, 1) ** 1.5
        rear = np.clip(1 - (self.length - s) / self.tail_run, 0, 1) ** 1.5
        return a * (self.nose * front - self.tail * rear)

    def warp(self, verts):
        out = verts.copy()
        out[:, 0] += self.sweep(verts[:, 0], verts[:, 1])
        return out

    def unwarp(self, s, w):
        if not (self.nose or self.tail):
            return s
        flat = s
        for _ in range(30):
            flat = s - self.sweep(flat, w)
        return flat

    def section(self, s):
        W, hc, hf, hu = self.half(s), self.top(s), self.fender(s), self.under(s)
        mid = hu + (hf - hu) * 0.52
        return [(0, hc), (W * 0.36, hc + (hf - hc) * 0.10), (W * 0.60, hc + (hf - hc) * 0.62),
                (W * 0.76, hf + 0.004), (W * 0.89, hf - 0.022), (W * 0.965, hf - 0.085),
                (W * 0.997, mid + 0.05), (W, mid - 0.06), (W * 0.975, hu + 0.085), (W * 0.91, hu),
                (W * 0.5, hu), (0, hu)]

    def make_body(self):
        L = self.length
        stations = sorted(set(np.round(np.concatenate([
            np.linspace(0, 0.3, 14), np.linspace(0.3, L - 0.3, 90), np.linspace(L - 0.3, L, 14)]), 4)))
        rings = []
        for s in stations:
            half = self.section(s)
            rings.append([(s, w, h) for w, h in half] + [(s, -w, h) for w, h in half[-2:0:-1]])
        loft(self.mesh, rings, "paint", "body", crease=33, caps=False)
        for ring in (rings[0], rings[-1][::-1]):  # fan each end from its middle: a fan from the rim leaves slivers
            n = len(ring)
            middle = np.mean(ring, axis=0)
            if not (self.nose or self.tail):
                self.mesh.add(ring + [tuple(middle)], [[i, (i + 1) % n, n] for i in range(n)], "paint", "body",
                              crease=33)
                continue
            # a rounded end needs rings inside the cap, or it would come to a point
            caps = [[tuple(middle + (np.array(p) - middle) * t) for p in ring] for t in np.linspace(1, 0.04, 16)]
            loft(self.mesh, caps, "paint", "body", crease=33, caps=False)
            self.mesh.add(caps[-1], [list(range(n))], "paint", "body", crease=33)

    def cabin_section(self, s):
        base = self.top(s) - 0.025
        top = max(self.roof(s), base + 0.012)
        rise = top - base
        rw, bw = self.roof_half(s), self.base_half(s)
        edge = top - min(0.075, rise * 0.3)
        pts = [(0, top, 0), (rw * 0.55, top - rise * 0.025, 0.55), (rw * 0.88, top - (top - edge) * 0.45, 0.9),
               (rw, edge, 1.0), (rw + (bw - rw) * 0.18, edge - (edge - base) * 0.09, 1.1),
               (rw + (bw - rw) * 0.62, base + (edge - base) * 0.45, 1.55), (bw, base, 2.0), (bw * 0.6, base - 0.08, 2.2),
               (0, base - 0.08, 2.3)]
        return pts

    def make_cabin(self):
        a, b = self.cabin
        rings, us = [], []
        for s in np.linspace(a, b, 100):
            half = self.cabin_section(s)
            full = half + [(-w, h, u) for w, h, u in half[-2:0:-1]]
            rings.append([(s, w, h) for w, h, _ in full])
            us = [u for _, _, u in full]
        loft(self.mesh, rings, "paint", "cabin", u=us, crease=33)
        # windscreen and rear window: the middle of the shell, ahead of and behind the roof
        for lo, hi in ((a + 0.04, self.screen_end), (self.rear_glass, b - 0.06)):
            self.decals.append(("top", "glass", [(lo, -0.1), (hi, -0.1), (hi, 2), (lo, 2)],
                                {"on": ("cabin",), "umax": 0.9, "n": -1, "hmin": 0}))

    def windows(self, glass, pillars=()):
        self.decals.append(("side", "glass", glass, {"on": ("cabin",), "umin": 1.06, "umax": 2.0, "n": 0}))
        for p in pillars:
            self.decals.append(("side", "black", p, {"on": ("cabin",), "umin": 1.06, "umax": 2.0, "n": 0}))

    def make_arches(self):
        self.track = []
        for axle, (r, width) in zip(self.axles, self.tyres):
            out = self.half(axle) - 0.012
            self.track.append(out - width / 2)
            arch = r + 0.045
            for sign in (1, -1):
                inner = sign * (out - width - 0.06)
                rim = [(axle + arch * np.cos(a), r + arch * np.sin(a)) for a in np.linspace(0, np.pi, 30)]
                rim = [(axle + arch, self.under(axle + arch))] + rim + [(axle - arch, self.under(axle - arch))]
                # liner and back wall of the wheel well
                faces = [[i, i + 1, i + 1 + len(rim), i + len(rim)] for i in range(len(rim) - 1)]
                verts = [(s, inner, h) for s, h in rim] + [(s, sign * (out - 0.07), h) for s, h in rim]
                self.mesh.add(verts, faces, "black")
                self.mesh.add([(s, inner, h) for s, h in rim], [list(range(len(rim)))], "black")

    def in_arch(self, p):
        s, w, h = p[:, 0], np.abs(p[:, 1]), p[:, 2]
        cut = np.zeros(len(p), bool)
        for axle, (r, width) in zip(self.axles, self.tyres):
            arch = r + 0.045
            d = np.abs(s - axle)
            hole = ((d ** 2 + (h - r) ** 2 < arch ** 2) | ((d < arch) & (h < r)))
            cut |= hole & (w > self.half(axle) - width - 0.07)
        return cut

    # ----- details -----
    def decal(self, plane, mat, poly, **opt):
        self.decals.append((plane, mat, poly, opt))

    def stroke(self, plane, mat, pts, width, **opt):
        """A thin band along a path: light guides, grille slats, laser threads. No ink round it by default."""
        opt.setdefault("noline", True)
        pts = [np.array(p, float) for p in pts]
        for a, b in zip(pts, pts[1:]):
            d = (b - a) / np.linalg.norm(b - a)
            n = np.array((-d[1], d[0])) * width / 2
            a2, b2 = a - d * width * 0.35, b + d * width * 0.35  # overlap the joints
            self.decals.append((plane, mat, [tuple(a2 + n), tuple(b2 + n), tuple(b2 - n), tuple(a2 - n)], opt))

    def lamp_unit(self, plane, outline, rim=0.012, fill="black", edge="lens", **opt):
        """A headlamp or tail lamp housing with a bright surround."""
        self.decals.append((plane, fill, outline, opt))
        self.stroke(plane, edge, outline + [outline[0]], rim, **opt)

    def honeycomb(self, plane, outline, pitch=0.045, mat="housing", **opt):
        opt.setdefault("noline", True)
        a0, a1 = min(p[0] for p in outline), max(p[0] for p in outline)
        b0, b1 = min(p[1] for p in outline), max(p[1] for p in outline)
        for j, b in enumerate(np.arange(b0 + pitch / 2, b1, pitch * 0.87)):
            for a in np.arange(a0 + (j % 2) * pitch / 2, a1, pitch):
                cell = [(a + pitch * 0.4 * np.cos(t), b + pitch * 0.4 * np.sin(t))
                        for t in np.linspace(0, 2 * np.pi, 6, endpoint=False)]
                pts = np.array(cell)
                if inside(pts[:, 0], pts[:, 1], outline).all():
                    self.decals.append((plane, mat, cell, opt))

    def wheels(self, spokes, twin=0.0, width=0.036, rim=0.74):
        for axle, (r, tw), y in zip(self.axles, self.tyres, self.track):
            for sign in (1, -1):
                def ring(radius, x, n=72):
                    return [(axle + radius * np.cos(a), sign * (y + x), r + radius * np.sin(a))
                            for a in np.linspace(0, 2 * np.pi, n, endpoint=False)]

                def band(profile, mat):
                    loft(self.mesh, [ring(*p) for p in profile], mat, caps=False, crease=62)

                half, R = tw / 2, r * rim
                band([(R, -half), (r - 0.03, -half), (r, -half + 0.05), (r, half - 0.05), (r - 0.012, half - 0.012),
                      (r - 0.04, half), (R + 0.006, half - 0.006)], "tyre")
                band([(R + 0.006, half - 0.006), (R - 0.004, half + 0.002), (R - 0.028, half - 0.012),
                      (R - 0.032, half - 0.08)], "silver")
                self.mesh.add(ring(R - 0.02, -0.01), [list(range(72))], "black")
                self.mesh.add(ring(R * 0.80, 0.02), [list(range(72))], "disc")
                # red caliper, ahead of the rear axle and behind the front one
                mid = np.radians(10 if axle == self.axles[0] else 170)
                arc = np.linspace(mid - 0.75, mid + 0.75, 14)
                shape = [(axle - R * 0.86 * np.cos(a), r + R * 0.86 * np.sin(a)) for a in arc]
                shape += [(axle - R * 0.52 * np.cos(a), r + R * 0.52 * np.sin(a)) for a in arc[::-1]]
                side_prism(self.mesh, shape, sign * (y + 0.025), sign * (y + 0.06), "caliper")
                face = half - 0.04
                for k in range(spokes):
                    base = np.pi / 2 + 2 * np.pi * k / spokes
                    for off in ((-twin, twin) if twin else (0.0,)):
                        a0, a1 = base + off * 0.45, base + off
                        pts = []
                        for radius, a, side, x in ((0.045, a0, -1, face + 0.012), (R - 0.022, a1, -1, face + 0.004),
                                                   (R - 0.022, a1, 1, face + 0.004), (0.045, a0, 1, face + 0.012)):
                            s = axle + radius * np.cos(a) - side * width / 2 * np.sin(a)
                            h = r + radius * np.sin(a) + side * width / 2 * np.cos(a)
                            pts.append((s, sign * (y + x), h))
                        prism(self.mesh, [(s, w - sign * 0.03, h) for s, w, h in pts], pts, "silver")
                tube(self.mesh, (axle, sign * (y + face - 0.05), r), (axle, sign * (y + face + 0.022), r), 0.066, "silver")
                tube(self.mesh, (axle, sign * (y + face + 0.02), r), (axle, sign * (y + face + 0.03), r), 0.028, "trim")

    def mirrors(self, s, w, h, size=(0.085, 0.13, 0.062), mat="paint", stalk_w=0.72):
        for sign in (1, -1):
            ellipsoid(self.mesh, (s, sign * w, h), size, mat)
            prism(self.mesh, [(s - 0.04, sign * stalk_w, h - 0.085), (s + 0.04, sign * stalk_w, h - 0.085),
                              (s + 0.04, sign * stalk_w, h - 0.055), (s - 0.04, sign * stalk_w, h - 0.055)],
                  [(s - 0.03, sign * (w - 0.05), h - 0.035), (s + 0.03, sign * (w - 0.05), h - 0.035),
                   (s + 0.03, sign * (w - 0.05), h - 0.005), (s - 0.03, sign * (w - 0.05), h - 0.005)], "trim")

    def pipes(self, ws, h, radius):
        L = self.length
        for w in ws:
            for sign in (1, -1):
                tube(self.mesh, (L - 0.21, sign * w, h), (L + 0.006, sign * w, h), radius, "silver")
                tube(self.mesh, (L - 0.02, sign * w, h), (L + 0.009, sign * w, h), radius * 0.72, "black")

    def splitter(self, h, thick=0.035, mat="black", reach=0.55):
        """A front lip. Its leading edge is the nose itself, so the car keeps its published length."""
        out = [(s, self.half(s + 0.05) * 0.985) for s in (0.0, 0.05, 0.14, 0.3, reach)]
        edge = [(0.0, w) for w in np.linspace(-out[0][1], out[0][1], 17)[1:-1]]
        top_prism(self.mesh, [(s, -w) for s, w in out[::-1]] + edge + out, h, h + thick, mat)

    def skirt(self, h0, h1, mat="black"):
        a = self.axles[0] + self.tyres[0][0] + 0.09
        b = self.axles[1] - self.tyres[1][0] - 0.09
        self.decal("side", mat, [(a, 0), (b, 0), (b, h1), (a, h0)], n=0.2)


def oval(mesh, s0, s1, w, h, rw, rh, mat, n=32):
    """An elliptical pipe from s0 to s1."""
    ring = [(rw * np.cos(t), rh * np.sin(t)) for t in np.linspace(0, 2 * np.pi, n, endpoint=False)]
    loft(mesh, [[(s, w + a, h + b) for a, b in ring] for s in (s0, s1)], mat)


def rect(a0, a1, b0, b1):
    return [(a0, b0), (a1, b0), (a1, b1), (a0, b1)]


def disc(a, b, ra, rb=None, n=24):
    return [(a + ra * np.cos(t), b + (rb or ra) * np.sin(t)) for t in np.linspace(0, 2 * np.pi, n, endpoint=False)]


# ---------------------------------------------------------------------------
def gt500():
    c = Car(
        length=4.82, front_axle=0.98, wheelbase=2.72, tyre_f=(0.348, 0.30), tyre_r=(0.352, 0.32),
        top=[(0, 0.71), (0.07, 0.775), (0.35, 0.855), (0.9, 0.925), (1.75, 0.95), (2.5, 0.915), (3.9, 1.02),
             (4.25, 1.065), (4.66, 1.07), (4.76, 1.055), (4.82, 0.97)],
        fender=[(0, 0.68), (0.3, 0.83), (0.98, 0.93), (1.75, 0.925), (2.8, 0.895), (3.7, 1.02), (4.35, 1.055),
                (4.82, 0.965)],
        under=[(0, 0.235), (0.35, 0.17), (1.0, 0.165), (3.8, 0.175), (4.4, 0.29), (4.82, 0.40)],
        half=[(0, 0.79), (0.1, 0.875), (0.4, 0.945), (0.98, 0.968), (1.9, 0.935), (2.8, 0.93), (3.7, 0.975),
              (4.45, 0.94), (4.82, 0.85)],
        roof=[(1.68, 0.97), (2.05, 1.17), (2.45, 1.33), (2.85, 1.381), (3.15, 1.365), (3.5, 1.285),
              (3.85, 1.17), (4.2, 1.06)],
        roof_half=[(1.68, 0.60), (2.2, 0.575), (2.9, 0.58), (3.5, 0.55), (4.2, 0.60)],
        base_half=[(1.68, 0.66), (2.1, 0.80), (3.0, 0.815), (3.7, 0.76), (4.2, 0.66)],
        cabin=(1.68, 4.18), screen_end=2.43, rear_glass=3.28)
    c.windows([(1.98, 0.955), (2.24, 1.17), (2.55, 1.29), (2.95, 1.315), (3.3, 1.27), (3.55, 1.17), (3.62, 1.06),
               (3.3, 0.975)], pillars=[rect(2.93, 3.0, 0.9, 1.4)])
    # doors, handle, fender vent, skirt
    c.decal("side", None, [(1.86, 0.30), (1.98, 0.62), (1.90, 0.93), (3.20, 0.935), (3.30, 0.65), (3.14, 0.30)])
    c.decal("side", "trim", [(2.93, 0.83), (3.13, 0.84), (3.12, 0.875), (2.94, 0.87)])
    c.decal("side", "black", [(1.52, 0.66), (1.66, 0.68), (1.60, 0.80), (1.50, 0.78)])
    c.decal("side", None, [(1.45, 0.40), (3.2, 0.42), (3.45, 0.60), (3.2, 0.50), (1.6, 0.47)])
    c.skirt(0.235, 0.255)
    # hood: shut line, the big extractor and its louvres
    c.decal("top", None, [(0.16, -0.1), (0.16, 0.56), (0.55, 0.66), (1.66, 0.72), (1.66, -0.1)])
    c.decal("top", None, [(0.3, 0.30), (1.6, 0.44), (1.6, 0.50), (0.3, 0.36)])
    c.decal("top", "black", [(0.66, -0.1), (0.66, 0.27), (1.34, 0.37), (1.34, -0.1)])
    for s in (0.76, 0.90, 1.04, 1.18):
        c.decal("top", "trim", [(s, -0.1), (s, 0.25 + (s - 0.66) * 0.13), (s + 0.065, 0.26 + (s - 0.66) * 0.13),
                                (s + 0.065, -0.1)])
    for w in (0.47,):
        c.decal("top", "trim", disc(0.52, w, 0.032))
    # face: mesh grilles, cross bar, cobra
    upper = [(-0.1, 0.475), (0.40, 0.48), (0.48, 0.575), (0.44, 0.69), (-0.1, 0.705)]
    lower = [(-0.1, 0.235), (0.56, 0.24), (0.52, 0.43), (-0.1, 0.44)]
    for shape in (upper, lower):
        c.decal("front", "black", shape)
        c.honeycomb("front", shape, 0.036)
    c.decal("front", "silver", [(-0.1, 0.54), (0.022, 0.555), (0.016, 0.595), (0.055, 0.625), (0.03, 0.665),
                                (-0.1, 0.66)])
    c.decal("front", None, rect(-0.1, 0.53, 0.33, 0.352))
    # side scoops with the blade-shaped turn and fog lamp
    scoop = [(0.62, 0.25), (0.84, 0.26), (0.90, 0.52), (0.76, 0.53), (0.64, 0.42)]
    c.decal("front", "black", scoop)
    c.honeycomb("front", [(0.66, 0.27), (0.82, 0.28), (0.84, 0.40), (0.68, 0.39)], 0.036)
    c.lamp_unit("front", [(0.62, 0.425), (0.88, 0.45), (0.885, 0.525), (0.66, 0.495)], rim=0.009, edge="trim")
    c.decal("front", "lens", [(0.665, 0.450), (0.79, 0.462), (0.79, 0.494), (0.665, 0.480)], noline=True)
    c.decal("front", "amber", [(0.795, 0.463), (0.865, 0.470), (0.865, 0.503), (0.795, 0.495)], noline=True)
    # headlamps: three slanted light guides inboard, projector outboard, amber marker on top
    c.lamp_unit("front", [(0.465, 0.640), (0.53, 0.610), (0.72, 0.618), (0.86, 0.655), (0.91, 0.758),
                          (0.82, 0.770), (0.66, 0.730), (0.54, 0.698)], rim=0.010)
    for k in range(3):
        w = 0.535 + k * 0.058
        c.stroke("front", "drl", [(w, 0.634), (w + 0.050, 0.704 + k * 0.006)], 0.020)
    c.decal("front", "silver", disc(0.775, 0.688, 0.050, 0.046), noline=False)
    c.decal("front", "black", disc(0.775, 0.688, 0.036, 0.033), noline=True)
    c.decal("front", "lamp", disc(0.775, 0.688, 0.024, 0.022), noline=True)
    c.stroke("front", "amber", [(0.805, 0.748), (0.875, 0.740)], 0.016)
    c.splitter(0.175)
    # tail: gloss panel, three bent red bars each side, diffuser, side reflectors, four pipes
    c.decal("rear", "black", [(-0.1, 0.725), (0.80, 0.735), (0.83, 0.945), (-0.1, 0.95)])
    c.lamp_unit("rear", [(0.43, 0.742), (0.82, 0.740), (0.875, 0.80), (0.855, 0.938), (0.46, 0.945),
                         (0.425, 0.85)], rim=0.011, edge="housing")
    for k in range(3):
        w = 0.475 + k * 0.115
        bar = [(w + 0.028, 0.922), (w + 0.064, 0.884), (w + 0.056, 0.836), (w + 0.016, 0.762)]
        c.stroke("rear", "red", bar, 0.050)
        c.stroke("rear", "glow", [(w + 0.034, 0.908), (w + 0.060, 0.878), (w + 0.052, 0.838), (w + 0.024, 0.784)], 0.015)
    c.decal("rear", "silver", [(-0.1, 0.80), (0.025, 0.805), (0.015, 0.84), (0.06, 0.87), (0.03, 0.905),
                               (-0.1, 0.90)])
    c.decal("rear", "black", [(-0.1, 0.38), (0.68, 0.39), (0.76, 0.56), (-0.1, 0.56)])
    c.decal("rear", None, [(-0.1, 0.60), (0.30, 0.61), (0.36, 0.71), (-0.1, 0.71)])
    c.decal("rear", "red", [(0.70, 0.58), (0.83, 0.595), (0.83, 0.625), (0.70, 0.61)])
    for w in (0.12, 0.27):
        c.stroke("rear", "trim", [(w, 0.39), (w, 0.50)], 0.028, noline=False)
    c.pipes((0.42, 0.555), 0.455, 0.062)
    # wing on two uprights with end plates
    for sign in (1, -1):
        side_prism(c.mesh, [(4.38, 1.03), (4.56, 1.03), (4.70, 1.235), (4.60, 1.235)], sign * 0.50, sign * 0.535, "trim")
        side_prism(c.mesh, [(4.46, 1.20), (4.80, 1.17), (4.82, 1.30), (4.60, 1.30)], sign * 0.845, sign * 0.87, "black")
    side_prism(c.mesh, [(4.50, 1.232), (4.62, 1.225), (4.81, 1.262), (4.81, 1.285), (4.58, 1.262)], -0.85, 0.85, "trim")
    c.mirrors(2.07, 0.985, 1.035, size=(0.085, 0.115, 0.06))
    c.wheels(spokes=5, twin=0.22, width=0.042)
    return c


def db12():
    """Sizes: 4725 x 1980 x 1295, wheelbase 2805, overhangs 925/995, tracks 1665/1645, 21in wheels."""
    c = Car(
        length=4.725, front_axle=0.925, wheelbase=2.805, tyre_f=(0.362, 0.275), tyre_r=(0.362, 0.315),
        top=[(0, 0.655), (0.1, 0.718), (0.5, 0.795), (1.2, 0.88), (1.95, 0.935), (2.9, 0.89), (3.9, 0.975),
             (4.3, 0.99), (4.6, 1.02), (4.68, 1.012), (4.725, 0.93)],
        fender=[(0, 0.60), (0.35, 0.79), (0.925, 0.90), (1.8, 0.855), (2.6, 0.84), (3.73, 1.005), (4.3, 0.985),
                (4.725, 0.92)],
        under=[(0, 0.215), (0.4, 0.135), (3.9, 0.145), (4.4, 0.24), (4.725, 0.30)],
        half=[(0, 0.75), (0.12, 0.865), (0.45, 0.95), (0.925, 0.985), (1.8, 0.925), (2.6, 0.905), (3.73, 0.99),
              (4.35, 0.945), (4.725, 0.82)],
        roof=[(1.95, 0.93), (2.35, 1.14), (2.72, 1.268), (3.02, 1.295), (3.32, 1.27), (3.75, 1.16), (4.22, 1.0)],
        roof_half=[(1.95, 0.57), (2.5, 0.53), (3.1, 0.52), (3.7, 0.48), (4.22, 0.50)],
        base_half=[(1.95, 0.63), (2.4, 0.77), (3.1, 0.79), (3.7, 0.70), (4.22, 0.56)],
        cabin=(1.95, 4.2), screen_end=2.68, rear_glass=3.32, nose=0.28, tail=0.14)
    c.windows([(2.27, 0.935), (2.52, 1.12), (2.85, 1.228), (3.2, 1.235), (3.5, 1.175), (3.80, 1.04),
               (3.58, 1.0), (2.95, 0.93)])
    # frameless door, flush handle, the fender strake with its bright blade, lower body crease
    c.decal("side", None, [(2.12, 0.30), (2.24, 0.60), (2.16, 0.885), (3.38, 0.915), (3.42, 0.60), (3.28, 0.30)])
    c.decal("side", "trim", rect(3.08, 3.27, 0.82, 0.842))
    c.decal("side", "black", [(1.40, 0.55), (1.60, 0.56), (1.86, 0.80), (1.50, 0.77)])
    c.stroke("side", "lens", [(1.42, 0.66), (1.72, 0.69), (2.05, 0.705)], 0.022)
    c.decal("side", None, [(1.45, 0.36), (2.2, 0.42), (3.2, 0.55), (3.45, 0.70), (3.1, 0.58), (1.7, 0.43)])
    c.skirt(0.20, 0.24)
    # clamshell hood, its two dark slots
    c.decal("top", None, [(0.2, -0.1), (0.24, 0.45), (0.95, 0.70), (1.95, 0.68), (1.95, -0.1)])
    c.decal("top", None, [(0.3, -0.1), (0.3, 0.17), (1.93, 0.34), (1.93, -0.1)])
    c.decal("top", "black", [(1.22, 0.235), (1.62, 0.285), (1.62, 0.35), (1.22, 0.275)])
    # headlamps: teardrops running back along the wings, blade light, three LED blocks, projector
    lamp = [(0.10, 0.57), (0.11, 0.76), (0.24, 0.85), (0.52, 0.875), (0.95, 0.835), (0.70, 0.73), (0.38, 0.62)]
    on_top = dict(n=0.12, hmin=0.5)
    c.lamp_unit("top", lamp, rim=0.022, **on_top)
    c.stroke("top", "drl", [(0.45, 0.665), (0.50, 0.76), (0.54, 0.868)], 0.034, **on_top)
    c.stroke("top", "drl", [(0.14, 0.61), (0.135, 0.73), (0.23, 0.822), (0.40, 0.852)], 0.020, **on_top)
    for s, w in ((0.60, 0.772), (0.69, 0.792), (0.78, 0.810)):
        c.decal("top", "lamp", rect(s, s + 0.055, w - 0.026, w + 0.024), noline=True, **on_top)
    c.decal("top", "lens", disc(0.29, 0.715, 0.055, 0.048), noline=True, **on_top)
    c.decal("top", "black", disc(0.29, 0.715, 0.036, 0.031), noline=True, **on_top)
    c.decal("top", "lamp", disc(0.29, 0.715, 0.022, 0.019), noline=True, **on_top)
    # face: the big grille, its vanes, outer slots, wings badge, two-level lip
    grille = [(-0.1, 0.630), (0.45, 0.630), (0.60, 0.605), (0.71, 0.535), (0.738, 0.460), (0.705, 0.375),
              (0.60, 0.285), (0.45, 0.240), (-0.1, 0.230)]
    c.decal("front", "black", grille)
    c.stroke("front", "silver", [(0.0, 0.630)] + grille[1:-1] + [(0.0, 0.230)], 0.018)
    for h, w in ((0.29, 0.585), (0.355, 0.67), (0.42, 0.71), (0.485, 0.715), (0.55, 0.675)):
        c.stroke("front", "disc", [(-0.05, h), (w, h)], 0.016)
    for w in (0.14, 0.30, 0.46, 0.60):
        c.stroke("front", "trim", [(w, 0.26), (w, 0.59)], 0.012)
    c.decal("front", "trim", rect(-0.1, 0.09, 0.222, 0.292))  # radar block on the lower lip of the grille
    side = [(0.60, 0.225), (0.86, 0.255), (0.90, 0.47), (0.82, 0.50), (0.76, 0.34)]
    c.decal("front", "black", side)  # side intakes hooking under the grille corners
    c.honeycomb("front", side, 0.032, mat="trim")
    c.decal("front", "silver", [(-0.1, 0.685), (0.045, 0.685), (0.135, 0.712), (0.04, 0.718), (-0.1, 0.718)])
    c.decal("front", "green", rect(-0.1, 0.03, 0.69, 0.714), noline=True)
    c.decal("front", None, [(-0.1, 0.19), (0.62, 0.20), (0.80, 0.24), (0.62, 0.17), (-0.1, 0.165)])
    c.splitter(0.13, thick=0.04)
    # tail: slim C-shaped lamps, ducktail lip, badge, black diffuser with two oval pipes
    path = [(0.46, 0.955), (0.72, 0.965), (0.87, 0.945), (0.89, 0.895), (0.78, 0.866), (0.22, 0.868)]
    c.stroke("rear", "black", path, 0.062, noline=False)
    c.stroke("rear", "red", path, 0.022)
    c.stroke("rear", "glow", [(0.56, 0.958), (0.80, 0.955), (0.86, 0.925)], 0.010)
    c.decal("rear", "silver", [(-0.1, 0.90), (0.05, 0.90), (0.15, 0.93), (-0.1, 0.928)])
    c.decal("rear", "green", rect(-0.1, 0.028, 0.904, 0.924), noline=True)
    c.decal("rear", None, [(-0.1, 0.64), (0.55, 0.66), (0.70, 0.79), (-0.1, 0.775)])
    c.decal("rear", "black", [(-0.1, 0.30), (0.70, 0.32), (0.82, 0.60), (0.55, 0.645), (-0.1, 0.645)])
    c.decal("rear", None, rect(-0.1, 0.25, 0.525, 0.625))
    c.decal("rear", "red", [(0.56, 0.60), (0.70, 0.605), (0.69, 0.63), (0.56, 0.625)])
    for w in (0.12, 0.30):
        c.stroke("rear", "trim", [(w, 0.33), (w, 0.45)], 0.028)
    side_prism(c.mesh, [(4.49, 1.0), (4.68, 1.005), (4.725, 1.045), (4.65, 1.045)], -0.66, 0.66, "paint")
    for sign in (1, -1):  # one big oval pipe a side
        oval(c.mesh, 4.52, 4.731, sign * 0.53, 0.41, 0.112, 0.068, "silver")
        oval(c.mesh, 4.71, 4.734, sign * 0.53, 0.41, 0.088, 0.048, "black")
    c.mirrors(2.38, 0.99, 0.985, size=(0.09, 0.115, 0.052), mat="trim")
    c.wheels(spokes=7, twin=0.17, width=0.028, rim=0.79)
    return c


def mr2():
    c = Car(
        length=4.17, front_axle=0.90, wheelbase=2.40, tyre_f=(0.298, 0.21), tyre_r=(0.305, 0.235),
        top=[(0, 0.49), (0.08, 0.555), (0.5, 0.665), (1.0, 0.755), (1.45, 0.825), (2.3, 0.83), (3.0, 0.90),
             (3.3, 0.915), (3.9, 0.925), (4.1, 0.93), (4.17, 0.87)],
        fender=[(0, 0.48), (0.3, 0.63), (0.9, 0.745), (1.6, 0.79), (2.6, 0.84), (3.3, 0.915), (3.9, 0.93),
                (4.17, 0.875)],
        under=[(0, 0.23), (0.3, 0.165), (3.55, 0.17), (3.9, 0.24), (4.17, 0.31)],
        half=[(0, 0.68), (0.12, 0.775), (0.4, 0.835), (0.9, 0.848), (1.9, 0.83), (3.3, 0.848), (3.9, 0.835),
              (4.17, 0.77)],
        roof=[(1.40, 0.82), (1.80, 1.035), (2.20, 1.205), (2.50, 1.24), (2.85, 1.225), (3.0, 1.17),
              (3.14, 0.98), (3.24, 0.90)],
        roof_half=[(1.40, 0.56), (2.0, 0.52), (2.6, 0.53), (3.0, 0.54), (3.24, 0.60)],
        base_half=[(1.40, 0.60), (1.85, 0.70), (2.6, 0.72), (3.0, 0.70), (3.24, 0.66)],
        cabin=(1.40, 3.23), screen_end=2.23, rear_glass=2.99)
    c.windows([(1.72, 0.87), (2.02, 1.07), (2.32, 1.17), (2.68, 1.18), (2.86, 1.12), (2.90, 0.90)],
              pillars=[rect(2.62, 2.72, 0.8, 1.3)])
    c.decal("top", None, rect(2.32, 2.78, 0.05, 0.44), on=("cabin",), umax=0.95)  # T-tops
    # door, side intake, black sill and rub strip
    c.decal("side", None, [(1.62, 0.28), (1.72, 0.60), (1.66, 0.835), (2.86, 0.865), (2.84, 0.55), (2.72, 0.28)])
    c.decal("side", "trim", rect(2.55, 2.74, 0.73, 0.76))
    c.decal("side", "black", [(2.90, 0.52), (3.00, 0.54), (3.02, 0.80), (2.90, 0.76)], n=0.3)
    c.decal("side", None, [(2.86, 0.46), (3.06, 0.47), (3.14, 0.86), (2.86, 0.83)])
    c.decal("side", "black", rect(0.16, 4.05, 0.385, 0.425), n=0.2)
    c.skirt(0.23, 0.25)
    # hood, raised pop-up lamps, engine lid with slats
    c.decal("top", None, [(0.30, -0.1), (0.32, 0.50), (1.36, 0.60), (1.36, -0.1)])
    for sign in (1, -1):
        w0, w1 = sign * 0.34, sign * 0.66
        side_prism(c.mesh, [(0.40, 0.55), (0.66, 0.64), (0.68, 0.76), (0.43, 0.745)], w0, w1, "paint")
        side_prism(c.mesh, [(0.385, 0.595), (0.41, 0.595), (0.440, 0.722), (0.415, 0.722)],
                   sign * 0.355, sign * 0.645, "black")
        side_prism(c.mesh, [(0.378, 0.612), (0.392, 0.612), (0.413, 0.700), (0.399, 0.700)],
                   sign * 0.385, sign * 0.615, "lamp")
        side_prism(c.mesh, [(0.374, 0.650), (0.384, 0.650), (0.394, 0.690), (0.384, 0.690)],
                   sign * 0.41, sign * 0.49, "drl")
    c.decal("top", None, rect(3.32, 3.98, -0.1, 0.56))
    for s in (3.42, 3.52, 3.62, 3.72):
        c.decal("top", "black", rect(s, s + 0.05, 0.04, 0.40))
    # face: slatted centre grille with its body-colour bar, square fog lamps, long indicators, emblem
    centre = [(-0.1, 0.232), (0.40, 0.238), (0.42, 0.338), (-0.1, 0.342)]
    c.decal("front", "black", centre)
    for w in (0.07, 0.20, 0.33):
        c.stroke("front", "housing", [(w, 0.242), (w, 0.335)], 0.016)
    c.stroke("front", "paint", [(-0.05, 0.287), (0.40, 0.287)], 0.024, noline=False)
    c.lamp_unit("front", [(0.455, 0.232), (0.685, 0.244), (0.705, 0.342), (0.462, 0.334)], rim=0.010, edge="trim")
    c.decal("front", "lens", [(0.485, 0.256), (0.660, 0.264), (0.670, 0.318), (0.490, 0.312)], noline=True)
    c.decal("front", "lamp", disc(0.565, 0.287, 0.030, 0.022), noline=True)
    c.decal("front", "amber", [(0.415, 0.392), (0.665, 0.402), (0.668, 0.458), (0.425, 0.447)])
    c.stroke("front", "lamp", [(0.45, 0.424), (0.64, 0.431)], 0.010)
    c.decal("front", "lens", [(0.675, 0.402), (0.735, 0.406), (0.735, 0.458), (0.678, 0.458)])
    ring = [(0.048 * np.cos(t), 0.515 + 0.030 * np.sin(t)) for t in np.linspace(-np.pi / 2, np.pi / 2, 12)]
    c.stroke("front", "lens", ring, 0.011)
    c.stroke("front", "lens", [(0.0, 0.545), (0.0, 0.49)], 0.010)
    c.splitter(0.185, thick=0.03)
    # tail: segmented clusters (amber, red, white reversing), mesh centre garnish with the model badge
    c.decal("rear", "black", [(-0.1, 0.632), (0.76, 0.638), (0.77, 0.825), (-0.1, 0.825)])
    c.lamp_unit("rear", [(0.355, 0.652), (0.745, 0.660), (0.755, 0.805), (0.355, 0.808)], rim=0.010,
                fill="taildark", edge="trim")
    c.decal("rear", "amber", [(0.655, 0.668), (0.738, 0.670), (0.745, 0.794), (0.655, 0.795)])
    c.decal("rear", "red", rect(0.375, 0.455, 0.672, 0.790))
    c.decal("rear", "lens", rect(0.470, 0.535, 0.672, 0.790))
    c.decal("rear", "red", rect(0.550, 0.635, 0.672, 0.790))
    for h in (0.705, 0.755):
        c.stroke("rear", "glow", [(0.385, h), (0.445, h)], 0.009)
        c.stroke("rear", "glow", [(0.56, h), (0.625, h)], 0.009)
    c.honeycomb("rear", rect(0.0, 0.34, 0.655, 0.805), 0.028)
    for h in (0.700, 0.762):
        c.stroke("rear", "trim", [(-0.02, h), (0.335, h)], 0.018)
    c.decal("rear", "red", rect(-0.1, 0.095, 0.712, 0.750))
    for w in (0.022, 0.055):
        c.stroke("rear", "drl", [(w, 0.720), (w, 0.742)], 0.012)
    ring = [(0.045 * np.cos(t), 0.853 + 0.020 * np.sin(t)) for t in np.linspace(-np.pi / 2, np.pi / 2, 12)]
    c.stroke("rear", "lens", ring, 0.010)
    c.decal("rear", None, rect(-0.1, 0.19, 0.46, 0.58))
    c.decal("rear", "black", [(-0.1, 0.31), (0.66, 0.32), (0.70, 0.43), (-0.1, 0.43)])
    c.pipes((0.45,), 0.335, 0.05)
    for sign in (1, -1):
        side_prism(c.mesh, [(3.86, 0.91), (4.12, 0.92), (4.15, 1.06), (4.00, 1.06)], sign * 0.66, sign * 0.76, "paint")
    side_prism(c.mesh, [(3.88, 1.035), (4.00, 1.03), (4.17, 1.06), (4.17, 1.085), (3.96, 1.085)], -0.77, 0.77, "paint")
    c.mirrors(1.80, 0.87, 0.915, size=(0.08, 0.11, 0.055), stalk_w=0.66)
    c.wheels(spokes=5, width=0.062, rim=0.70)
    return c


def m4():
    """G82 coupe, 2021-23. 4794 x 1887 x 1393, wheelbase 2857, front overhang 866, tracks 1617/1605, 19/20in."""
    c = Car(
        length=4.794, front_axle=0.866, wheelbase=2.857, tyre_f=(0.337, 0.275), tyre_r=(0.341, 0.285),
        top=[(0, 0.74), (0.07, 0.792), (0.45, 0.868), (1.0, 0.945), (1.6, 0.99), (2.5, 0.955), (3.8, 1.075),
             (4.1, 1.115), (4.62, 1.135), (4.74, 1.12), (4.794, 1.01)],
        fender=[(0, 0.71), (0.3, 0.825), (0.87, 0.905), (1.7, 0.945), (2.8, 0.95), (3.72, 1.055), (4.35, 1.095),
                (4.794, 1.02)],
        under=[(0, 0.21), (0.3, 0.145), (3.95, 0.155), (4.4, 0.23), (4.794, 0.29)],
        half=[(0, 0.775), (0.12, 0.865), (0.4, 0.925), (0.87, 0.944), (1.9, 0.912), (2.9, 0.918), (3.72, 0.944),
              (4.4, 0.92), (4.794, 0.83)],
        roof=[(1.58, 0.985), (1.95, 1.19), (2.35, 1.34), (2.70, 1.393), (3.05, 1.375), (3.45, 1.305),
              (3.75, 1.225), (4.10, 1.11)],
        roof_half=[(1.58, 0.62), (2.3, 0.59), (2.9, 0.58), (3.5, 0.53), (4.1, 0.58)],
        base_half=[(1.58, 0.68), (2.0, 0.80), (3.0, 0.81), (3.6, 0.75), (4.1, 0.65)],
        cabin=(1.58, 4.09), screen_end=2.36, rear_glass=3.22, nose=0.24, tail=0.12)
    # side glass: long, rising, with the Hofmeister kink
    c.windows([(1.86, 0.99), (2.18, 1.19), (2.50, 1.31), (2.90, 1.33), (3.30, 1.275), (3.68, 1.165),
               (3.56, 1.135), (3.52, 1.05), (2.9, 0.995)], pillars=[rect(2.90, 2.98, 0.9, 1.45)])
    c.decal("top", "trim", [(2.37, -0.1), (2.37, 0.55), (3.20, 0.52), (3.20, -0.1)], on=("cabin",), umax=0.95)
    for w in (0.16,):  # the two channels in the carbon roof
        c.decal("top", "black", rect(2.45, 3.12, w, w + 0.045), on=("cabin",), umax=0.95)
    c.decal("side", None, [(1.76, 0.31), (1.88, 0.62), (1.80, 0.945), (3.22, 0.975), (3.28, 0.62), (3.10, 0.31)])
    c.stroke("side", "trim", [(2.90, 0.885), (3.12, 0.892)], 0.035, noline=False)
    # M gill behind the front wheel
    c.decal("side", "black", [(1.30, 0.50), (1.44, 0.56), (1.58, 0.74), (1.44, 0.84), (1.34, 0.82), (1.46, 0.72)])
    c.stroke("side", "lens", [(1.38, 0.55), (1.50, 0.73), (1.39, 0.81)], 0.016)
    c.decal("side", None, [(1.45, 0.34), (3.20, 0.36), (3.42, 0.52), (3.05, 0.45), (1.65, 0.44)])
    c.skirt(0.23, 0.27)
    # hood: shut line, power dome, creases
    c.decal("top", None, [(0.12, -0.1), (0.13, 0.62), (0.65, 0.70), (1.55, 0.73), (1.55, -0.1)])
    c.decal("top", None, [(0.12, -0.1), (0.12, 0.30), (1.54, 0.50), (1.54, -0.1)])
    c.decal("top", None, [(0.20, -0.1), (0.20, 0.10), (1.53, 0.24), (1.53, -0.1)])
    # the tall kidneys: nearly half a metre high, inner edges straight, outer edges folding in low down
    kidney = [(0.024, 0.700), (0.065, 0.718), (0.265, 0.708), (0.335, 0.655), (0.350, 0.515), (0.300, 0.325),
              (0.215, 0.200), (0.080, 0.182), (0.024, 0.235)]
    surround = [(0.006, 0.712), (0.060, 0.738), (0.275, 0.727), (0.358, 0.664), (0.374, 0.515), (0.320, 0.315),
                (0.228, 0.180), (0.072, 0.162), (0.006, 0.228)]
    c.decal("front", "silver", surround, smax=0.6)
    c.decal("front", "black", kidney, smax=0.6)
    for h in (0.255, 0.325, 0.395, 0.465, 0.535, 0.605, 0.665):
        hi = 0.24 if h < 0.27 else 0.29 if h < 0.34 else 0.325
        c.stroke("front", "disc", [(0.045, h), (hi, h)], 0.022, smax=0.6)
    c.decal("front", "silver", disc(0.0, 0.762, 0.046), smax=0.6, n=0.05)
    c.decal("front", "blue", [(0.0, 0.762), (0.036, 0.762), (0.027, 0.785), (0.0, 0.798)], smax=0.6, n=0.05,
            noline=True)
    # slim headlamps with the two hooked light guides and blue laser accents
    lamp = [(0.425, 0.628), (0.50, 0.688), (0.68, 0.735), (0.875, 0.772), (0.895, 0.728), (0.80, 0.652),
            (0.65, 0.612), (0.50, 0.605)]
    c.lamp_unit("front", lamp, rim=0.014)
    for x in (0.0, 0.175):
        c.stroke("front", "drl", [(0.475 + x, 0.655 + x * 0.22), (0.515 + x, 0.632 + x * 0.20),
                                  (0.600 + x, 0.636 + x * 0.22), (0.640 + x, 0.688 + x * 0.28)], 0.019)
        c.stroke("front", "blue", [(0.565 + x, 0.660 + x * 0.22), (0.598 + x, 0.690 + x * 0.26)], 0.014)
        c.decal("front", "lamp", disc(0.535 + x, 0.662 + x * 0.22, 0.020, 0.017), noline=True)
    # lower intakes with honeycomb, outer blades
    intake = [(0.375, 0.445), (0.66, 0.445), (0.745, 0.405), (0.64, 0.195), (0.265, 0.182), (0.335, 0.300)]
    c.decal("front", "black", intake)
    c.honeycomb("front", intake, 0.033, mat="trim")
    c.decal("front", "black", [(0.815, 0.215), (0.895, 0.245), (0.895, 0.47), (0.845, 0.52)])
    c.decal("front", None, [(0.70, 0.47), (0.86, 0.56), (0.80, 0.30), (0.70, 0.19)])
    c.splitter(0.115, thick=0.04)
    # tail (2021-23): hooked lamps, dark red with bright L-shaped guides
    lamp = [(0.355, 0.915), (0.60, 0.900), (0.72, 0.862), (0.865, 0.868), (0.905, 0.935), (0.885, 1.005),
            (0.78, 1.015), (0.645, 0.962), (0.375, 0.958)]
    c.lamp_unit("rear", lamp, rim=0.012, fill="taildark", edge="black")
    c.stroke("rear", "red", [(0.385, 0.932), (0.62, 0.925), (0.735, 0.888), (0.85, 0.892), (0.878, 0.94)], 0.030)
    c.stroke("rear", "glow", [(0.40, 0.933), (0.62, 0.926), (0.735, 0.889), (0.845, 0.893)], 0.010)
    c.stroke("rear", "drl", [(0.70, 0.962), (0.79, 0.988), (0.865, 0.980)], 0.014)
    c.decal("rear", "silver", disc(0.0, 1.0, 0.048))
    c.decal("rear", "blue", [(0.0, 1.0), (0.037, 1.0), (0.028, 1.024), (0.0, 1.037)], noline=True)
    c.decal("rear", None, [(-0.1, 0.72), (0.29, 0.72), (0.33, 0.885), (-0.1, 0.885)])
    c.decal("rear", None, rect(-0.1, 0.245, 0.745, 0.855))
    c.decal("rear", None, [(-0.1, 0.62), (0.72, 0.64), (0.86, 0.80), (0.80, 0.56), (-0.1, 0.55)])
    c.decal("rear", "red", [(0.775, 0.43), (0.815, 0.45), (0.825, 0.62), (0.785, 0.60)])
    c.decal("rear", "black", [(-0.1, 0.24), (0.70, 0.255), (0.775, 0.50), (0.62, 0.52), (-0.1, 0.52)])
    for w in (0.13, 0.29):
        c.stroke("rear", "disc", [(w, 0.27), (w, 0.44)], 0.028, noline=False)
    c.pipes((0.425, 0.565), 0.375, 0.058)
    side_prism(c.mesh, [(4.53, 1.12), (4.745, 1.105), (4.794, 1.165), (4.74, 1.165)], -0.69, 0.69, "black")
    side_prism(c.mesh, [(3.42, 1.27), (3.55, 1.23), (3.63, 1.32), (3.56, 1.325)], -0.018, 0.018, "black")  # fin
    c.mirrors(1.95, 0.985, 1.055, size=(0.085, 0.12, 0.055), mat="trim")
    c.wheels(spokes=7, twin=0.20, width=0.026, rim=0.76)
    return c


CARS = {
    "gt500": (gt500, "shelby-gt500-turnaround.png"),
    "db12": (db12, "aston-martin-db12-turnaround.png"),
    "mr2": (mr2, "toyota-mr2-sw20-turnaround.png"),
    "m4": (m4, "bmw-g82-m4-turnaround.png"),
}

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    for key in sys.argv[1:] or CARS:
        build, name = CARS[key]
        sheet(build(), os.path.join(here, name))
        print("wrote", name)
