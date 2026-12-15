"""Rev C karo · R1. Depo kökünden .venv/Scripts/python.exe ile çağırın.

   out/seramik-karo/kontrol/gorunumler.py inceleme
   out/seramik-karo/kontrol/gorunumler.py sunum

build123d sınır yüzlerinden ortografik projeksiyon ve gerçek düzlem kesitleri.
Geometriye dönüşüm uygulanmaz. Renkler ve ışık yalnızca sunum içindir.
"""

import argparse
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import runpy

import build123d as bd
import numpy as np
from PIL import Image, ImageColor, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "seramik-karo-r1.py"
OUT = ROOT / "views"
W, H = 2100, 1400
K = 2   # kenar örnekleme
BG = "#FCFAF5"
INK = "#1D3439"
SUB = "#476163"
RULE = "#C9CDC3"
RED = "#9E4525"
COLORS = ("#F5D8AE", "#ECA064", "#CA6336", "#923922")
NAMES = {"A": "Küçük girinti", "B": "Orta girinti", "C": "Sağ alt üçgen",
         "D": "Basamaklı yüz", "E": "Üst kuşak", "F": "Orta dikdörtgen",
         "G": "Sol şerit", "H": "Eğik bant"}


def ring(wire):
    """Geometrik köşeleri çevre sırasında al. Tüm yüzler poligonal olmalı."""
    edges = wire.order_edges()
    if any(e.geom_type != bd.GeomType.LINE for e in edges):
        raise ValueError("Yalnız doğrusal sınırlar desteklenir.")
    p = np.array([tuple(e @ 0) for e in edges])
    q = np.array([tuple(e @ 1) for e in edges])
    if np.max(np.abs(q - np.roll(p, -1, axis=0))) > 1e-6:
        raise ValueError("Çevre kapatılamadı.")
    return p


@dataclass
class Face:
    normal: np.ndarray
    outer: np.ndarray
    holes: list

    @classmethod
    def read(cls, f):
        return cls(np.array(tuple(f.normal_at())), ring(f.outer_wire()),
                   [ring(h) for h in f.inner_wires()])

    @property
    def z(self):
        return float(self.outer[0, 2])


def pts(a):
    return [tuple(p) for p in np.rint(a).astype(int).tolist()]


def unit(a):
    return np.array(a, dtype=float) / np.linalg.norm(a)


def num(x):
    return f"{x:.2f}".rstrip("0").rstrip(".").replace(".", ",")


def offset(z, base):
    return ("+" if z > base + 1e-6 else "") + num(z - base)


def mask(size, faces, project):
    m = Image.new("L", size)
    d = ImageDraw.Draw(m)
    for f in faces:
        d.polygon(pts(project(f.outer)), fill=255)
        for hole in f.holes:
            d.polygon(pts(project(hole)), fill=0)
    return m


def image():
    return Image.new("RGB", (K * W, K * H), BG)


@lru_cache(None)
def font(size, weight):
    name = {"normal": "segoeui", "medium": "seguisb", "bold": "segoeuib"}[weight]
    return ImageFont.truetype("C:/Windows/Fonts/" + name + ".ttf", size * K)


def label(img, x, y, value, size=30, color=INK, weight="normal", anchor="lm"):
    d = ImageDraw.Draw(img)
    f = font(size, weight)
    xy = (round(K * x), round(K * y))
    box = d.textbbox(xy, value, font=f, anchor=anchor)
    if box[0] < 0 or box[1] < 0 or box[2] > img.width or box[3] > img.height:
        raise ValueError(f"Çerçeve dışında metin: {value}")
    d.text(xy, value, font=f, fill=color, anchor=anchor)


def line(img, path, color=RULE, width=2):
    ImageDraw.Draw(img).line(pts(K * np.array(path)), fill=color,
                             width=max(1, round(width * K)), joint="curve")


def heading(img, name, direction):
    label(img, 125, 104, name, 52, INK, "bold")
    label(img, W - 125, 110, direction, 34, RED, "medium", "rm")
    line(img, [(125, 176), (W - 125, 176)])


def save(img, name):
    OUT.mkdir(exist_ok=True)
    target = OUT / f"{MODEL.stem}-{name}.png"
    img.resize((W, H), Image.Resampling.LANCZOS).save(target, dpi=(180, 180))
    print(target.name)


class Tile:
    def __init__(self, part):
        if not part.is_valid or len(part.solids()) != 1:
            raise ValueError("Geçerli tek katı gerekli.")
        self.part = part
        self.faces = [Face.read(f) for f in part.faces()]
        self.tops = [f for f in self.faces if f.normal[2] > .999999]
        self.levels = sorted({round(f.z, 7) for f in self.tops})
        if len(self.levels) != 4:
            raise ValueError("Dört yatay kot bekleniyordu.")
        self.colors = dict(zip(self.levels, COLORS))
        self.lo = np.array(tuple(part.bounding_box().min))
        self.hi = np.array(tuple(part.bounding_box().max))
        self.xyz = np.vstack([f.outer for f in self.faces])

    def cut(self, axis, pos):
        n = np.eye(3)[axis]
        plane = bd.Plane(origin=tuple(n * pos), z_dir=tuple(n))
        faces = bd.section(self.part, section_by=plane).faces()
        if not faces:
            raise ValueError("Boş kesit")
        return [Face.read(f) for f in faces]

    def plan(self, img, cx, cy, size, outline=2):
        scale = K * size / max((self.hi - self.lo)[:2])
        center = (self.lo + self.hi)[:2] / 2

        def project(points):
            return (points[:, :2] - center) * (scale, -scale) + K * np.array([cx, cy])

        d = ImageDraw.Draw(img)
        for f in self.tops:
            d.polygon(pts(project(f.outer)), fill=self.colors[round(f.z, 7)])
        for f in self.tops:
            p = pts(project(f.outer))
            d.line(p + [p[0]], INK, width=round(outline * K), joint="curve")
        return project

    def ortho(self, name):
        """Z tamponunda düzlemsel BRep yüzleri. Birim projeksiyon ortografiktir."""
        iso = name == "izo"
        eye = unit({"izo": (1, -1, 1), "on": (0, -1, 0), "sag": (1, 0, 0)}[name])
        right = unit(np.cross((0, 0, 1), eye))
        down = np.cross(right, eye)
        axes = np.array([right, down])
        uv = self.xyz @ axes.T
        span = np.ptp(uv, axis=0)
        scale = K * min((W - 265) / span[0], (H - 220) / span[1])
        mid = K * np.array([W / 2, H / 2 - (20 if iso else 0)])
        translate = mid - (uv.min(0) + uv.max(0)) * .5 * scale

        def project(points):
            return (points @ axes.T) * scale + translate

        dims = (K * W, K * H)
        buf = np.full(dims[::-1], -np.inf, dtype=np.float32)
        ids = np.zeros(dims[::-1], dtype=np.int16)
        rgb = np.full((*dims[::-1], 3), ImageColor.getrgb(BG), dtype=np.uint8)
        rng = np.random.default_rng(104)
        if iso:
            # Gölgeler alttaki XY düzlemine düşürülür.
            for radius, amount, slope in [(29, .19, (.85, .16)), (6, .23, (.08, -.03))]:
                def on_floor(points):
                    q = points.copy()
                    q[:, :2] += q[:, 2:] * slope
                    q[:, 2] = 0
                    return project(q)
                m = mask(dims, self.faces, on_floor).filter(ImageFilter.GaussianBlur(radius*K))
                shadow = np.asarray(m, dtype=np.float32) * (amount / 255)
                for channel, tint in enumerate((.87, 1., 1.07)):
                    rgb[:, :, channel] = rgb[:, :, channel] * (1 - shadow * tint)

        # Her yüz düzleminde (u, v) konumundaki derinliği analitik hesapla.
        for idx, f in enumerate(self.faces, 1):
            ne = f.normal @ eye
            if ne < 1e-7:
                continue
            p = project(f.outer)
            left, top = np.floor(p.min(0)).astype(int) - 2
            right_px, bottom = np.ceil(p.max(0)).astype(int) + 3
            dims_local = (int(right_px-left), int(bottom-top))
            if min(left, top) < 0 or right_px >= dims[0] or bottom >= dims[1]:
                raise ValueError("Model çerçeveyi aşıyor")
            crop = np.s_[top:bottom, left:right_px]
            origin = np.array([left, top])
            area = mask(dims_local, [f], lambda q: project(q) - origin)
            y, x = np.nonzero(np.asarray(area))
            u = (x + left - translate[0]) / scale
            v = (y + top - translate[1]) / scale
            z = (f.outer[0] @ f.normal - u*(right @ f.normal) - v*(down @ f.normal))/ne
            draw = z > buf[crop][y, x]
            x, y, z = x[draw], y[draw], z[draw]
            if not len(z):
                continue
            buf[crop][y, x] = z
            ids[crop][y, x] = idx
            # Işık tonları malzeme sunumu içindir. Model köşeleri değişmez.
            h = (v[draw] * down[2] + z * eye[2]).astype(np.float32)
            fade = 1.10 - .18*(x+left)/dims[0] - .055*(y+top)/dims[1]
            if f.normal[2] > .999999:
                tone = np.array([196., 93., 43.])
                fade *= 1. + .024 * (f.z - self.hi[2])
                # Üst basamaklardan alt yüzlere yansıyan iki farklı yumuşak gölge.
                for height in self.levels:
                    gap = height - f.z
                    if gap < 1e-6:
                        continue
                    high = [t for t in self.tops if abs(t.z-height) < 1e-6]
                    for radius, amount, slope in [(.31, .37, (.76, .21)), (.43, .36, (0., 0.))]:
                        pad = int(np.ceil(4 * radius * gap * scale + 5))
                        def cast(points):
                            q = points.copy()
                            q[:, :2] += gap*np.array(slope)
                            q[:, 2] = f.z
                            return project(q) - origin + pad
                        local = tuple(s + 2*pad for s in dims_local)
                        sm = mask(local, high, cast).filter(ImageFilter.GaussianBlur(float(radius*gap*scale)))
                        fade *= 1. - np.asarray(sm)[y+pad, x+pad] * (amount/255)
            else:
                tone = np.array([184., 82., 36.])
                light = .74 + .17 * (f.normal @ unit((-.90, -.43, 0)))
                local_range = np.ptp(f.outer[:, 2])
                rel = (h - f.outer[:, 2].min()) / max(local_range, 1e-6)
                fade *= light * (.76 + .28 * rel)
                if not iso:
                    # Önden ve sağdan görünüşlerde yakın yüzleri daha aydınlık tut.
                    depth = self.xyz @ eye
                    near = np.clip((z-depth.min())/np.ptp(depth), 0, 1)
                    fade = (.56 + .55*near) * (.89 + .11*rel)
                    tone = np.array([180., 80., 39.])
            noise = rng.normal(0., 1.4, size=len(z))
            rgb[crop][y, x] = np.clip(fade[:, None]*tone + noise[:, None], 0, 255)

        # Koyu sınır ve üst ışık çizgisi basamakları ayırt edilebilir kılar.
        border = ((ids != np.roll(ids, 1, 0)) | (ids != np.roll(ids, 1, 1)))
        pen = Image.fromarray(border.astype("uint8") * 255)
        seam = np.asarray(pen.filter(ImageFilter.MaxFilter(3))) > 0
        hi = np.roll(seam, 3, axis=0) & (ids > 0)
        rgb[hi] = np.clip(rgb[hi].astype(float) * 1.12 + 9., 0, 255)
        rgb[seam] = np.clip(rgb[seam] * .53 + np.array([30., 13., 7.]), 0, 255)
        img = Image.fromarray(rgb)
        if not iso:
            if name == "on":
                heading(img, "Ön görünüş", "Bakış +Y")
                axis = "X"
            else:
                heading(img, "Sağ görünüş", "Bakış −X")
                axis = "Y"
            label(img, 130, 1282, f"Yatay eksen  +{axis}     /     Düşey eksen  +Z", 31, SUB)
            label(img, W - 130, 1282, "Ortografik", 31, SUB, "medium", "rm")
        save(img, name)

    def plan_view(self):
        img = image()
        heading(img, "Üst görünüş", "Bakış −Z")
        self.plan(img, 735, 778, 1085, 2.8)
        label(img, 1410, 524, "Pafta kotu", 34, SUB, "medium")
        label(img, 1953, 524, "Kalınlık", 34, SUB, "medium", "rm")
        line(img, [(1410, 572), (1953, 572)])
        d = ImageDraw.Draw(img)
        for i, z in enumerate(self.levels):
            y = 646 + i * 100
            d.rectangle((1410*K, (y-20)*K, 1450*K, (y+20)*K), self.colors[z])
            label(img, 1485, y, offset(z, self.levels[0])+" mm", 40, INK, "medium")
            label(img, 1953, y, num(z-self.lo[2])+" mm", 40, INK, "bold", "rm")
        line(img, [(1410, 1015), (1953, 1015)])
        label(img, 1410, 1076, "X sağa, Y yukarı", 30, SUB)
        save(img, "ust")

    def locator(self, img, axis, pos):
        xy = self.plan(img, 440, 484, 455)
        a, b = self.lo.copy(), self.hi.copy()
        a[axis] = b[axis] = pos
        a, b = xy(np.array([a, b])) / K
        tangent = unit(b - a)
        normal = np.array([-1., 0.]) if axis == 0 else np.array([0., -1.])
        a, b = a - 24*tangent, b + 24*tangent
        line(img, [a, b], "white", 9)
        line(img, [a, b], INK, 4)
        for p in [a, b]:
            triangle = [p, p - 22 * normal + 9 * tangent, p - 22 * normal - 9 * tangent]
            line(img, [p, p - 50*normal], INK, 4)
            ImageDraw.Draw(img).polygon(pts(np.array(triangle) * K), fill=INK)

    def profile(self, axis, pos, regions):
        polygons = self.cut(axis, pos)
        if len(polygons) != 1 or polygons[0].holes:
            raise ValueError("Kesitte beklenmeyen boşluk veya ayrık bölge")
        letter = "XY"[axis]
        horizontal = "YX"[axis]
        direction = ("−X", "+Y")[axis]
        cross = polygons[0].outer[:, [1-axis, 2]]
        back = cross[:, 1].min()
        spans = []
        for (a, z), (b, w) in zip(cross, np.roll(cross, -1, axis=0)):
            if abs(z - w) < 1e-6 and z > back + 1e-6:
                spans.append((min(a, b), max(a, b), round(float(z), 7)))
        spans.sort()
        if len(spans) != len(regions):
            raise ValueError(f"Beklenmeyen kesit dizisi: {spans}")
        print(f"{letter}={pos} mm", list(zip(regions, spans)))
        img = image()
        d = ImageDraw.Draw(img)
        heading(img, f"{letter} = {pos} mm    /    Düşey kesit", f"Bakış {direction}")
        self.locator(img, axis, pos)
        for x, txt, align in [(835, "Bölge", "lm"), (1600, "Pafta kotu", "rm"),
                              (1975, "Kalınlık", "rm")]:
            label(img, x, 257, txt, 35, SUB, "medium", align)
        line(img, [(835, 304), (1975, 304)])
        for i, (key, (a, b, z)) in enumerate(zip(regions, spans)):
            cy = 308 + 412 * (i + .5)/len(spans)
            d.rectangle((835*K, (cy-19)*K, 873*K, (cy+19)*K), self.colors[z])
            label(img, 902, cy, key, 36, RED, "bold")
            label(img, 966, cy, NAMES[key], 34)
            label(img, 1600, cy, offset(z, self.levels[0])+" mm", 36, INK, "medium", "rm")
            label(img, 1975, cy, num(z-back)+" mm", 36, INK, "bold", "rm")
        line(img, [(835, 724), (1975, 724)])
        scale = (W - 310)/np.ptp(cross[:, 0])
        base = 1110.
        def px(v):
            return 155 + scale * (v-cross[:, 0].min())
        def py(v):
            return base - scale * (v-back)
        poly = [(px(x), py(z)) for x, z in cross]
        for key, (a, b, z) in zip(regions, spans):
            x = px((a+b)/2)
            y = py(z)
            d.rectangle(pts(K*np.array([[px(a), y], [px(b), base]])), self.colors[z])
            label(img, x, 828, f"{key}   {num(z-back)} mm", 32, INK, "bold", "mm")
            line(img, [(x, 873), (x, y)], SUB, 2.4)
            d.ellipse(pts(K*np.array([[x-6, y-6], [x+6, y+6]])), fill=INK)
        line(img, poly + poly[:1], INK, 3)
        for p in [item[0] for item in spans] + [spans[-1][1]]:
            x = px(p)
            line(img, [(x, base), (x, base+23)], SUB, 2)
            label(img, x, base+58, num(p), 29, SUB, "normal", "mm")
        line(img, [(125, 1230), (1975, 1230)])
        label(img, 125, 1297, f"Arka yüz  Z = {num(back)} mm      /      En alçak ön yüz  Z = {num(self.levels[0])} mm",
              32, INK, "medium")
        label(img, 1975, 1297, f"{horizontal} konumu (mm)   →", 32, SUB, "medium", "rm")
        save(img, f"kesit-{letter.lower()}{pos}")

    def flat_cut(self, pos):
        cut = self.cut(2, pos)
        img = image()
        heading(img, f"Z = {pos} mm    /    Yatay kesit", "Bakış −Z")
        scale = K * 1060 / max((self.hi - self.lo)[:2])
        def project(p):
            return (p[:, :2] - (self.lo + self.hi)[:2]/2) * (scale, -scale) + K*np.array([820, 780])
        border = [self.lo, [self.hi[0], self.lo[1], 0], self.hi, [self.lo[0], self.hi[1], 0]]
        outline = pts(project(np.array(border)))
        d = ImageDraw.Draw(img)
        d.polygon(outline, fill="#EEECE4", outline="#94A29F", width=K*2)
        fill = Image.new("RGB", img.size, "#F0C7A6")
        for x in range(-H, W, 19):
            line(fill, [(x, H), (x+H, 0)], "#C78559", 2)
        img.paste(fill, mask=mask(img.size, cut, project))
        for f in cut:
            for loop in [f.outer, *f.holes]:
                p = pts(project(loop))
                d.line(p + p[:1], INK, width=K*3, joint="curve")
        for i, state in enumerate([True, False]):
            y = 593 + i*253
            label(img, 1470, y, "Kesilen malzeme" if state else "Kesitin altında", 39, INK, "bold")
            line(img, [(1470, y+48), (1970, y+48)], RED if state else RULE, 3)
            vals = [offset(z, self.levels[0]) for z in self.levels if (z > pos) == state]
            label(img, 1470, y+109, " ve ".join(vals) + " mm kotları", 32, SUB)
        save(img, f"kesit-z{pos}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("set", choices=["inceleme", "sunum"])
    which = p.parse_args().set
    tile = Tile(runpy.run_path(str(MODEL))["part"])
    if which == "inceleme":
        tile.ortho("izo")
        tile.profile(0, 110, "CHBDE")
        tile.profile(1, 95, "GFD")
        tile.flat_cut(10)
    else:
        tile.ortho("on")
        tile.ortho("sag")
        tile.plan_view()
