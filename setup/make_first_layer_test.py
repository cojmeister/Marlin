#!/usr/bin/env python3
"""Generate a single-layer first-layer test square for the Ender 3 (Klipper).

60x60 mm square at bed center, 0.2 mm layer, 0.45 mm lines, 2 perimeters +
diagonal-free rectilinear fill, 20 mm/s. Uses PRINT_START/PRINT_END and
labels the object so the adaptive mesh probes only this area.
"""
import math, sys

BED, HOTEND = 60, 200
CX, CY, SIZE = 117.5, 117.5, 60.0
H, W = 0.2, 0.45
FIL_AREA = math.pi * (1.75 / 2) ** 2
E_PER_MM = ((W - H) * H + math.pi * (H / 2) ** 2) / FIL_AREA
F_PRINT, F_TRAVEL = 1200, 6000

x0, y0 = CX - SIZE / 2, CY - SIZE / 2
x1, y1 = CX + SIZE / 2, CY + SIZE / 2
out = []
pos = [None, None]

def travel(x, y):
    out.append(f"G1 X{x:.3f} Y{y:.3f} F{F_TRAVEL}")
    pos[:] = [x, y]

def line(x, y):
    d = math.dist(pos, (x, y))
    out.append(f"G1 X{x:.3f} Y{y:.3f} E{d * E_PER_MM:.5f} F{F_PRINT}")
    pos[:] = [x, y]

poly = f"[[{x0},{y0}],[{x1},{y0}],[{x1},{y1}],[{x0},{y1}]]"
out += [
    "; first-layer test square 60x60 mm, PLA",
    f"EXCLUDE_OBJECT_DEFINE NAME=test_square CENTER={CX},{CY} POLYGON={poly}",
    f"PRINT_START BED={BED} EXTRUDER={HOTEND}",
    "G90", "M83", "M107",
    "EXCLUDE_OBJECT_START NAME=test_square",
]
travel(x0, y0)
out.append(f"G1 Z{H} F600")
out.append("G1 E0.5 F2100")  # undo PRINT_START's small retract
# two perimeters, outside in
for i in range(2):
    a, b = x0 + i * W, y0 + i * W
    c, d = x1 - i * W, y1 - i * W
    if i:
        travel(a, b)
    for x, y in ((c, b), (c, d), (a, d), (a, b)):
        line(x, y)
# rectilinear fill along X, inside the perimeters
fx0, fx1 = x0 + 2 * W, x1 - 2 * W
y = y0 + 2.5 * W
travel(fx0, y)
left = True
while y <= y1 - 2.5 * W:
    line(fx1 if left else fx0, y)
    left = not left
    y += W
    if y <= y1 - 2.5 * W:
        line(pos[0], y)
out += ["EXCLUDE_OBJECT_END NAME=test_square", "PRINT_END", ""]

path = sys.argv[1] if len(sys.argv) > 1 else "first_layer_test.gcode"
open(path, "w").write("\n".join(out))
total_e = sum(float(l.split("E")[1].split()[0]) for l in out if l.startswith("G1") and " E" in l and "F2100" not in l)
print(f"{path}: {len(out)} lines, {total_e:.0f} mm filament")
