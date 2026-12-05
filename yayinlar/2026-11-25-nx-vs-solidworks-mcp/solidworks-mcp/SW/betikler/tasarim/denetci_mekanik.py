# -*- coding: utf-8 -*-
"""Bağımsız mekanik uyum / kinematik denetimi (denetçi betiği; şartnameyi DEĞİŞTİRMEZ, dosya yazmaz).
Çalıştır: python -I denetci_mekanik.py
Girdi: 02 Tasarım\\olculer.json, 01 Analiz\\pcb_geometri.json, kubbe_geo.py (yalnız 2B eğri uzaklıkları için).

Bölümler
 A. Kubbe modeli sadakati
    A1  Sırt kenarı (S∩C) nerede bitiyor; R12 radyus duvara taşıyor mu
    A2  Menteşe bölgesinde R12'nin TAM (yuvarlanan top = morfolojik açma) eşi ile kubbe_geo karşılaştırması
    A3  denetle.py 'Kabuk et 1.82' en ince noktasının yeri
 B. Kinematik
    B1  Tekerlek saplamasının EC10E'ye eksenel takılabilirliği (kart çentiği)
    B2  Orta tık: saplama göbek içinde ne kadar eğilebilir → SW3 ucu ne kadar inebilir
    B3  Tekerlek eksenel boşluğu
    B4  Eğik aksta uç ucunun SW3 gövdesine oturduğu iniş
    B5  Ana tuş: yukarı yönde serbest dönme (üst dur var mı)
    B6  Yan tuş kolu ağırlık merkezi, dinlenme konumu, kuvvet oranı
    B7  D2F aşırı hareket (OT) payı
    B8  Tuş alt yüzü–EC10E: dönme z-kayması ve eğim dahil Öklid boşluğu
    B9  Pim takma yolları (ana tuş, yan tuş)
    B10 Insert çevresi et (ısıl insert dış çapıyla)
    B11 Saplama D yüzü ölçüsü tutarlılığı
"""
import json, math, importlib.util, sys
import numpy as np
from scipy.spatial import cKDTree

sys.stdout.reconfigure(encoding="utf-8")
KOK = r"C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma"
spec = importlib.util.spec_from_file_location("kubbe_geo", KOK + r"\03 Betikler\tasarim\kubbe_geo.py")
kg = importlib.util.module_from_spec(spec); spec.loader.exec_module(kg)
O = json.load(open(KOK + r"\02 Tasarım\olculer.json", encoding="utf-8"))
P = json.load(open(KOK + r"\01 Analiz\pcb_geometri.json", encoding="utf-8"))
K = kg.Kubbe(O)
H = 5.85
def g2s(p): return np.array([p[0] - 39.370, p[2] + H, -(p[1] + 45.593)])
BIL = {}
for b in P["bilesenler"]:
    g = b.get("govde_kutu_pinsiz", b["global_kutu"]); a = g2s(g["min"]); c = g2s(g["max"])
    BIL[b["ad"]] = (np.minimum(a, c), np.maximum(a, c))
    if "plunger" in b:
        a = g2s(b["plunger"]["kutu_min"]); c = g2s(b["plunger"]["kutu_max"])
        BIL[b["ad"] + "_pl"] = (np.minimum(a, c), np.maximum(a, c))
def p(*a): print(*a)
def baslik(t): print("\n" + "=" * 8 + " " + t)

b_ = lambda z, y: K.siluet.sdf(np.asarray(z, float), np.asarray(y, float))
c_ = lambda x, y: K.kesit.sdf(np.asarray(x, float), np.asarray(y, float))
a_ = lambda x, z: K.kontur.sdf(np.asarray(x, float), np.asarray(z, float))

def kok(f, lo, hi, it=60):
    flo = f(lo)
    for _ in range(it):
        m = 0.5 * (lo + hi); fm = f(m)
        if (fm > 0) == (flo > 0): lo, flo = m, fm
        else: hi = m
    return 0.5 * (lo + hi)

# ============================================================ A1
baslik("A1 Sırt kenarı S∩C ve R12 duvara taşma")
Sx0 = lambda z: kok(lambda y: float(b_(z, y)), 0.0, 60.0)
Cy = lambda x: kok(lambda y: float(c_(x, y)), 0.0, 60.0)
def W(z):  # kontur yarı genişliği (x>0)
    return kok(lambda x: float(a_(x, z)), 0.0, 40.0)
satir = []
for z in np.arange(-40, 72.1, 2.0):
    ys = Sx0(z)
    if Cy(0.0) <= ys:
        continue
    if Cy(32.9) >= ys:
        satir.append((z, ys, None, W(z), None)); continue
    xe = kok(lambda x: Cy(x) - ys, 0.0, 32.9)
    # normaller
    h = 1e-4
    nS = np.array([0.0, (b_(z, ys + h) - b_(z, ys - h)) / (2 * h), (b_(z + h, ys) - b_(z - h, ys)) / (2 * h)]); nS /= np.linalg.norm(nS)
    nC = np.array([(c_(xe + h, ys) - c_(xe - h, ys)) / (2 * h), (c_(xe, ys + h) - c_(xe, ys - h)) / (2 * h), 0.0]); nC /= np.linalg.norm(nC)
    phi = math.acos(float(np.clip(nS @ nC, -1, 1)))
    geri = 12 * math.tan(phi / 2)
    satir.append((z, ys, xe, W(z), geri))
p("  z     S(z)    x_kenar  W(z)   W-x   R12 geri çekilme (her yüzde)")
for z, ys, xe, w, g in satir:
    if xe is None:
        p("%6.1f %6.2f   kenar yok (C(32.9) >= S)  W %.2f" % (z, ys, w)); continue
    p("%6.1f %6.2f   %6.2f  %6.2f  %5.2f  %5.2f %s" % (z, ys, xe, w, w - xe, g, "  <-- radyus duvarı aşar" if g > (w - xe) else ""))

# ============================================================ A2 tam R12 (morfolojik açma) menteşe bölgesinde
baslik("A2 Menteşe bölgesi: kubbe_geo yaklaşığı ↔ tam yuvarlanan-top R12")
R12 = O["kubbe"]["radyuslar"]["R_sirt"]
def ofset_noktalari(curve, d, ekler, ds=0.04):
    """curve primitiflerini ds aralıkla örnekle, iç normal yönünde d kadar ötele (2B)."""
    pts = []
    for pr in curve.prims + ekler:
        if isinstance(pr, kg.Seg):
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
si = K.sinfo
S_ek = [kg.Seg(si["T4"], [si["T4"][0], -20.0], [1.0, 0.0])]          # arka düşey kapanış (gövdeye değmez, ofset için)
C_ek = [kg.Seg([33.0, 21.0], [33.0, -20.0], [1.0, 0.0]), kg.Seg([-33.0, -20.0], [-33.0, 21.0], [-1.0, 0.0])]
Sb = ofset_noktalari(K.siluet, R12, S_ek)          # (z, y)
Cc = ofset_noktalari(K.kesit, R12, C_ek)           # (x, y)
XR = (-6.0, 46.0); ZR = (-6.0, 50.0); ds3 = 0.05
Sb = Sb[(Sb[:, 0] >= ZR[0]) & (Sb[:, 0] <= ZR[1])]
Cc = Cc[(Cc[:, 0] >= XR[0]) & (Cc[:, 0] <= XR[1])]
xs = np.arange(XR[0], XR[1] + 1e-9, ds3); zs = np.arange(ZR[0], ZR[1] + 1e-9, ds3)
# Pb: (x, y', z')   koşul c(x,y') >= 12
Xb = np.repeat(xs, len(Sb)); Zb = np.tile(Sb[:, 0], len(xs)); Yb = np.tile(Sb[:, 1], len(xs))
mb = c_(Xb, Yb) >= R12 - 1e-6
Pb = np.c_[Xb[mb], Yb[mb], Zb[mb]]
Zc = np.repeat(zs, len(Cc)); Xc = np.tile(Cc[:, 0], len(zs)); Yc = np.tile(Cc[:, 1], len(zs))
mc = b_(Zc, Yc) >= R12 - 1e-6
Pc = np.c_[Xc[mc], Yc[mc], Zc[mc]]
TR = cKDTree(np.vstack([Pb, Pc]))
p("  ∂E12 nokta bulutu: %d + %d nokta" % (len(Pb), len(Pc)))
def dE12(x, y, z):
    d, _ = TR.query(np.c_[np.ravel(x), np.ravel(y), np.ravel(z)]); return d.reshape(np.shape(x))
def y_tam(x, z, t):
    """(x,z) düşeyinde tam R12 gövdesinin SDF=t yüzeyi: dE12 = 12 - t (üstten)."""
    x = np.asarray(x, float); z = np.asarray(z, float)
    lo = np.full(x.shape, 15.0); hi = np.full(x.shape, 50.0)
    for _ in range(40):
        m = 0.5 * (lo + hi); ic = dE12(x, m, z) < (R12 - t)
        lo = np.where(ic, m, lo); hi = np.where(ic, hi, m)
    return 0.5 * (lo + hi)
# genel hata haritası (duvar R6 etkisinden uzak bölge: kontur iç ofseti >= 8)
gx, gz = np.meshgrid(np.arange(0, 30.01, 0.5), np.arange(0, 44.01, 0.5)); gx = gx.ravel(); gz = gz.ravel()
uz = a_(gx, gz) >= 8.0; gx = gx[uz]; gz = gz[uz]
for t, ad in ((0.0, "dış"), (2.0, "kabuk iç (2.0)"), (1.6, "tuş iç (1.6)")):
    ym = K.yukseklik(gx, gz, t); yt = y_tam(gx, gz, t); f = ym - yt
    i = int(np.nanargmax(f)); j = int(np.nanargmin(f))
    p("  %-15s model−tam: en büyük +%.3f (x %.1f z %.1f), en küçük %.3f (x %.1f z %.1f)" % (ad, f[i], gx[i], gz[i], f[j], gx[j], gz[j]))
TH = 1.2 / (18.0 - O["tus"]["nub"]["z"])
def izg(x0, x1, z0, z1, n=9):
    X, Z = np.meshgrid(np.linspace(x0, x1, n), np.linspace(z0, z1, n)); return X.ravel(), Z.ravel()
mk = O["ust_kabuk"]["mentese_kulaklari"]; tk = O["tus"]["mentese"]["tus_kulaklari"]
p("  Denetim                                         model     tam      hedef")
for i, k in enumerate(mk):
    X, Z = izg(k["x"][0], k["x"][1], k["on_parca"]["z"][0], k["on_parca"]["z"][1])
    inis = TH * (18.0 - Z)
    vm = float(np.nanmin(K.yukseklik(X, Z, 1.6) - inis)) - k["on_parca"]["y"][1]
    vt = float(np.nanmin(y_tam(X, Z, 1.6) - inis)) - k["on_parca"]["y"][1]
    p("  Kabuk kulağı %d ön parça – tuş altı (tam strok)   %.3f    %.3f    >=0.5" % (i + 1, vm, vt))
    X, Z = izg(k["x"][0], k["x"][1], k["arka_parca"]["z"][0], k["arka_parca"]["z"][1]); u = k["arka_parca"]["y"][1]
    p("  Kabuk kulağı %d arka üst – dış yüz                 %.3f    %.3f    >=0.4" % (i + 1, float(np.nanmin(K.yukseklik(X, Z, 0.0))) - u, float(np.nanmin(y_tam(X, Z, 0.0))) - u))
    p("  Kabuk kulağı %d arka üst – iç yüz (kaynaşma)       %.3f    %.3f    >=0.3" % (i + 1, u - float(np.nanmax(K.yukseklik(X, Z, 2.0))), u - float(np.nanmax(y_tam(X, Z, 2.0)))))
for i, k in enumerate(tk):
    X, Z = izg(k["x"][0], k["x"][1], k["z"][0], k["z"][1]); u = k["y"][1]
    p("  Tuş kulağı %d üst – dış yüz                        %.3f    %.3f    >=0.4" % (i + 1, float(np.nanmin(K.yukseklik(X, Z, 0.0))) - u, float(np.nanmin(y_tam(X, Z, 0.0))) - u))
    p("  Tuş kulağı %d üst – iç yüz (kaynaşma)              %.3f    %.3f    >=0.3" % (i + 1, u - float(np.nanmax(K.yukseklik(X, Z, 1.6))), u - float(np.nanmax(y_tam(X, Z, 1.6)))))

# ============================================================ A3
baslik("A3 'Kabuk et 1.82' (z=0 kesiti) en ince yer")
from scipy import ndimage
adim = 0.1
u = np.arange(-34, 34 + 1e-9, adim); v = np.arange(2.4, 42, adim); U, V = np.meshgrid(u, v)
S = K.sdf(U, V, np.zeros_like(U))
lab, _ = ndimage.label(S <= 0); kenar = set(np.unique(np.concatenate([lab[-1, :], lab[:, 0], lab[:, -1]]))) - {0}
ic_ = ~np.isin(lab, list(kenar))
sinir = ic_ & ~(np.roll(ic_, 1, 0) & np.roll(ic_, -1, 0) & np.roll(ic_, 1, 1) & np.roll(ic_, -1, 1)); sinir[0, :] = False
bos = S >= 2.0
tr = cKDTree(np.c_[U[bos], V[bos]]); dd, _ = tr.query(np.c_[U[sinir], V[sinir]])
i = int(np.argmin(dd)); q = np.c_[U[sinir], V[sinir]][i]
p("  en ince 2B et %.3f (ızgara %.1f) — dış nokta x %.2f y %.2f" % (dd[i] + adim / 2, adim, q[0], q[1]))
p("  (SW kabuğu her yerde 2.0 yapar; fark modelin SDF'inin uzaklık olmadığı yeri gösterir: orada model iç yüzeyi gerçekten ~%.2f yüksek)" % (2.0 - dd[i] - adim / 2))

# ============================================================ B1 tekerlek takılabilirliği
baslik("B1 Tekerlek saplamasının EC10E göbeğine eksenel takılması")
tek = O["tekerlek"]; ax = {a["ad"]: a for a in tek["aks"]}
sap = ax["Encoder Saplaması"]; gob = O["pcb_sw"]["ec10e"]["gobek_x"]; cent = O["pcb_sw"]["kart"]["centik"]
sokma = gob[1] - sap["x"][0]
tek_sag0 = tek["genislik"] / 2
yol_gerek = sokma                          # tekerlek +x'ten -x'e bu kadar kaymalı
bos_x = cent["x"][1] - tek_sag0             # çentikte sağa kayma payı
sw3 = BIL["SW3"]
p("  saplama göbeğe sokma boyu %.2f → takarken tekerlek sağ yüzü x %.2f'den başlar" % (sokma, tek_sag0 + yol_gerek))
p("  kart çentiği yan kenarı x %.2f, SW3 gövdesi x %.2f → tekerlek ancak %.2f sağa kayabilir" % (cent["x"][1], sw3[0][0], bos_x))
yc, zc, R = tek["merkez"][1], tek["merkez"][2], tek["cap"] / 2
dz = math.sqrt(R * R - (H + 1.595 - yc) ** 2)
p("  tekerleğin kart üstü (y %.3f) altında kalan kısmı z %.2f … %.2f; çentik z %.2f … %.2f → tamamı kart çentiği içinde, kartla çakışır"
  % (H + 1.595, zc - dz, zc + dz, cent["z"][0], cent["z"][1]))
e1 = 1.0; kol1 = (0.0 + (sokma - e1)) - gob[1]
p("  açık: %.2f mm (sokma %.2f > pay %.2f). Eğik sokma: 0.1 çap boşlukla %.1f mm sokmada en çok %.3f rad → tekerlek merkezi %.2f kalkar; gereken ≥ %.2f (kart üstü) / ≥ %.2f (SW3 gövde üstü)"
  % (yol_gerek - bos_x, yol_gerek, bos_x, e1, 0.1 / e1, 0.1 / e1 * kol1, (H + 1.595) - (yc - R), sw3[1][1] - (yc - R)))

# ============================================================ B2 orta tık eğilmesi
baslik("B2 Orta tık: saplamanın göbek içinde eğilmesi")
D_delik = O["pcb_sw"]["ec10e"]["ic_delik_cap"]; d_sap = sap["cap"]
L = sokma
alfa = math.asin((D_delik * 1.0) / math.hypot(d_sap, L)) - math.atan2(d_sap, L)   # d cos a + L sin a = D
pivot_x = gob[1] - L / 2
pl3 = g2s([50.80, -27.975, 7.595])
kol = pl3[0] - pivot_x
need_act = 0.2 + 0.5; need_dur = 1.2
p("  delik Ø%.2f, saplama Ø%.2f, sokma %.2f → en büyük eğilme %.4f rad (%.2f°)" % (D_delik, d_sap, L, alfa, math.degrees(alfa)))
p("  dönme merkezi ≈ x %.2f, SW3 plunger x %.2f → kol %.2f → uçta en çok iniş %.3f mm" % (pivot_x, pl3[0], kol, alfa * kol))
p("  gereken: tetik için 0.2 boşluk + PT ≤0.5 = %.2f; tasarım durdurucusu %.2f → eğilme gereği %.4f / %.4f rad" % (need_act, need_dur, need_act / kol, need_dur / kol))
for Ls in (2.0, 2.5, 3.0):
    p("    sokma %.1f ile 1.2 iniş için gereken çap boşluğu ≈ %.3f (saplama ≤ Ø%.2f)" % (Ls, need_dur / (pl3[0] - (gob[1] - Ls / 2)) * Ls, D_delik - need_dur / (pl3[0] - (gob[1] - Ls / 2)) * Ls))

# ============================================================ B3 eksenel boşluk
baslik("B3 Tekerlek eksenel boşluğu")
AS = O["ust_kabuk"]["aski"]; uc = ax["Orta Tık Ucu"]; omz = ax["Askı Aksı"]
pl3b = BIL["SW3_pl"]
sag = AS["x"][0] - tek["genislik"] / 2
sol = -tek["genislik"] / 2 - gob[1]
p("  +x yönü: tekerlek sağ yüzü → askı %.2f; -x yönü: tekerlek sol yüzü → göbek ucu %.2f (başka dayanak yok: Ø3/Ø1.6 omzu askının %.2f sağında, -x'te dayanmaz)" % (sag, sol, omz["x"][1] - AS["x"][1]))
p("  SW3 plunger x %.2f … %.2f; uç x %.2f … %.2f → uç plunger'dan tamamen çıkması için -x kayma %.2f (mevcut boşluk %.2f)" % (pl3b[0][0], pl3b[1][0], uc["x"][0], uc["x"][1], uc["x"][1] - pl3b[0][0], sol))
p("  -x %.2f kaymada Ø3 bölümü x %.2f … %.2f, askı x %.2f … %.2f → askıdan çıkar mı: %s" % (sol, omz["x"][0] - sol, omz["x"][1] - sol, AS["x"][0], AS["x"][1], omz["x"][1] - sol < AS["x"][0]))

# ============================================================ B4 eğik uç
baslik("B4 Eğik aksta uç ucunun SW3 gövdesine oturması")
x_uc = uc["x"][1]
oran = (x_uc - pivot_x) / (pl3[0] - pivot_x)
p("  uç ucu x %.2f önce oturur: plunger hizasında iniş %.3f (1.2 değil), plunger basılması %.3f" % (x_uc, 1.2 / oran, 1.2 / oran - 0.2))
p("  denetle.py bunu paralel öteleme sayıyor (1.2 inişte tüm uç aynı anda oturur)")

# ============================================================ B5 ana tuş üst dur
baslik("B5 Ana tuş yukarı dönmesi (üst dur)")
ZH, YH = 18.0, O["tus"]["mentese"]["y"]
tc = O["tus"]["cizgi"]; pen = O["ust_kabuk"]["tus_pencereleri"]
xx = np.linspace(tc["ic_x"], 26.0, 40)
yo = K.yukseklik(xx, np.full_like(xx, tc["arka_z"]), 0.0); yi = K.yukseklik(xx, np.full_like(xx, tc["arka_z"]), 1.6)
best = 9
for y0 in np.r_[yo, yi]:
    dz_, dy_ = tc["arka_z"] - ZH, y0 - YH
    for phi in np.linspace(0, 0.3, 3001):
        zn = ZH + dz_ * math.cos(phi) + dy_ * math.sin(phi)   # ön yukarı (−θ) dönüşte arka kenar geriye
        if zn >= pen["arka_z"]:
            best = min(best, phi); break
z_on = -44.6
p("  tuş arka kenarı (z %.2f) pencere arka kenarına (z %.2f) %.3f rad dönmede değer → ön uç %.2f mm kalkar" % (tc["arka_z"], pen["arka_z"], best, best * (ZH - z_on)))
p("  Başka yukarı dur yok (D2F yayı yalnız temas varken iter; boşluk 0.2). Fare kaldırılınca/ters çevrilince tuş serbest.")

# ============================================================ B6 yan tuş kolu
baslik("B6 Yan tuş kolu: ağırlık merkezi, dinlenme konumu, oran")
Y = O["yan_tus"]; piv = np.array(Y["pivot_xy"]); ks = Y["kesit_xy"]; zl = Y["z_yerel"]
parc = []
r = ks["gobek"]["R"]; parc.append((math.pi * (r * r - 1.0), piv, zl["gobek_baglanti"][1] - zl["gobek_baglanti"][0]))
for kut, zr in ((ks["baglanti"], zl["gobek_baglanti"]), (ks["ped"], zl["ped"]), (Y["kol"], zl["kol"]), (Y["durdurucu"], Y["durdurucu"]["z_yerel"])):
    A = (kut["x"][1] - kut["x"][0]) * (kut["y"][1] - kut["y"][0]); c = np.array([sum(kut["x"]) / 2, sum(kut["y"]) / 2])
    parc.append((A, c, zr[1] - zr[0]))
V = sum(A * l for A, c, l in parc); G = sum(A * l * c for A, c, l in parc) / V
rel = G - piv
p("  hacim ≈ %.0f mm³, ağırlık merkezi pivota göre (dx %.2f, dy %.2f)" % (V, rel[0], rel[1]))
p("  yerçekimi torku: dx<0 → kol ucu YUKARI, ped DIŞA/AŞAĞI döner (basma yönünün tersi)" if rel[0] < 0 else "  yerçekimi kol ucunu aşağı (basma yönü) iter")
# ped alt kenarı – pencere alt kenarı: duvar bölgesindeki ped noktası
for o in Y["ornekler"]:
    Wy = o["W_y21"]; xd = -(Wy - 2.2)       # duvar iç yüzü yaklaşık
    pts_x = np.linspace(-Wy, xd, 5)
    phi = min(0.35 / abs(x - piv[0]) for x in pts_x)
    p("  %s: ped alt kenarı pencere alt kenarına %.3f rad'da değer → kol nubu %.2f yükselir (boşluk 0.2 → %.2f), ped %.2f fazla dışarı (çıkıntı %.2f → %.2f)"
      % (o["ad"], phi, phi * (Y["nub"]["x"] - piv[0]), 0.2 + phi * (Y["nub"]["x"] - piv[0]), phi * (21 - piv[1]), o["cikinti"], o["cikinti"] + phi * (21 - piv[1])))
oran = (21.0 - piv[1]) / (Y["nub"]["x"] - piv[0])
p("  kuvvet oranı (ped y 21'de yatay itme → plunger): %.3f ; D2F OF ≤1.47 N için başparmak ≤ %.2f N" % (oran, 1.47 / oran))
sw5 = BIL["SW5"]; dur = Y["durdurucu"]
p("  kol durdurucusu x %.2f … %.2f, SW5 gövde x %.2f … %.2f → kenar payı %.2f (D2F genel tolerans ±0.4)" % (dur["x"][0], dur["x"][1], sw5[0][0], sw5[1][0], dur["x"][0] - sw5[0][0]))

# ============================================================ B7 D2F OT
baslik("B7 D2F aşırı hareket")
pl_ust = 6.0   # montaj düzleminden (STEP)
for OP in (5.2, 5.5, 5.8):
    sinir = OP - 0.25
    p("  OP %.1f (±0.3): OT min 0.25 ile güvenli alt sınır %.2f; durdurucu plunger'ı %.2f'ye indirir → aşım %.2f" % (OP, sinir, pl_ust - 1.0, sinir - (pl_ust - 1.0)))
p("  denetle.py 'OT payı 0.5' kullanıyor (araştırma: Omron değeri OT ≥ 0.25 esas)")

# ============================================================ B8 tuş–EC10E
baslik("B8 Sol tuş alt yüzü – EC10E (dönme dahil, 3B)")
mn, mx = BIL["Encoder1"]
th = TH
xs_ = np.linspace(-mn[0] * 0 + mn[0], mx[0], 25); xs_ = xs_[np.abs(xs_) >= tc["ic_x"]]
zs_ = np.linspace(mn[2] - 3, mx[2] + 3, 200)
X, Z = np.meshgrid(xs_, zs_); X = X.ravel(); Z = Z.ravel()
Yi = K.yukseklik(X, Z, 1.6)
# tam strok dönmesi: (z,y) → menteşe etrafında ön aşağı
dz_ = Z - ZH; dy_ = Yi - YH
Zr = ZH + dz_ * math.cos(th) - dy_ * math.sin(th); Yr = YH + dz_ * math.sin(th) + dy_ * math.cos(th)   # ön aşağı
# kutu üst yüzüne 3B uzaklık
dxk = np.maximum(0, np.maximum(mn[0] - X, X - mx[0])); dzk = np.maximum(0, np.maximum(mn[2] - Zr, Zr - mx[2])); dyk = np.maximum(0, Yr - mx[1])
dd = np.sqrt(dxk ** 2 + dzk ** 2 + dyk ** 2)
p("  3B en küçük boşluk %.3f (denetle.py düşey 0.647)" % float(np.nanmin(dd)))

# ============================================================ B9 pim yolları
baslik("B9 Pim takma yolları")
yp = O["ust_kabuk"]["yan_pim"]; L_yan = yp["z"][1] - yp["z"][0]
z_bas = yp["z"][0] - L_yan
r_p = 0.875
ok = []
for z in np.linspace(z_bas, yp["z"][0], 60):
    w = W(z); ok.append((z, w - 2.0 - (26.0 + r_p)))
zmin = min(ok, key=lambda e: e[1])
p("  yan pim %.1f mm: önden itmek için başlangıç z %.2f … %.2f (x −26, y 14)" % (L_yan, z_bas, yp["z"][0]))
p("  bu yol boyunca kabuk iç duvarına en az pay %.2f (z %.1f); negatifse pim düz duramaz" % (zmin[1], zmin[0]))
kul = [k for k in O["ust_kabuk"]["insert_kuleleri"] if k["merkez_xz"][0] < 0 and k["merkez_xz"][1] < 0][0]
p("  sol-ön kule üstü y %.3f, pim alt y %.3f → pay %.3f (kule x %.2f … %.2f pim x %.2f … %.2f ile örtüşür)" % (kul["y"][1], 14 - r_p, 14 - r_p - kul["y"][1], kul["merkez_xz"][0] - 3, kul["merkez_xz"][0] + 3, -26 - r_p, -26 + r_p))
p("  ana tuş pimi 12.5 mm: sol/sağ kabuk kulakları arası boşluk x −9 … 9 = 18.0 → %.1f mm el/alet payı" % (18.0 - 12.5))
p("  pim delikleri: sağ menteşe 9.0+12.5 = 21.5 (2. kulağın dış yüzü), yan pim −4.593+32.68 = %.3f (arka kulağın arka yüzü) → kör delik dibi yok, pimi tutan eksenel dayanak yok" % (-4.593 + 32.68))

# ============================================================ B10 insert et
baslik("B10 Isıl insert çevresi et")
for k in O["ust_kabuk"]["insert_kuleleri"]:
    c = np.array(k["merkez_xz"]); em = 3.0
    for ct in k["centikler"]:
        dx = max(ct["x"][0] - c[0], c[0] - ct["x"][1], 0); dz = max(ct["z"][0] - c[1], c[1] - ct["z"][1], 0)
        em = min(em, math.hypot(dx, dz))
    p("  kule %s: merkez→çentik %.3f → Ø3.2 delikte %.3f, insert dış Ø3.5/Ø3.6 ile %.3f / %.3f" % (k["merkez_xz"], em, em - 1.6, em - 1.75, em - 1.8))

# ============================================================ B11 D yüzü
baslik("B11 Saplama D yüzü")
p("  W3 kesimi y 15.945 → eksenden %.3f; Ø3.5 ile düz–karşı yüz %.3f (json d_kesik_duz %.1f)" % (15.945 - 14.445, 15.945 - 14.445 + 1.75, sap["d_kesik_duz"]))
