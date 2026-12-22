"""The four cars. Sizes and shapes are from memory of each car, drawn by eye: not traced from blueprints.

    uv run --no-project --with pillow --with numpy python cars.py              all four sheets
    uv run --no-project --with pillow --with numpy python cars.py gt500 db12   just those

(The system Pillow 9.5 on this PC segfaults on text labels, hence the isolated environment.)
"""
import os
import sys

import numpy as np

from engine import Mesh, curve, ellipsoid, loft, prism, sheet, side_prism, top_prism, tube


class Car:
    """spec: dimensions and the profile curves; add_* put details on it."""

    def __init__(self, length, front_axle, wheelbase, tyre_f, tyre_r, top, fender, under, half,
                 roof, roof_half, base_half, cabin, screen_end, rear_glass):
        self.length = length
        self.axles = (front_axle, front_axle + wheelbase)
        self.tyres = (tyre_f, tyre_r)  # (radius, width)
        self.top, self.fender, self.under, self.half = map(curve, (top, fender, under, half))
        self.roof, self.roof_half, self.base_half = map(curve, (roof, roof_half, base_half))
        self.cabin, self.screen_end, self.rear_glass = cabin, screen_end, rear_glass
        self.mesh, self.decals = Mesh(), []
        self.make_body()
        self.make_cabin()
        self.make_arches()

    # ----- shell -----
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
            middle = tuple(np.mean(ring, axis=0))
            self.mesh.add(ring + [middle], [[i, (i + 1) % n, n] for i in range(n)], "paint", "body", crease=33)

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
                tube(self.mesh, (L - 0.18, sign * w, h), (L + 0.035, sign * w, h), radius, "silver")
                tube(self.mesh, (L + 0.01, sign * w, h), (L + 0.038, sign * w, h), radius * 0.72, "black")

    def splitter(self, depth, h, thick=0.035, mat="black", reach=0.55):
        half = [(s, self.half(s + 0.05) * 0.985) for s in (0.0, 0.05, 0.14, 0.3, reach)]
        out = [(s - depth, w) for s, w in half]
        top_prism(self.mesh, [(s, -w) for s, w in out[::-1]] + out, h, h + thick, mat)

    def skirt(self, h0, h1, mat="black"):
        a = self.axles[0] + self.tyres[0][0] + 0.09
        b = self.axles[1] - self.tyres[1][0] - 0.09
        self.decal("side", mat, [(a, 0), (b, 0), (b, h1), (a, h0)], n=0.2)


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
    # face
    c.decal("front", "black", [(-0.1, 0.475), (0.40, 0.48), (0.50, 0.57), (0.45, 0.685), (-0.1, 0.70)])
    c.decal("front", "trim", [(-0.1, 0.53), (0.04, 0.55), (0.025, 0.59), (0.085, 0.625), (0.045, 0.66), (-0.1, 0.645)])
    c.decal("front", "black", [(-0.1, 0.235), (0.56, 0.24), (0.52, 0.43), (-0.1, 0.44)])
    c.decal("front", None, rect(-0.1, 0.53, 0.33, 0.352))
    c.decal("front", "black", [(0.62, 0.25), (0.84, 0.26), (0.90, 0.50), (0.76, 0.50), (0.64, 0.42)])
    c.decal("front", "amber", [(0.66, 0.455), (0.85, 0.47), (0.86, 0.515), (0.68, 0.50)])
    c.decal("front", "black", [(0.50, 0.625), (0.82, 0.62), (0.90, 0.74), (0.55, 0.73)])
    c.decal("front", "lamp", disc(0.79, 0.68, 0.055, 0.045))
    for k in range(3):
        w = 0.55 + k * 0.062
        c.decal("front", "lens", [(w, 0.64), (w + 0.028, 0.64), (w + 0.062, 0.715), (w + 0.034, 0.715)])
    c.splitter(0.07, 0.175)
    # tail: black panel, three slanted bars each side, diffuser, four pipes
    c.decal("rear", "black", [(-0.1, 0.725), (0.80, 0.735), (0.83, 0.945), (-0.1, 0.95)])
    for k in range(3):
        w = 0.50 + k * 0.095
        c.decal("rear", "amber", [(w, 0.755), (w + 0.05, 0.755), (w + 0.075, 0.92), (w + 0.025, 0.92)])
    c.decal("rear", "trim", [(-0.1, 0.79), (0.075, 0.83), (0.05, 0.90), (-0.1, 0.88)])
    c.decal("rear", "black", [(-0.1, 0.38), (0.68, 0.39), (0.76, 0.56), (-0.1, 0.56)])
    c.decal("rear", None, [(-0.1, 0.60), (0.36, 0.61), (0.44, 0.70), (-0.1, 0.70)])
    c.decal("rear", "lens", rect(-0.1, 0.15, 0.44, 0.49))
    c.pipes((0.42, 0.555), 0.455, 0.062)
    # wing on two uprights with end plates
    for sign in (1, -1):
        side_prism(c.mesh, [(4.38, 1.03), (4.56, 1.03), (4.70, 1.235), (4.60, 1.235)], sign * 0.50, sign * 0.535, "trim")
        side_prism(c.mesh, [(4.52, 1.20), (4.86, 1.17), (4.88, 1.30), (4.66, 1.30)], sign * 0.845, sign * 0.87, "black")
    side_prism(c.mesh, [(4.54, 1.232), (4.66, 1.225), (4.85, 1.262), (4.85, 1.285), (4.62, 1.262)], -0.85, 0.85, "trim")
    c.mirrors(2.07, 0.985, 1.035, size=(0.085, 0.115, 0.06))
    c.wheels(spokes=5, twin=0.22, width=0.042)
    return c


def db12():
    c = Car(
        length=4.725, front_axle=0.94, wheelbase=2.805, tyre_f=(0.352, 0.28), tyre_r=(0.36, 0.32),
        top=[(0, 0.60), (0.08, 0.675), (0.45, 0.775), (1.2, 0.875), (2.1, 0.91), (3.0, 0.885), (3.9, 0.975),
             (4.35, 0.985), (4.62, 1.015), (4.68, 1.01), (4.725, 0.92)],
        fender=[(0, 0.575), (0.35, 0.755), (0.94, 0.885), (1.8, 0.84), (2.7, 0.835), (3.75, 0.995), (4.3, 0.975),
                (4.725, 0.91)],
        under=[(0, 0.215), (0.4, 0.14), (3.9, 0.155), (4.4, 0.27), (4.725, 0.37)],
        half=[(0, 0.74), (0.12, 0.85), (0.45, 0.945), (0.94, 0.985), (2.0, 0.915), (2.8, 0.92), (3.75, 0.99),
              (4.4, 0.93), (4.725, 0.815)],
        roof=[(2.02, 0.945), (2.4, 1.135), (2.8, 1.268), (3.12, 1.295), (3.4, 1.268), (3.8, 1.14), (4.28, 0.985)],
        roof_half=[(2.02, 0.57), (2.6, 0.53), (3.2, 0.52), (3.8, 0.49), (4.28, 0.52)],
        base_half=[(2.02, 0.63), (2.45, 0.77), (3.2, 0.79), (3.8, 0.71), (4.28, 0.57)],
        cabin=(2.02, 4.26), screen_end=2.76, rear_glass=3.42)
    c.windows([(2.34, 0.925), (2.60, 1.12), (2.92, 1.228), (3.25, 1.238), (3.55, 1.17), (3.82, 1.055),
               (3.62, 0.99), (3.0, 0.925)])
    c.decal("side", None, [(2.18, 0.30), (2.30, 0.60), (2.22, 0.87), (3.45, 0.90), (3.48, 0.60), (3.35, 0.30)])
    c.decal("side", "trim", rect(3.14, 3.34, 0.805, 0.828))
    c.decal("side", "black", [(1.50, 0.56), (1.74, 0.60), (1.66, 0.76), (1.56, 0.75)])
    c.decal("side", "silver", [(1.56, 0.66), (1.95, 0.695), (1.95, 0.71), (1.56, 0.685)])
    c.decal("side", None, [(1.45, 0.34), (2.2, 0.40), (3.3, 0.52), (3.55, 0.66), (3.2, 0.57), (1.7, 0.42)])
    c.skirt(0.21, 0.235)
    # long clamshell hood with two vents
    c.decal("top", None, [(0.22, -0.1), (0.24, 0.50), (0.9, 0.70), (2.0, 0.68), (2.0, -0.1)])
    c.decal("top", None, [(0.3, -0.1), (0.3, 0.20), (1.98, 0.34), (1.98, -0.1)])
    c.decal("top", "black", [(1.30, 0.34), (1.70, 0.45), (1.72, 0.52), (1.30, 0.44)])
    c.decal("top", "silver", disc(0.2, 0.0, 0.05, 0.05))
    # face: the wide Aston grille with vanes, swept lamps
    grille = [(-0.1, 0.215), (0.40, 0.225), (0.62, 0.40), (0.56, 0.535), (0.34, 0.605), (-0.1, 0.62)]
    c.decal("front", "black", grille)
    for h in (0.29, 0.37, 0.45, 0.53):
        c.decal("front", "disc", rect(-0.1, 0.40 if h < 0.3 else 0.52, h, h + 0.022))
    c.decal("front", "black", [(0.68, 0.23), (0.86, 0.26), (0.86, 0.44), (0.76, 0.40)])
    c.decal("front", "lens", [(0.55, 0.595), (0.70, 0.575), (0.91, 0.66), (0.86, 0.755), (0.70, 0.735)], n=0.12)
    c.decal("front", "lamp", disc(0.70, 0.66, 0.050, 0.038), n=0.12)
    c.decal("front", "lamp", disc(0.81, 0.69, 0.040, 0.032), n=0.12)
    c.decal("front", "amber", [(0.60, 0.605), (0.69, 0.59), (0.87, 0.66), (0.86, 0.675)], n=0.12)
    c.splitter(0.05, 0.165)
    # tail: slim wrap-round lamps, ducktail, two big pipes
    c.decal("rear", "black", [(0.30, 0.80), (0.88, 0.785), (0.92, 0.895), (0.36, 0.875)])
    c.decal("rear", "red", [(0.36, 0.835), (0.86, 0.825), (0.88, 0.870), (0.42, 0.860)])
    c.decal("rear", "amber", [(0.40, 0.808), (0.84, 0.797), (0.84, 0.815), (0.40, 0.822)])
    c.decal("rear", "silver", rect(-0.1, 0.16, 0.845, 0.862))
    c.decal("rear", None, [(-0.1, 0.58), (0.52, 0.60), (0.62, 0.75), (-0.1, 0.74)])
    c.decal("rear", "black", [(-0.1, 0.37), (0.70, 0.385), (0.78, 0.56), (-0.1, 0.55)])
    for w in (0.10, 0.28):
        c.decal("rear", "trim", rect(w, w + 0.03, 0.37, 0.47))
    c.pipes((0.53,), 0.465, 0.085)
    c.mirrors(2.45, 0.975, 0.975, size=(0.09, 0.115, 0.052))
    c.wheels(spokes=10, width=0.034, rim=0.77)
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
        side_prism(c.mesh, [(0.385, 0.60), (0.41, 0.60), (0.438, 0.715), (0.413, 0.715)],
                   sign * 0.37, sign * 0.63, "lens")
        for w in (0.44, 0.56):
            tube(c.mesh, (0.385, sign * w, 0.657), (0.43, sign * w, 0.657), 0.045, "lamp")
    c.decal("top", None, rect(3.32, 3.98, -0.1, 0.56))
    for s in (3.42, 3.52, 3.62, 3.72):
        c.decal("top", "black", rect(s, s + 0.05, 0.04, 0.40))
    # face
    c.decal("front", "black", [(-0.1, 0.235), (0.38, 0.24), (0.34, 0.335), (-0.1, 0.34)])
    c.decal("front", "black", [(0.47, 0.24), (0.68, 0.25), (0.70, 0.33), (0.48, 0.32)])
    c.decal("front", "amber", [(0.42, 0.385), (0.70, 0.395), (0.71, 0.46), (0.43, 0.445)])
    c.decal("front", "lens", [(0.56, 0.39), (0.70, 0.395), (0.71, 0.46), (0.57, 0.45)])
    c.splitter(0.03, 0.185, thick=0.03)
    # tail: the full-width garnish, spoiler on two feet, twin pipes
    c.decal("rear", "black", [(-0.1, 0.63), (0.73, 0.635), (0.75, 0.825), (-0.1, 0.825)])
    c.decal("rear", "red", rect(0.40, 0.56, 0.655, 0.80))
    c.decal("rear", "amber", rect(0.575, 0.71, 0.655, 0.80))
    c.decal("rear", "red", rect(-0.1, 0.36, 0.70, 0.755))
    c.decal("rear", None, rect(-0.1, 0.19, 0.46, 0.58))
    c.decal("rear", "black", [(-0.1, 0.31), (0.66, 0.32), (0.70, 0.43), (-0.1, 0.43)])
    c.pipes((0.45,), 0.335, 0.05)
    for sign in (1, -1):
        side_prism(c.mesh, [(3.86, 0.91), (4.12, 0.92), (4.15, 1.06), (4.00, 1.06)], sign * 0.66, sign * 0.76, "paint")
    side_prism(c.mesh, [(3.90, 1.035), (4.02, 1.03), (4.19, 1.06), (4.19, 1.085), (3.98, 1.085)], -0.77, 0.77, "paint")
    c.mirrors(1.80, 0.87, 0.915, size=(0.08, 0.11, 0.055), stalk_w=0.66)
    c.wheels(spokes=5, width=0.062, rim=0.70)
    return c


def m4():
    c = Car(
        length=4.794, front_axle=0.89, wheelbase=2.857, tyre_f=(0.34, 0.285), tyre_r=(0.35, 0.295),
        top=[(0, 0.77), (0.07, 0.815), (0.45, 0.885), (1.1, 0.955), (1.85, 0.975), (2.6, 0.945), (3.9, 1.055),
             (4.2, 1.10), (4.65, 1.11), (4.75, 1.095), (4.794, 1.0)],
        fender=[(0, 0.735), (0.3, 0.845), (0.89, 0.915), (1.85, 0.935), (2.8, 0.935), (3.75, 1.055), (4.35, 1.085),
                (4.794, 1.02)],
        under=[(0, 0.22), (0.3, 0.155), (3.95, 0.17), (4.4, 0.27), (4.794, 0.37)],
        half=[(0, 0.775), (0.12, 0.865), (0.4, 0.925), (0.89, 0.944), (1.9, 0.915), (2.9, 0.918), (3.75, 0.944),
              (4.4, 0.92), (4.794, 0.825)],
        roof=[(1.78, 1.00), (2.15, 1.20), (2.55, 1.352), (2.90, 1.393), (3.20, 1.38), (3.55, 1.30),
              (3.90, 1.18), (4.22, 1.095)],
        roof_half=[(1.78, 0.62), (2.4, 0.59), (3.1, 0.58), (3.6, 0.54), (4.22, 0.58)],
        base_half=[(1.78, 0.68), (2.2, 0.80), (3.1, 0.81), (3.75, 0.75), (4.22, 0.64)],
        cabin=(1.78, 4.2), screen_end=2.52, rear_glass=3.36)
    # side glass with the Hofmeister kink
    c.windows([(2.06, 0.98), (2.36, 1.21), (2.66, 1.32), (3.05, 1.335), (3.40, 1.275), (3.72, 1.155),
               (3.62, 1.125), (3.60, 1.035), (3.0, 0.98)], pillars=[rect(2.98, 3.06, 0.9, 1.45)])
    c.decal("top", "trim", [(2.53, -0.1), (2.53, 0.54), (3.35, 0.52), (3.35, -0.1)], on=("cabin",), umax=0.95)
    c.decal("top", "black", rect(2.60, 3.28, 0.15, 0.19), on=("cabin",), umax=0.95)
    c.decal("side", None, [(1.93, 0.31), (2.04, 0.62), (1.96, 0.95), (3.36, 0.975), (3.40, 0.62), (3.26, 0.31)])
    c.decal("side", "trim", [(3.02, 0.885), (3.25, 0.895), (3.24, 0.925), (3.03, 0.918)])
    c.decal("side", "black", [(1.44, 0.62), (1.60, 0.66), (1.55, 0.83), (1.45, 0.80)])
    c.decal("side", None, [(1.55, 0.36), (3.35, 0.38), (3.5, 0.50), (3.2, 0.46), (1.75, 0.45)])
    c.skirt(0.24, 0.27)
    # hood with its two creases
    c.decal("top", None, [(0.14, -0.1), (0.14, 0.60), (0.7, 0.68), (1.76, 0.72), (1.76, -0.1)])
    c.decal("top", None, [(0.14, -0.1), (0.14, 0.26), (1.72, 0.42), (1.72, -0.1)])
    c.decal("top", "black", [(0.78, 0.22), (1.18, 0.30), (1.18, 0.33), (0.78, 0.27)])
    # face: tall kidneys, slim lamps, side scoops
    kidney = [(0.022, 0.40), (0.12, 0.29), (0.25, 0.325), (0.315, 0.50), (0.29, 0.73), (0.22, 0.795),
              (0.07, 0.80), (0.022, 0.73)]
    c.decal("front", "silver", [(0.008, 0.40), (0.11, 0.272), (0.263, 0.31), (0.334, 0.50), (0.308, 0.74),
                                (0.232, 0.815), (0.058, 0.82), (0.008, 0.74)])
    c.decal("front", "black", kidney)
    for h in (0.39, 0.47, 0.55, 0.63, 0.71):
        c.decal("front", "trim", rect(0.04, 0.29, h, h + 0.03))
    c.decal("front", "silver", disc(0.0, 0.845, 0.045))
    c.decal("front", "black", [(0.40, 0.665), (0.86, 0.70), (0.90, 0.80), (0.50, 0.785), (0.42, 0.735)])
    c.decal("front", "lamp", [(0.52, 0.705), (0.66, 0.715), (0.69, 0.765), (0.55, 0.755)])
    c.decal("front", "lamp", [(0.70, 0.72), (0.82, 0.73), (0.85, 0.775), (0.73, 0.768)])
    c.decal("front", "black", [(0.47, 0.235), (0.83, 0.26), (0.86, 0.56), (0.70, 0.54), (0.56, 0.40)])
    c.decal("front", "trim", [(0.60, 0.33), (0.83, 0.345), (0.835, 0.375), (0.63, 0.36)])
    c.decal("front", "black", [(-0.1, 0.20), (0.40, 0.21), (0.35, 0.265), (-0.1, 0.27)])
    c.splitter(0.06, 0.17)
    # tail: L-shaped lamps, lip spoiler, diffuser, four pipes
    c.decal("rear", "black", [(0.38, 0.86), (0.84, 0.855), (0.89, 0.94), (0.86, 1.015), (0.44, 0.995)])
    c.decal("rear", "red", [(0.44, 0.885), (0.80, 0.88), (0.85, 0.95), (0.83, 0.995), (0.79, 0.995),
                            (0.79, 0.945), (0.76, 0.915), (0.46, 0.92)])
    c.decal("rear", "amber", [(0.50, 0.945), (0.73, 0.94), (0.75, 0.97), (0.52, 0.973)])
    c.decal("rear", "silver", disc(0.0, 0.96, 0.05))
    c.decal("rear", None, [(-0.1, 0.66), (0.34, 0.66), (0.40, 0.82), (-0.1, 0.82)])
    c.decal("rear", "black", [(-0.1, 0.36), (0.74, 0.375), (0.82, 0.64), (0.64, 0.62), (0.60, 0.58), (-0.1, 0.58)])
    for w in (0.10, 0.22):
        c.decal("rear", "trim", rect(w, w + 0.035, 0.36, 0.46))
    c.pipes((0.37, 0.52), 0.46, 0.062)
    side_prism(c.mesh, [(4.54, 1.095), (4.77, 1.085), (4.82, 1.14), (4.76, 1.14)], -0.70, 0.70, "black")
    side_prism(c.mesh, [(3.62, 1.245), (3.74, 1.20), (3.82, 1.27), (3.76, 1.275)], -0.018, 0.018, "black")  # fin
    c.mirrors(2.15, 0.975, 1.05, size=(0.085, 0.125, 0.055), mat="trim")
    c.wheels(spokes=5, twin=0.27, width=0.038, rim=0.76)
    return c


CARS = {
    "gt500": (gt500, "shelby-gt500-turnaround.png"),
    "db12": (db12, "aston-martin-db12-turnaround.png"),
    "mr2": (mr2, "toyota-mr2-sw20-turnaround.png"),
    "m4": (m4, "bmw-g80-m4-turnaround.png"),
}

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    for key in sys.argv[1:] or CARS:
        build, name = CARS[key]
        sheet(build(), os.path.join(here, name))
        print("wrote", name)
