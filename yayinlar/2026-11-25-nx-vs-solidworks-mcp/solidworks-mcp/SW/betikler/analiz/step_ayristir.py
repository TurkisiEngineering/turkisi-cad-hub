# -*- coding: utf-8 -*-
"""Basit STEP (ISO-10303-21) ayrıştırıcı: varlıkları okur, montaj yerleşimlerini ve
B-rep geometrisinden sınır kutularını hesaplar. OCC gerektirmez."""
import re
import math
import numpy as np


# ---------------------------------------------------------------- metin ayrıştırma
def _kayitlari_bol(metin):
    i = metin.index("DATA;") + 5
    j = metin.rindex("ENDSEC;")
    govde = metin[i:j]
    kayitlar, buf, tirnak = [], [], False
    for ch in govde:
        if ch == "'":
            tirnak = not tirnak
        if ch == ";" and not tirnak:
            kayitlar.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    return [k for k in kayitlar if k]


class _Tok:
    def __init__(self, s):
        self.s, self.i = s, 0

    def ws(self):
        while self.i < len(self.s) and self.s[self.i] in " \t\r\n":
            self.i += 1

    def deger(self):
        self.ws()
        c = self.s[self.i]
        if c == "(":
            self.i += 1
            liste = []
            self.ws()
            if self.s[self.i] == ")":
                self.i += 1
                return liste
            while True:
                liste.append(self.deger())
                self.ws()
                if self.s[self.i] == ",":
                    self.i += 1
                    continue
                if self.s[self.i] == ")":
                    self.i += 1
                    return liste
                raise ValueError("beklenmeyen karakter: " + self.s[self.i:self.i + 20])
        if c == "'":
            j = self.i + 1
            out = []
            while True:
                if self.s[j] == "'":
                    if j + 1 < len(self.s) and self.s[j + 1] == "'":
                        out.append("'")
                        j += 2
                        continue
                    break
                out.append(self.s[j])
                j += 1
            self.i = j + 1
            return "".join(out)
        if c == "#":
            m = re.match(r"#(\d+)", self.s[self.i:])
            self.i += m.end()
            return ("ref", int(m.group(1)))
        if c == ".":
            j = self.s.index(".", self.i + 1)
            v = self.s[self.i:j + 1]
            self.i = j + 1
            return ("enum", v)
        if c in "$*":
            self.i += 1
            return None
        m = re.match(r"[A-Z_][A-Z0-9_]*", self.s[self.i:])
        if m:  # tipli değer, ör. LENGTH_MEASURE(1.E-07)
            self.i += m.end()
            ad = m.group(0)
            arg = self.deger()
            return ("typed", ad, arg)
        m = re.match(r"[-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?", self.s[self.i:])
        if m:
            self.i += m.end()
            return float(m.group(0))
        raise ValueError("çözülemedi: " + self.s[self.i:self.i + 30])


def oku(yol):
    with open(yol, "r", encoding="latin-1") as f:
        metin = f.read()
    E = {}
    for k in _kayitlari_bol(metin):
        m = re.match(r"#(\d+)\s*=\s*", k)
        if not m:
            continue
        eid = int(m.group(1))
        rest = k[m.end():].strip()
        if rest.startswith("("):  # karma varlık
            t = _Tok(rest[1:-1].strip())
            parts = {}
            while True:
                t.ws()
                if t.i >= len(t.s):
                    break
                mm = re.match(r"[A-Z_][A-Z0-9_]*", t.s[t.i:])
                ad = mm.group(0)
                t.i += mm.end()
                parts[ad] = t.deger()
            E[eid] = ("COMPLEX", parts)
        else:
            mm = re.match(r"([A-Z_][A-Z0-9_]*)\s*", rest)
            ad = mm.group(1)
            t = _Tok(rest[mm.end():])
            E[eid] = (ad, t.deger())
    return E


def R(x):
    return x[1] if isinstance(x, tuple) and x[0] == "ref" else None


# ---------------------------------------------------------------- geometri yardımcıları
class Geo:
    def __init__(self, E):
        self.E = E

    def tip(self, i):
        return self.E[i][0]

    def a(self, i):
        return self.E[i][1]

    def nokta(self, i):
        return np.array(self.a(i)[1], dtype=float)

    def yon(self, i):
        v = np.array(self.a(i)[1], dtype=float)
        return v / np.linalg.norm(v)

    def eksen(self, i):
        """AXIS2_PLACEMENT_3D -> (orijin, x, y, z)"""
        a = self.a(i)
        o = self.nokta(R(a[1]))
        z = self.yon(R(a[2])) if a[2] is not None else np.array([0, 0, 1.0])
        x = self.yon(R(a[3])) if a[3] is not None else np.array([1.0, 0, 0])
        x = x - z * np.dot(x, z)
        x /= np.linalg.norm(x)
        y = np.cross(z, x)
        return o, x, y, z

    def matris(self, i):
        o, x, y, z = self.eksen(i)
        M = np.eye(4)
        M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, o
        return M

    # --- kenar örnekleme
    def kenar_noktalari(self, ec_id, n_daire=72):
        """EDGE_CURVE -> (tip, örnek noktalar, bilgi)"""
        a = self.a(ec_id)
        v1 = self.nokta(R(self.a(R(a[1]))[1]))
        v2 = self.nokta(R(self.a(R(a[2]))[1]))
        cid = R(a[3])
        ayni = a[4] == ("enum", ".T.")
        ct = self.tip(cid)
        if ct == "LINE":
            return "LINE", np.array([v1, v2]), {}
        if ct == "CIRCLE":
            ca = self.a(cid)
            o, x, y, z = self.eksen(R(ca[1]))
            r = ca[2]

            def aci(p):
                d = p - o
                return math.atan2(np.dot(d, y), np.dot(d, x))
            t1, t2 = aci(v1), aci(v2)
            if not ayni:
                t1, t2 = t2, t1  # yön ters ise
                v1, v2 = v2, v1
            if np.linalg.norm(v1 - v2) < 1e-6:
                t2 = t1 + 2 * math.pi
            else:
                while t2 <= t1:
                    t2 += 2 * math.pi
            n = max(4, int(n_daire * (t2 - t1) / (2 * math.pi)) + 1)
            ts = np.linspace(t1, t2, n)
            pts = np.array([o + r * (math.cos(t) * x + math.sin(t) * y) for t in ts])
            return "CIRCLE", pts, {"merkez": o, "z": z, "r": r, "t1": t1, "t2": t2,
                                   "bas": v1, "son": v2}
        if ct.startswith("B_SPLINE") or ct == "COMPLEX":
            pts = self.bspline_kontrol(cid)
            return "B_SPLINE", np.vstack([v1, pts, v2]) if len(pts) else np.array([v1, v2]), {}
        return ct, np.array([v1, v2]), {}

    def bspline_kontrol(self, cid):
        e = self.E[cid]
        if e[0] == "COMPLEX":
            for k, v in e[1].items():
                if k == "B_SPLINE_CURVE":
                    return np.array([self.nokta(R(p)) for p in v[1]])
            return np.zeros((0, 3))
        a = e[1]
        return np.array([self.nokta(R(p)) for p in a[2]])

    # --- B-rep gezinme
    def kabuk_yuzleri(self, msb_id):
        sh = R(self.a(msb_id)[1])
        return [R(f) for f in self.a(sh)[1]]

    def yuz_kenarlari(self, f_id):
        """ADVANCED_FACE -> [(dış_mı, [edge_curve_id, ...]), ...]"""
        out = []
        for b in self.a(f_id)[1]:
            bid = R(b)
            dis = self.tip(bid) == "FACE_OUTER_BOUND"
            loop = R(self.a(bid)[1])
            if self.tip(loop) != "EDGE_LOOP":
                out.append((dis, []))
                continue
            ecs = []
            for oe in self.a(loop)[1]:
                oa = self.a(R(oe))
                ecs.append((R(oa[3]), oa[4] == ("enum", ".T.")))
            out.append((dis, ecs))
        return out

    def yuz_yuzeyi(self, f_id):
        sid = R(self.a(f_id)[2])
        return sid, self.tip(sid)

    def kati_noktalari(self, msb_id):
        pts = []
        for f in self.kabuk_yuzleri(msb_id):
            for _, ecs in self.yuz_kenarlari(f):
                for ec, _ in ecs:
                    pts.append(self.kenar_noktalari(ec)[1])
        return np.vstack(pts) if pts else np.zeros((0, 3))

    def temsil_katilari(self, rep_id, ziyaret=None):
        """Bir temsil içindeki MANIFOLD_SOLID_BREP kimlikleri (SRR ile bağlılar dahil)."""
        out = []
        for it in self.a(rep_id)[1]:
            i = R(it)
            if i is not None and self.tip(i) == "MANIFOLD_SOLID_BREP":
                out.append(i)
        return out


def donustur(M, pts):
    pts = np.asarray(pts, dtype=float)
    return pts @ M[:3, :3].T + M[:3, 3]


def montaj(E):
    """Ürünler, temsiller ve örnekler (NAUO) için yapı çıkarır."""
    G = Geo(E)
    pd_urun = {}  # PRODUCT_DEFINITION -> ürün adı
    for i, (t, a) in E.items():
        if t == "PRODUCT_DEFINITION":
            pdf = R(a[2])
            pr = R(E[pdf][1][2])
            pd_urun[i] = E[pr][1][0]
    pd_temsil = {}
    for i, (t, a) in E.items():
        if t == "SHAPE_DEFINITION_REPRESENTATION":
            pds = R(a[0])
            pd = R(E[pds][1][2])
            if E[pd][0] == "PRODUCT_DEFINITION":
                pd_temsil[pd] = R(a[1])
    # NAUO -> CDSR -> dönüşüm
    pds_nauo = {}
    for i, (t, a) in E.items():
        if t == "PRODUCT_DEFINITION_SHAPE":
            d = R(a[2])
            if d is not None and E[d][0] == "NEXT_ASSEMBLY_USAGE_OCCURRENCE":
                pds_nauo[i] = d
    nauo_M = {}
    for i, (t, a) in E.items():
        if t == "CONTEXT_DEPENDENT_SHAPE_REPRESENTATION":
            rel = E[R(a[0])][1]
            idt = R(rel["REPRESENTATION_RELATIONSHIP_WITH_TRANSFORMATION"][0])
            rr = rel["REPRESENTATION_RELATIONSHIP"]
            it1, it2 = (R(x) for x in E[idt][1][2:4])
            M = G.matris(it2) @ np.linalg.inv(G.matris(it1))
            nauo_M[pds_nauo[R(a[1])]] = (M, R(rr[2]), R(rr[3]), it2)
    ornekler = []
    for i, (t, a) in E.items():
        if t == "NEXT_ASSEMBLY_USAGE_OCCURRENCE":
            M, rep1, rep2, yer = nauo_M[i]
            ornekler.append({"nauo": i, "sira": a[0], "ad": a[1],
                             "ust": pd_urun[R(a[3])], "urun": pd_urun[R(a[4])],
                             "pd": R(a[4]), "temsil": pd_temsil[R(a[4])], "M": M,
                             "yerlesim": yer})
    return G, pd_urun, pd_temsil, ornekler
