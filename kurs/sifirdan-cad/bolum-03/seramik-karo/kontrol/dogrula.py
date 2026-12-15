"""R1 sabit kaynağının bağımsız BRep ölçümü. Varsayılan çıktı yalnız konsol."""
from collections import Counter
from hashlib import sha256
from math import fsum
from pathlib import Path
import json
import re
import runpy
import sys

import build123d as b

job = Path(__file__).resolve().parents[1]
model = job / "seramik-karo-r1.py"
digest = sha256(model.read_bytes()).hexdigest()
assert digest == "f2e2e10df55c1da01f17bf429e4e18576ec30af2f6fd55b309514fa7ca8aa8c0"
part = runpy.run_path(str(model))["part"]
measured = {}


def record(key, value, how):
    assert key not in measured
    measured[key] = {"value": value, "how": how}


solids = part.solids()
record("V0", len(solids), "part.solids() ile gövde sayımı")
shells, faces, edges = part.shells(), part.faces(), part.edges()
face_edges = [f.edges() for f in faces]
neighbors = [sum(any(q.is_same(e) for q in ff) for ff in face_edges) for e in edges]
valid = bool(solids and part.is_valid and all(s.is_valid for s in solids)
             and shells and all(s.wrapped.Closed() for s in shells)
             and part.is_manifold and set(neighbors) == {2})
record("V5", int(valid), "is_valid, is_manifold, kapalı kabuk ve her kenarda iki ayrı komşu yüz")
record("V1", part.volume, "part.volume ile BRep katı hacmi")
box = part.bounding_box(optimal=True)
for i, axis in enumerate("XYZ"):
    record(f"V{i + 2}", [getattr(box.min, axis), getattr(box.max, axis)],
           f"bounding_box(optimal=True) {axis} alt ve üst uçları")
print(b.__version__, digest, len(shells), len(faces), len(edges), len(part.vertices()), Counter(neighbors))
print("V", measured)

up = [f for f in faces if f.normal_at().Z == 1]
back, = [f for f in faces if f.normal_at().Z == -1]
sides = [f for f in faces if f.normal_at().Z == 0]
assert len(up) + 1 + len(sides) == len(faces)
assert all(f.geom_type == b.GeomType.PLANE and not f.inner_wires() for f in faces)
assert all(e.geom_type == b.GeomType.LINE for e in edges)
print("arka", back.area, [tuple(v) for v in back.vertices()], "yan", len(sides))

# Yüz kimlikleri D18–D25 iç noktalarından, koordinatlar doğrudan CAD köşelerinden.
test_xy = dict(zip("ABCDEFGH", [(40,114), (45,35), (140,15), (110,100),
                                (90,135), (50,75), (15,75), (100,40)]))


def interval(x, y):
    ray = b.Edge.make_line((x, y, box.min.Z - 1), (x, y, box.max.Z + 1))
    segment, = (part & ray).edges()
    lo, hi = sorted(v.Z for v in segment.vertices())
    return lo, hi


region, spans, levels = {}, {}, {}
for k, (x, y) in test_xy.items():
    lo, hi = spans[k] = interval(x, y)
    face, = [f for f in up if f.distance_to(b.Vector(x, y, hi)) < 1e-8]
    region[k] = face
    levels[k], = {v.Z for v in face.vertices()}
    assert levels[k] == hi and back.distance_to(b.Vector(x, y, lo)) < 1e-8
assert len(up) == len(set(region.values()))


def ends(face, axis, high):
    """Bir yüzün seçilen dış sınır doğrusu üzerindeki uçları."""
    vertices = face.vertices()
    limit = (max if high else min)(getattr(v, axis) for v in vertices)
    return sorted(getattr(v, "Y" if axis == "X" else "X")
                  for v in vertices if getattr(v, axis) == limit)


def span(values):
    return max(values) - min(values)


def dim(n, v, how):
    record(f"D{n}", v, how)


for i, axis in enumerate("XY", 1):
    planes = [f.vertices()[0] for f in sides if abs(getattr(f.normal_at(), axis)) == 1]
    dim(i, span([getattr(v, axis) for v in planes]), f"{axis} doğrultusunda en dış yan düzlemler arası")
for n, k, axis, high, how in (
    (3, "G", "Y", True, "G üst"), (4, "E", "Y", True, "E üst"),
    (5, "G", "Y", False, "G alt"), (6, "H", "Y", False, "H alt"),
    (7, "C", "Y", False, "C alt"), (8, "C", "X", True, "C sağ"),
    (9, "H", "X", True, "H sağ"), (10, "D", "X", True, "D sağ"),
    (11, "E", "X", True, "E sağ"), (13, "F", "X", False, "F sol"),
    (15, "A", "Y", True, "A üst"), (16, "F", "Y", False, "F alt"),
    (17, "B", "Y", True, "B üst"), (26, "H", "Y", True, "H üst"),
):
    dim(n, span(ends(region[k], axis, high)), how + " sınır uçları " + ("ΔX" if axis == "Y" else "ΔY"))
f_top = max(v.Y for v in region["F"].vertices())
e_low = min(v.Y for v in region["E"].vertices())
dim(12, min(v.Y for v in region["F"].vertices()) - min(v.Y for v in back.vertices()),
    "F alt sınırı ile arka yüzün en küçük Y değeri arası")
dim(14, e_low - f_top, "E alt sınırı ile F üst sınırı arası ΔY")
for i, (k, xy) in enumerate(test_xy.items(), 18):
    lo, hi = spans[k]
    dim(i, hi - lo, f"{k} içinde {xy} noktasındaki düşey doğru ile katının tek kesişim parçası ΔZ")

for i, k in ((27, "A"), (28, "F")):
    dim(i, max(v.X for v in region[k].vertices()), f"{k} sağ sınır köşelerinin X değeri")
# Eğik kenarları yalnız uçlarına göre seç. K1 ve K2 boyları incelemeye ayrıldı.
diagonals = []
for edge in region["H"].edges():
    a, z = sorted(edge.vertices(), key=lambda v: v.Y)
    if a.X != z.X and a.Y != z.Y:
        diagonals.append((a, z))
(start, end), (toe, right) = sorted(diagonals, key=lambda pair: pair[0].X)
dim(29, end.X, "H sol eğik kenar üst ucu X")
dim(30, toe.X, "H sağ eğik kenar alt ucu X")
dim(31, end.Y, "H sol eğik kenar üst ucu Y")
dim(32, f_top, "F üst sınır köşelerinin Y değeri")
dim(33, e_low, "E alt sınır köşelerinin Y değeri")
dim(34, start.X, "H sol eğik kenar alt ucu X")
dim(35, start.Y, "H sol eğik kenar alt ucu Y")
for i, k in enumerate("CDFH", 36):
    dim(i, levels[k] - levels["A"], f"{k} ve A yatay yüz köşelerinden düzlem Z farkı")
print("D", {i: measured[f"D{i}"]["value"] for i in range(1, 40)})
for chain in ((5,6,7), (8,9,10,11), (3,4), (3,16,17,26), (12,13,14,11)):
    print("zincir", chain, fsum(measured[f"D{i}"]["value"] for i in chain))
bottom = ends(region["B"], "Y", False)
print("B alt", bottom, span(bottom), "B içi", interval(sum(bottom)/2, start.Y/4))
for edge, count in zip(edges, neighbors):
    if all(bottom[0] <= v.X <= bottom[1] and v.Y == 0 for v in edge.vertices()):
        print("yerel", [tuple(v) for v in edge.vertices()], count)

def polygon_area(points):
    return abs(fsum(x1*y2 - x2*y1 for (x1,y1), (x2,y2)
                    in zip(points, points[1:] + points[:1]))) / 2


nominal = {}
for row in (job / "PARAM_TABLE.md").read_text(encoding="utf-8").splitlines():
    if re.match(r"^\| [A-H] ·", row):
        nominal[row[2]] = [tuple(map(float, pt)) for pt in re.findall(r"\((\d+),(\d+)\)", row)]
areas, volumes = {}, {}
for k, f in region.items():
    coords = [(v.X, v.Y) for v in f.outer_wire().vertices()]
    areas[k] = f.area
    volumes[k] = f.area * (spans[k][1] - spans[k][0])
    print(k, spans[k], "alan", areas[k], "hacim", volumes[k], "nominal alan", polygon_area(nominal[k]),
          "çıkan", sorted(set(nominal[k])-set(coords)), "eklenen", sorted(set(coords)-set(nominal[k])))
for z in sorted(set(levels.values())):
    keys = [k for k in region if levels[k] == z]
    print(keys, z-levels["A"], fsum(areas[k] for k in keys), fsum(volumes[k] for k in keys))
print("toplam", fsum(areas.values()), fsum(volumes.values()), "V1 farkı", fsum(volumes.values()) - part.volume)
print("düzeltme", span(bottom) * start.Y / 2, span(bottom) * start.Y / 2 * (levels["B"]-levels["H"]))
assert sha256(model.read_bytes()).hexdigest() == digest
if sys.argv[1:] == ["--kaydet"]:
    with (job / "measured-r1.json").open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(measured, stream, ensure_ascii=False, indent=2, allow_nan=False)
        stream.write("\n")
