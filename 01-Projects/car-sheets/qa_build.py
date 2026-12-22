"""Load one car from cars.py into Blender so verify_car_pre_render.py can measure it.

    $env:CAR = "m4"   # gt500 | db12 | mr2 | m4
    blender --background --factory-startup --python <verify_car_pre_render.py> -- `
        --run-script qa_build.py --length ... --width ... --height ... --wheelbase ...

Objects are named for what they are (body, cabin, mirror, wing, wheel_N, caliper_N) because the
checker sorts them by name.
"""
import os
import sys
import types

import bpy

# Blender's Python has no Pillow; only the drawing code needs it, the geometry does not.
pil = types.ModuleType("PIL")
pil.Image = pil.ImageDraw = pil.ImageFont = None
sys.modules.setdefault("PIL", pil)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cars  # noqa: E402

names = {}  # part index -> object name


def tagged(fn, label):
    def run(*args, **kwargs):
        mesh = args[0].mesh if isinstance(args[0], cars.Car) else args[0]
        first = len(mesh.parts)
        out = fn(*args, **kwargs)
        for i in range(first, len(mesh.parts)):
            names.setdefault(i, label)
        return out

    return run


cars.Car.mirrors = tagged(cars.Car.mirrors, "mirror")
cars.Car.splitter = tagged(cars.Car.splitter, "splitter")
cars.Car.pipes = tagged(cars.Car.pipes, "exhaust")
cars.oval = tagged(cars.oval, "exhaust")

side_prism = cars.side_prism


def side_prism_named(mesh, outline, w0, w1, mat):
    # the loose prisms high on the tail are wings, lips and the roof fin
    rear_aero = min(s for s, _ in outline) > 3.3 and max(h for _, h in outline) > 0.9
    first = len(mesh.parts)
    side_prism(mesh, outline, w0, w1, mat)
    if rear_aero:
        names[first] = "wing"


cars.side_prism = side_prism_named

key = os.environ["CAR"]
car = cars.CARS[key][0]()

for obj in list(bpy.data.objects):
    bpy.data.objects.remove(obj, do_unlink=True)


def add(name, parts, origin=(0.0, 0.0, 0.0)):
    verts, faces = [], []
    for i in parts:
        for tri in car.mesh.tris[i]:
            base = len(verts)
            verts.extend((w - origin[0], s - origin[1], h - origin[2]) for s, w, h in tri)
            faces.append((base, base + 1, base + 2))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    obj.location = origin
    bpy.context.scene.collection.objects.link(obj)


# Car.wheels() is the last call in every car: everything from the first tyre on is wheel hardware.
first_wheel = next(i for i, (mat, _) in enumerate(car.mesh.parts) if mat == "tyre")
groups = {}
for i in range(first_wheel):
    mat, kind = car.mesh.parts[i]
    groups.setdefault(names.get(i, kind if kind in ("body", "cabin") else "chassis"), []).append(i)
for name, parts in groups.items():
    add(name, parts)

corners = [(axle, sign * y) for axle, y in zip(car.axles, car.track) for sign in (1, -1)]
for n, (axle, y) in enumerate(corners, 1):
    radius = car.tyres[0 if axle == car.axles[0] else 1][0]
    mine = [i for i in range(first_wheel, len(car.mesh.parts))
            if abs(car.mesh.tris[i][..., 0].mean() - axle) < 0.5 and car.mesh.tris[i][..., 1].mean() * y > 0]
    calipers = [i for i in mine if car.mesh.parts[i][0] == "caliper"]
    add(f"wheel_{n}", [i for i in mine if i not in calipers], origin=(y, axle, radius))
    add(f"caliper_{n}", calipers)
bpy.context.view_layer.update()
