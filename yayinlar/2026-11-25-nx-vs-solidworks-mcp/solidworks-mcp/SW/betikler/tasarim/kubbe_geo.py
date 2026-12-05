# -*- coding: utf-8 -*-
"""Kubbe (Dış Gövde) analitik modeli: SW'deki unsur zincirinin sayısal eşi.

Dış Gövde = Kontur ekstrüzyonu (y >= Ayrım) ∩ Yan siluet (y <= S(z)) ∩ Kesit (y <= C(x))
           + Sırt Radyusu (S∩C kenarı) + Üst Kenar Radyusları (duvar∩üst yüzler).
SDF: içeride pozitif, dış yüzeye uzaklık (mm). Kabuk iç yüzeyi: SDF = et.
Radyuslar, iki yüzeyin yerel normalleri arasındaki açıyı hesaba katan
"yuvarlatılmış kesişim" bağıntısıyla yaklaşıklanır (90° kenarda tam fillet).
SW çerçevesi: X sağ, Y yukarı (masa normali), Z arka (+) / ön (-).
"""
import math
import numpy as np

TAU = 2.0 * math.pi


# ---------------------------------------------------------------- 2B eğri ilkelleri
class Seg:
    def __init__(self, p, q, n):
        self.p = np.array(p, float); self.q = np.array(q, float)
        n = np.array(n, float); self.n = n / np.linalg.norm(n)   # dış normal (gövdeden uzağa)

    def nearest(self, u, v):
        d = self.q - self.p; L2 = d @ d
        t = np.clip(((u - self.p[0]) * d[0] + (v - self.p[1]) * d[1]) / L2, 0.0, 1.0)
        qu = self.p[0] + t * d[0]; qv = self.p[1] + t * d[1]
        return qu, qv, np.full_like(u, self.n[0]), np.full_like(u, self.n[1])


class Arc:
    """Merkez c, yarıçap r, a0'dan saat tersi sweep kadar. convex=True: gövde dairenin içinde."""
    def __init__(self, c, r, a0, sweep, convex=True):
        self.c = np.array(c, float); self.r = float(r)
        self.a0 = a0 % TAU; self.sw = sweep; self.convex = convex

    def pt(self, a):
        return self.c + self.r * np.array([math.cos(a), math.sin(a)])

    def nearest(self, u, v):
        du = u - self.c[0]; dv = v - self.c[1]
        ang = np.arctan2(dv, du)
        rel = (ang - self.a0) % TAU
        inside = rel <= self.sw
        p0 = self.pt(self.a0); p1 = self.pt(self.a0 + self.sw)
        d0 = (u - p0[0]) ** 2 + (v - p0[1]) ** 2
        d1 = (u - p1[0]) ** 2 + (v - p1[1]) ** 2
        aend = np.where(d0 <= d1, self.a0, self.a0 + self.sw)
        a = np.where(inside, ang, aend)
        cu = np.cos(a); cv = np.sin(a)
        qu = self.c[0] + self.r * cu; qv = self.c[1] + self.r * cv
        s = 1.0 if self.convex else -1.0
        return qu, qv, s * cu, s * cv


class Curve:
    """Teğet sürekli ilkel zinciri. sdf(u,v): gövde tarafı pozitif."""
    def __init__(self, prims):
        self.prims = prims

    def sdf(self, u, v):
        u = np.asarray(u, float); v = np.asarray(v, float)
        best = np.full(u.shape, np.inf); sgn = np.ones(u.shape)
        for pr in self.prims:
            qu, qv, nu, nv = pr.nearest(u, v)
            du = u - qu; dv = v - qv
            d = np.sqrt(du * du + dv * dv)
            out = (du * nu + dv * nv) > 0
            m = d < best
            best = np.where(m, d, best)
            sgn = np.where(m, np.where(out, -1.0, 1.0), sgn)
        return sgn * best


# ---------------------------------------------------------------- tasarım geometrisi kurucuları
def kontur_kur(k):
    """Üstten kontur (x,z): ön yay R_on, köşe yayları R_kose, yan doğrular (açı alfa), arka yay R_arka."""
    zon = k["z_on"]; zar = k["z_arka"]; Rr = k["R_arka"]; Rf = k["R_on"]; Rk = k["R_kose"]
    al = math.radians(k["yan_aci_deg"])
    zcr = zar - Rr; zcf = zon + Rf
    n = np.array([math.cos(al), -math.sin(al)])          # sağ yan doğrunun dış normali (x,z)
    c_line = Rr + n @ np.array([0.0, zcr])                 # n·p = c_line
    Tr = np.array([0.0, zcr]) + Rr * n                     # arka yay teğet noktası (sağ)
    # köşe merkezi K: n·K = c_line - Rk ; |K-Cf| = Rf - Rk  (K.x>0, ön tarafta)
    Cf = np.array([0.0, zcf])
    # K = Cf + (Rf-Rk)*(cos b, sin b); n·K = c_line - Rk -> çöz b
    A = Rf - Rk; rhs = c_line - Rk - n @ Cf
    # n0*cos b + n1*sin b = rhs/A
    R = math.hypot(n[0], n[1]); phi = math.atan2(n[1], n[0])
    b = phi - math.acos(rhs / (A * R))                     # ön-sağ çözüm (b ~ -60°)
    K = Cf + A * np.array([math.cos(b), math.sin(b)])
    Tf = Cf + Rf * np.array([math.cos(b), math.sin(b)])    # ön yay - köşe teğet noktası
    Tk = K + Rk * n                                        # köşe - yan doğru teğet noktası
    m = np.array([-1.0, 1.0])
    prims = [
        Arc(Cf, Rf, math.pi - b, (2 * b - math.pi) % TAU, True),
        Arc(K, Rk, b, (-al - b) % TAU, True),
        Seg(Tk, Tr, n),
        Arc([0.0, zcr], Rr, -al, math.pi + 2 * al, True),
        Seg(Tr * m, Tk * m, n * m),
        Arc(K * m, Rk, math.pi + al, (math.pi - b - (math.pi + al)) % TAU, True),
    ]
    info = dict(Cf=Cf, K=K, Tf=Tf, Tk=Tk, Tr=Tr, zcr=zcr, b_deg=math.degrees(b), c_line=c_line, n=n)
    return Curve(prims), info


def siluet_kur(s):
    """Yan siluet S(z) (z,y): ön doğru -> içbükey yay R_ic -> ön dışbükey R_on (tepe) -> arka dışbükey R_ark (tepe) -> arka yay R_son (düşey uç)."""
    zon = s["z_on"]; Hon = s["H_on"]; a1 = math.radians(s["on_egim_deg"])
    zp = s["z_tepe"]; H = s["H_tepe"]; Rv1 = s["R_on_sirt"]; Rv2 = s["R_arka_sirt"]
    Rc = s["R_ic"]; Rs = s["R_son"]; zend = s["z_son"]
    P0 = np.array([zon, Hon]); dl = np.array([math.cos(a1), math.sin(a1)]); nl = np.array([-math.sin(a1), math.cos(a1)])
    Cv1 = np.array([zp, H - Rv1]); Cv2 = np.array([zp, H - Rv2])
    # içbükey merkez: Cc = P0 + Rc nl + t dl ; |Cc - Cv1| = Rc + Rv1
    B = P0 + Rc * nl - Cv1
    # |B + t dl|^2 = (Rc+Rv1)^2
    bb = 2 * (B @ dl); cc = B @ B - (Rc + Rv1) ** 2
    t = (-bb - math.sqrt(bb * bb - 4 * cc)) / 2   # öndeki (küçük z) çözüm
    Cc = P0 + Rc * nl + t * dl
    T1 = P0 + t * dl
    T2 = Cv1 + Rv1 * (Cc - Cv1) / np.linalg.norm(Cc - Cv1)
    # arka uç yayı: merkez (zend-Rs, yr) ; |Cr - Cv2| = Rv2 - Rs
    dz = zend - Rs - zp
    yr = Cv2[1] + math.sqrt((Rv2 - Rs) ** 2 - dz * dz)
    Cr = np.array([zend - Rs, yr])
    T3 = Cv2 + Rv2 * (Cr - Cv2) / np.linalg.norm(Cr - Cv2)
    T4 = np.array([zend, yr])
    Ptop = np.array([zp, H])
    a_T2 = math.atan2(T2[1] - Cv1[1], T2[0] - Cv1[0])
    a_T3 = math.atan2(T3[1] - Cv2[1], T3[0] - Cv2[0])
    a_T1c = math.atan2(T1[1] - Cc[1], T1[0] - Cc[0]); a_T2c = math.atan2(T2[1] - Cc[1], T2[0] - Cc[0])
    a_T3r = math.atan2(T3[1] - Cr[1], T3[0] - Cr[0])
    zstart = zon - 15.0
    Pst = P0 + (zstart - zon) / math.cos(a1) * dl
    prims = [
        Seg(Pst, T1, nl),
        Arc(Cc, Rc, a_T1c, (a_T2c - a_T1c) % TAU, False),
        Arc(Cv1, Rv1, math.pi / 2, (a_T2 - math.pi / 2) % TAU, True),
        Arc(Cv2, Rv2, a_T3, (math.pi / 2 - a_T3) % TAU, True),
        Arc(Cr, Rs, 0.0, a_T3r % TAU, True),
        # T4'ten aşağı düşey kapanış SW taslağında var, ama z_son > z_arka olduğundan gövdeye değmez: SDF'ye katılmaz
    ]
    info = dict(P0=P0, T1=T1, Cc=Cc, T2=T2, Cv1=Cv1, Ptop=Ptop, Cv2=Cv2, T3=T3, Cr=Cr, T4=T4, Pst=Pst)
    return Curve(prims), info


def kesit_kur(c):
    """Kesit C(x) (x,y): orta yay R_orta (tepe H_kesit, x=0) + yan yaylar R_yan (düşey teğet x=±x_dusey, y=y_dusey)."""
    H = c["H_kesit"]; R2 = c["R_yan"]; xv = c["x_dusey"]; yv = c["y_dusey"]
    R1 = kesit_yay_coz(H, R2, xv, yv)          # teğetlikten tam değer (json'daki R_orta yuvarlatılmış olabilir)
    if abs(R1 - c.get("R_orta", R1)) > 0.01:
        raise ValueError("R_orta teğetlikle uyuşmuyor: %.4f / %.4f" % (c["R_orta"], R1))
    C1 = np.array([0.0, H - R1]); C2 = np.array([xv - R2, yv])
    d = np.linalg.norm(C2 - C1)
    if abs(d - (R1 - R2)) > 1e-6:
        raise ValueError("kesit yayları teğet değil: |C2-C1|=%.4f, R1-R2=%.4f" % (d, R1 - R2))
    T = C1 + R1 * (C2 - C1) / d
    aT = math.atan2(T[1] - C1[1], T[0] - C1[0])
    aT2 = math.atan2(T[1] - C2[1], T[0] - C2[0])
    m = np.array([-1.0, 1.0])
    prims = [
        Arc(C1, R1, aT, math.pi - 2 * aT, True),
        Arc(C2, R2, 0.0, aT2, True),
        Arc(C2 * m, R2, math.pi - aT2, aT2, True),
        # x=±x_dusey düşey kapanışlar taslakta var; x_dusey > kontur yarı genişliği olduğundan gövdeye değmez
    ]
    return Curve(prims), dict(C1=C1, C2=C2, T=T)


def kesit_yay_coz(H, R2, xv, yv):
    """Orta yay yarıçapını teğetlikten çöz: |(xv-R2, yv) - (0, H-R1)| = R1 - R2."""
    a = xv - R2; bq = yv - H
    # a^2 + (bq + R1)^2 = (R1 - R2)^2 -> a^2 + bq^2 + 2 bq R1 = R2^2 - 2 R2 R1
    return (R2 * R2 - a * a - bq * bq) / (2 * bq + 2 * R2)


# ---------------------------------------------------------------- yuvarlatılmış kesişim
def round_int(a, na, b, nb, R):
    """a,b: içte pozitif uzaklıklar; na,nb: içe bakan birim normaller (…,3); R: radyus."""
    k = np.clip(np.sum(na * nb, axis=-1), -0.999999, 0.999999)
    den = 1.0 - k * k
    al = ((R - a) - k * (R - b)) / den
    be = ((R - b) - k * (R - a)) / den
    d2 = al * al + be * be + 2 * al * be * k
    zone = (al > 0) & (be > 0) & (k < 0.9995)
    return np.where(zone, R - np.sqrt(np.maximum(d2, 0.0)), np.minimum(a, b))


class Kubbe:
    def __init__(self, olc):
        g = olc["kubbe"]
        self.g = g
        self.kontur, self.kinfo = kontur_kur(g["kontur"])
        self.siluet, self.sinfo = siluet_kur(g["siluet"])
        self.kesit, self.cinfo = kesit_kur(g["kesit"])
        self.R_sirt = g["radyuslar"]["R_sirt"]
        self.R_kenar = g["radyuslar"]["R_ust_kenar"]
        self.y_ayrim = g["y_ayrim"]
        self.h = 1e-3

    # ayrı yüzey uzaklıkları ve içe normaller
    def _a(self, x, y, z):
        return self.kontur.sdf(x, z)

    def _b(self, x, y, z):
        return self.siluet.sdf(z, y)

    def _c(self, x, y, z):
        return self.kesit.sdf(x, y)

    def _grad(self, f, x, y, z, h=None):
        h = self.h if h is None else h
        gx = (f(x + h, y, z) - f(x - h, y, z)) / (2 * h)
        gy = (f(x, y + h, z) - f(x, y - h, z)) / (2 * h)
        gz = (f(x, y, z + h) - f(x, y, z - h)) / (2 * h)
        g = np.stack([gx, gy, gz], axis=-1)
        n = np.linalg.norm(g, axis=-1, keepdims=True)
        return g / np.maximum(n, 1e-12)

    def _bc(self, x, y, z):
        b = self._b(x, y, z); c = self._c(x, y, z)
        nb = self._grad(self._b, x, y, z); nc = self._grad(self._c, x, y, z)
        r = round_int(b, nb, c, nc, self.R_sirt)
        # Sırt radyusu yalnız S ile C gerçekten kesişiyorsa (kenar varsa) uygulanır:
        # doğrusallaştırılmış köşe noktası c0'da iki yüzey de ~0 olmalı; değilse (S, C'nin altında, kenar yok) min(b, c).
        k = np.clip(np.sum(nb * nc, axis=-1), -0.999999, 0.999999)
        lam = (b - k * c) / (1 - k * k); mu = (c - k * b) / (1 - k * k)
        v = lam[..., None] * nb + mu[..., None] * nc
        c0x = x - v[..., 0]; c0y = y - v[..., 1]; c0z = z - v[..., 2]
        hata = np.maximum(np.abs(self._b(c0x, c0y, c0z)), np.abs(self._c(c0x, c0y, c0z)))
        gecerli = (hata <= 0.5 * np.linalg.norm(v, axis=-1) + 0.3) & (self._a(c0x, c0y, c0z) >= 0.0)   # kenar kontur içinde olmalı
        return np.where(gecerli, r, np.minimum(b, c))

    def sdf(self, x, y, z):
        """Dış yüzeye işaretli uzaklık (alt açık yüz hariç). İçeride pozitif."""
        x = np.asarray(x, float); y = np.asarray(y, float); z = np.asarray(z, float)
        x, y, z = np.broadcast_arrays(x, y, z)
        a = self._a(x, y, z); na = self._grad(self._a, x, y, z)
        bc = self._bc(x, y, z); nbc = self._grad(self._bc, x, y, z)
        return round_int(a, na, bc, nbc, self.R_kenar)

    def yukseklik(self, x, z, t=0.0, ylo=None, yhi=60.0, it=40):
        """(x,z) düşeyinde en üst SDF=t noktasının y'si (t=0 dış, t=et iç). Yoksa nan."""
        x = np.asarray(x, float); z = np.asarray(z, float)
        x, z = np.broadcast_arrays(x, z)
        lo = np.full(x.shape, self.y_ayrim if ylo is None else ylo); hi = np.full(x.shape, yhi)
        ok = self.sdf(x, lo, z) > t
        for _ in range(it):
            mid = 0.5 * (lo + hi)
            f = self.sdf(x, mid, z) > t
            lo = np.where(f, mid, lo); hi = np.where(f, hi, mid)
        return np.where(ok, 0.5 * (lo + hi), np.nan)


# ---------------------------------------------------------------- sırt radyusunun tam eşi (sürüm 2; sürüm 3.1: R = R_sirt, lider S13)
def _ofset_noktalari(prims, d, ds=0.04):
    """2B ilkelleri ds aralıkla örnekle, iç normal yönünde d kadar ötele."""
    pts = []
    for pr in prims:
        if isinstance(pr, Seg):
            L = np.linalg.norm(pr.q - pr.p); n = max(2, int(L / ds) + 1)
            t = np.linspace(0, 1, n)[:, None]; q = pr.p + t * (pr.q - pr.p)
            pts.append(q - d * pr.n)
        else:
            n = max(2, int(abs(pr.sw) * pr.r / ds) + 1)
            a = pr.a0 + np.linspace(0, pr.sw, n)
            u = np.c_[np.cos(a), np.sin(a)]; q = pr.c + pr.r * u
            nout = u if pr.convex else -u
            pts.append(q - d * nout)
    return np.vstack(pts)


class SirtTam:
    """Sırt radyusunun (R = kubbe.R_sirt; sürüm 3.1: 7.5) SW'deki yuvarlanan top eşi: E = {b >= R, c >= R} kümesinin R ile genişletilmesi (morfolojik açma).
    Yalnız duvardan uzak bölgede geçerli (kontur iç ofseti >= R_kenar + 2): duvar ve R6 etkisi yoktur.
    Kaynak yöntem: denetci_mekanik.py A2 (denetçi betiği). sdf: içte pozitif."""
    def __init__(self, kubbe, x_aralik, z_aralik, ds=0.05):
        from scipy.spatial import cKDTree
        R = kubbe.R_sirt; self.K = kubbe; self.R = R
        x0, x1 = x_aralik[0] - R - 0.5, x_aralik[1] + R + 0.5
        z0, z1 = z_aralik[0] - R - 0.5, z_aralik[1] + R + 0.5
        self.x_aralik = x_aralik; self.z_aralik = z_aralik
        si = kubbe.sinfo; kp = kubbe.g["kesit"]
        S_ek = [Seg(si["T4"], [si["T4"][0], -20.0], [1.0, 0.0])]
        xv, yv = kp["x_dusey"], kp["y_dusey"]
        C_ek = [Seg([xv, yv], [xv, -20.0], [1.0, 0.0]), Seg([-xv, -20.0], [-xv, yv], [-1.0, 0.0])]
        Sb = _ofset_noktalari(kubbe.siluet.prims + S_ek, R)
        Cc = _ofset_noktalari(kubbe.kesit.prims + C_ek, R)
        Sb = Sb[(Sb[:, 0] >= z0) & (Sb[:, 0] <= z1)]
        Cc = Cc[(Cc[:, 0] >= x0) & (Cc[:, 0] <= x1)]
        xs = np.arange(x0, x1 + 1e-9, ds); zs = np.arange(z0, z1 + 1e-9, ds)
        Xb = np.repeat(xs, len(Sb)); Zb = np.tile(Sb[:, 0], len(xs)); Yb = np.tile(Sb[:, 1], len(xs))
        mb = kubbe.kesit.sdf(Xb, Yb) >= R - 1e-6
        Zc = np.repeat(zs, len(Cc)); Xc = np.tile(Cc[:, 0], len(zs)); Yc = np.tile(Cc[:, 1], len(zs))
        mc = kubbe.siluet.sdf(Zc, Yc) >= R - 1e-6
        self.tree = cKDTree(np.vstack([np.c_[Xb[mb], Yb[mb], Zb[mb]], np.c_[Xc[mc], Yc[mc], Zc[mc]]]))

    def sdf(self, x, y, z):
        x, y, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float), np.asarray(z, float))
        d, _ = self.tree.query(np.c_[x.ravel(), y.ravel(), z.ravel()]); d = d.reshape(x.shape)
        b = self.K.siluet.sdf(z, y); c = self.K.kesit.sdf(x, y)
        ic = (b >= self.R) & (c >= self.R)
        return np.minimum(np.where(ic, self.R + d, self.R - d), self.K.kontur.sdf(x, z))

    def yukseklik(self, x, z, t=0.0, ylo=12.0, yhi=50.0, it=36):
        x = np.asarray(x, float); z = np.asarray(z, float); x, z = np.broadcast_arrays(x, z)
        lo = np.full(x.shape, ylo); hi = np.full(x.shape, yhi)
        for _ in range(it):
            m = 0.5 * (lo + hi); f = self.sdf(x, m, z) > t
            lo = np.where(f, m, lo); hi = np.where(f, hi, m)
        return 0.5 * (lo + hi)


R12Tam = SirtTam   # geriye uyum (sürüm 2/3 adı; R artık json R_sirt)
