"""R1 çıktı incelemesi. Kaynak ve STEP için iki ayrı süreçte çalıştırın.

.venv/Scripts/python.exe out/seramik-karo/kontrol/cikti.py py
.venv/Scripts/python.exe out/seramik-karo/kontrol/cikti.py step
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import runpy
import sys

import build123d as cad


def inspect(shape):
    solid, = shape.solids()
    shell, = solid.shells()
    print("solids, shells, valid, manifold, closed", len(shape.solids()),
          len(solid.shells()), shape.is_valid, shape.is_manifold, shell.wrapped.Closed())
    assert shape.is_valid and solid.is_valid and shape.is_manifold and shell.wrapped.Closed()
    print("V, area", shape.volume, shape.area)
    bb = shape.bounding_box()
    print("min, max, size", tuple(bb.min), tuple(bb.max), tuple(bb.size))
    print("faces, edges, vertices", len(shape.faces()), len(shape.edges()), len(shape.vertices()))
    cnt = Counter(sum(any(e.is_same(ef) for ef in f.edges()) for f in shape.faces())
                  for e in shape.edges())
    print("faces per edge", cnt)
    assert set(cnt) == {2}
    # Kalınlığı ölçmek için her bölgeyi bir düşey doğru parçası ile kes.
    tests = [(40,114), (45,35), (140,15), (110,100),
             (90,135), (50,75), (15,75), (100,40), (31.0005,0.0001)]
    heights = []
    for x, y in tests:
        probe = cad.Edge.make_line((x,y,-2), (x,y,16))
        piece, = solid.intersect(probe)
        z0, z1 = sorted(v.Z for v in piece.vertices())
        heights.append(z1-z0)
        print("XY, Zmin, Zmax, thickness, above A",
              (x,y), z0, z1, z1-z0, z1-heights[0])
    for f in shape.faces():
        nz = f.normal_at().Z
        if abs(nz) > 0.9:
            print("XY face, Z, area, outline", f.center().Z, f.area,
                  sorted((v.X,v.Y) for v in f.vertices()))
            if nz > 0.9:
                print("wire", sorted((e.start_point().X, e.start_point().Y)
                                     for e in f.outer_wire().order_edges()))
    for e in solid.edges():
        box = e.bounding_box()
        if box.min.Z > 11.9 and 30.99 < box.min.X < 31.01 and box.min.Y < 0.01:
            print("toe edge", tuple(e.start_point()), tuple(e.end_point()), e.length)
    print("near toe", sorted((v.X, v.Y, v.Z) for v in solid.vertices()
                             if 30.99 < v.X < 31.01 and v.Y < 0.01))
    print("diagonals", sorted(e.length for e in solid.edges()
                               if e.bounding_box().min.Z > 11.9
                               and min(e.bounding_box().size.X, e.bounding_box().size.Y) > 1))
    for plane, label in [(cad.Plane.YZ.offset(110), "X110"),
                         (cad.Plane.XZ.offset(-95), "Y95"),
                         (cad.Plane.XY.offset(10), "Z10")]:
        sections = solid.intersect(plane)
        for face in sections:
            print(label, face.area, sorted(tuple(v) for v in face.vertices()))


if __name__ == "__main__":
    kind = sys.argv[1]
    if kind not in ("py", "step"):
        raise ValueError("py / step")
    file = Path(__file__).resolve().parents[1] / ("seramik-karo-r1." + kind)
    print(cad.__version__, file.name, sha256(file.read_bytes()).hexdigest())
    inspect(runpy.run_path(str(file))["part"] if kind == "py" else cad.import_step(file))
