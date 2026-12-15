"""R1 bağımsız incelemesi. build123d 0.14.0, milimetre. Kaynağa yazmaz."""
import json
import math
import runpy
from collections import Counter
from pathlib import Path

import build123d as cad


job = Path(__file__).resolve().parents[1]
src = runpy.run_path(str(job / "seramik-karo-r1.py"))
body = src["part"]
points = dict(zip("ABCDEFGH", [(40, 114), (45, 35), (140, 15), (110, 100),
                               (90, 135), (50, 75), (15, 75), (100, 40)]))
raw = {}


def record(key, value, how):
    assert key not in raw
    raw[key] = dict(value=value, how=how)


def column(solid, x, y):
    probe = cad.Edge.make_line((x, y, -5), (x, y, 25))
    interval, = solid.intersect(probe)
    assert isinstance(interval, cad.Edge)
    z0, z1 = sorted(v.Z for v in interval.vertices())
    assert abs(z0) < 1e-8
    return z0, z1


def region_faces(solid):
    faces = [f for f in solid.faces() if f.normal_at().Z > .999999]
    result = {}
    for label, (x, y) in points.items():
        z0, z1 = column(solid, x, y)
        result[label], = [f for f in faces if f.distance_to((x, y, z1)) < 1e-7]
    assert len(set(result.values())) == len(faces) == 8
    return result


def segment(face, axis, side):
    # Yatay veya düşey doğru parçalarını aynı sınırda birleştir.
    k, j = (0, 1) if axis == "X" else (1, 0)
    vv = [tuple(v) for v in face.vertices()]
    bound = side(pt[j] for pt in vv)
    p = [pt[k] for pt in vv if abs(pt[j] - bound) < 1e-8]
    assert len(p) >= 2
    return max(p) - min(p)


def diagonals(face):
    obliques = [e for e in face.edges() if min(e.bounding_box().size.X,
                                                e.bounding_box().size.Y) > 1e-7]
    long, short = sorted(obliques, key=lambda e: e.center().X)
    return long, short


def extrema(face, name):
    return [getattr(p, name) for p in face.vertices()]


def inspect_solid(p):
    shells, solids = p.shells(), p.solids()
    edges, faces = p.edges(), p.faces()
    adjacent = Counter(e for f in faces for e in f.edges())
    print("Yüz / kenar / köşe", len(faces), len(edges), len(p.vertices()))
    print("Kenar başına yüz", Counter(adjacent.values()))
    for e, count in adjacent.items():
        mid = e.center()
        if abs(mid.X - 31) < .01 and abs(mid.Y) < .01:
            print("Köşede", [tuple(v) for v in e.vertices()], count)
    print("Kabuk", [s.wrapped.Closed() for s in shells])
    return int(p.is_valid and p.is_manifold and all(s.is_valid for s in solids)
               and len(shells) == 1 and shells[0].wrapped.Closed()
               and len(adjacent) == len(edges) and set(adjacent.values()) == {2})


print("build123d", cad.__version__)
record("V0", len(body.solids()), "BRep katı listesi")
record("V5", inspect_solid(body), "Geçerlilik, kapalı kabuk ve her kenarda iki yüz")
record("V1", body.volume, "build123d katı hacmi")
bounds = body.bounding_box()
for i, axis in enumerate("XYZ"):
    record(f"V{i+2}", [getattr(bounds.min, axis), getattr(bounds.max, axis)],
           f"BRep kutusunun {axis} uçları")
print(raw)
assert abs(body.volume - 234707) < 234707 * .001
assert all(f.geom_type == cad.GeomType.PLANE for f in body.faces())
assert all(e.geom_type == cad.GeomType.LINE for e in body.edges())
print("Normal Z bileşeni", Counter(f.normal_at().Z for f in body.faces()))
bottom, = [f for f in body.faces() if f.normal_at().Z < -.999999]
print("Arka yüz", bottom.area, [tuple(v) for v in bottom.vertices()])
for i, axis in enumerate("XY", 1):
    outer = [f for f in body.faces() if abs(getattr(f.normal_at(), axis)) > .99999999]
    ordered = sorted(outer, key=lambda f: getattr(f.center(), axis))
    record(f"D{i}", ordered[0].distance_to(ordered[-1]), f"Dış {axis} yüzleri arası")

regions = region_faces(body)
A, B, C, D, E, F, G, H = regions.values()
for i, (letter, face) in enumerate(regions.items(), 18):
    x, y = points[letter]
    start, end = column(body, x, y)
    print(letter, face.area, (start, end), [tuple(v)[:2] for v in face.vertices()])
    record(f"D{i}", end - start, f"{letter} ({x},{y}) düşey doğru ile tek dolu aralık")
for n, label, axis, side in (
        (3, "G", "X", max), (4, "E", "X", max), (5, "G", "X", min),
        (6, "H", "X", min), (7, "C", "X", min), (8, "C", "Y", max),
        (9, "H", "Y", max), (10, "D", "Y", max), (11, "E", "Y", max),
        (13, "F", "Y", min), (14, "A", "Y", min), (15, "A", "X", max),
        (16, "F", "X", min), (17, "B", "X", max), (26, "H", "X", max)):
    which = ("üst" if side == max else "alt") if axis == "X" else ("sağ" if side == max else "sol")
    record(f"D{n}", segment(regions[label], axis, side), f"{label} {which} sınırında Δ{axis}")
record("D12", min(extrema(F, "Y")) - min(extrema(bottom, "Y")), "Arka yüz altından F altına ΔY")
record("D27", max(extrema(A, "X")), "A sağ sınırı")
record("D28", max(extrema(F, "X")), "F sağ sınırı")
edge1, edge2 = diagonals(H)
foot, head = sorted(edge1.vertices(), key=lambda v: v.Y)
toe = min(edge2.vertices(), key=lambda v: v.Y)
record("D29", head.X, "H sol eğik üst X")
record("D30", toe.X, "H sağ eğik alt X")
record("D31", head.Y, "H sol eğik üst Y")
record("D32", max(extrema(F, "Y")), "F üst sınırı")
record("D33", min(extrema(E, "Y")), "E alt sınırı")
record("D34", foot.X, "H sol eğik alt X")
record("D35", foot.Y, "H sol eğik alt Y")
for i, label in enumerate("CDFH", 36):
    record(f"D{i}", regions[label].center().Z - A.center().Z, f"{label} ve A düzlemlerinin ΔZ değeri")

for i, (edge, ref) in enumerate(zip((edge1, edge2), (123.8, 68.6)), 1):
    a, b = sorted(edge.vertices(), key=lambda v: v.Y)
    print("K", i, tuple(a), tuple(b), edge.length, edge.length - ref,
          math.degrees(math.atan2(b.Y - a.Y, b.X - a.X)))
    assert abs(edge.length - ref) <= .10
for chain in [(3, 4), (5, 6, 7), (8, 9, 10, 11), (3, 16, 17, 26), (12, 13, 14, 11)]:
    print("Zincir", chain, sum(raw[f"D{i}"]["value"] for i in chain))
print("G ile H arası", G.distance_to(H))
for z in sorted(set(f.center().Z for f in regions.values())):
    area = sum(f.area for f in regions.values() if f.center().Z == z)
    print("Düzlem", z, area, area*z)
print("Toplam", sum(f.area for f in regions.values()),
      sum(f.area*f.center().Z for f in regions.values()))
for title, plane in (("X=110", cad.Plane.YZ.offset(110)), ("Y=95", cad.Plane.XZ.offset(-95))):
    cut = cad.section(body, section_by=plane)
    print(title, [tuple(v) for v in cut.vertices()])
for z in (5, 8, 10, 11.5):
    section = cad.section(body, section_by=cad.Plane.XY.offset(z))
    print("Z kesiti", z, len(section.faces()), section.area)
for x, y in [(31.0005, .00025), (31.0015, .00025), (30.9995, .00025)]:
    print("Köşe dolu aralık", x, y, column(body, x, y))

# Yalnızca bellekte yeni gövdeler üret. Kaydedilmiş model değişmez.
changed = src["make_tile"](block_w=46)
rf = region_faces(changed)
print("F daraltma", changed.is_valid, changed.volume, changed.volume-body.volume,
      segment(rf["F"], "X", min), max(extrema(rf["F"], "X")), segment(rf["B"], "X", max))
print("Yeni alanlar", {k: (f.area, f.center().Z) for k, f in rf.items()})
other = src["make_tile"](triangle_h=44, band_h=40)
rf = region_faces(other)
print("Sağ uç", other.is_valid, other.volume, other.volume-body.volume,
      [e.length for e in diagonals(rf["H"])], rf["C"].area, rf["H"].area)
try:
    src["make_tile"](corner_trim=0, trace=True)
except ValueError as error:
    print("Kırpmasız deneme", error)

assert len(raw) == 45
path = job / "rechecked-r1.json"
data = json.dumps(raw, ensure_ascii=False, indent=2) + "\n"
if path.exists():
    assert data == path.read_text(encoding="utf-8")
else:
    path.write_text(data, encoding="utf-8")

# Rev C'nin yalnız yazılı yatay ve düşey zincirlerinden, BRep'ten bağımsız.
outlines = {
    "A": [(31, 105), (52, 105), (52, 123), (31, 123)],
    "B": [(31, 0), (31, 55), (79, 55), (79, 84), (122, 84)],
    "C": [(100, 0), (150, 0), (150, 47)],
    "D": [(52, 123), (52, 105), (79, 105), (79, 84), (150, 84), (150, 123)],
    "E": [(31, 123), (150, 123), (150, 150), (31, 150)],
    "F": [(31, 55), (79, 55), (79, 105), (31, 105)],
    "G": [(0, 0), (31, 0), (31, 150), (0, 150)],
    "H": [(31, 0), (122, 84), (150, 84), (150, 47), (100, 0)],
}
expected = {}
for letter, pts in outlines.items():
    expected[letter] = abs(sum(a*d-b*c for (a,b), (c,d)
                               in zip(pts, pts[1:] + pts[:1]))) / 2
    print(letter, expected[letter], regions[letter].area - expected[letter])
print(sum(expected.values()), sum(a*z for a, z in zip(expected.values(), [7,7,7,9,11,11,12,12])))
