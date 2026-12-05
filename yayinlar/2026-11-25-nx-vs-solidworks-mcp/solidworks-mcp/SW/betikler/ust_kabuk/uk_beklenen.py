# -*- coding: utf-8 -*-
"""Üst Kabuk (şartname §2, sürüm 3.1) unsur başına beklenen hacim değişimleri (analitik kubbe modeli + olculer.json).
Çalıştır: python -I uk_beklenen.py  -> uk_beklenen.json (aynı klasör). Model yaklaşığı: radyus bölgelerinde ~0.2 mm; tolerans geniş tutulur."""
import json, math, sys, importlib.util
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
KOK = r"C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma"
spec = importlib.util.spec_from_file_location("kubbe_geo", KOK + r"\03 Betikler\tasarim\kubbe_geo.py")
kg = importlib.util.module_from_spec(spec); spec.loader.exec_module(kg)
O = json.load(open(KOK + r"\02 Tasarım\olculer.json", encoding="utf-8"))
K = kg.Kubbe(O); U = O["ust_kabuk"]; ET = 2.0; YA = 2.4
pen = U["tus_pencereleri"]; yar = U["tekerlek_yarigi"]

def pencere_ic(x, z):
    ax = np.abs(x)
    return (ax >= pen["ic_x"]) & (z <= pen["arka_z"]) & (K.kontur.sdf(x, z) >= pen["kontur_ofseti"])
def yarik_ic(x, z):
    return (np.abs(x) <= yar["x"][1]) & (z >= yar["z"][0]) & (z <= yar["z"][1])
def M(x, y, z, pencereler=True):
    """Kabuk malzemesi (Dış Gövde DG8 sonrası), istenirse pencere ve yarık kesilmiş."""
    s = K.sdf(x, y, z)
    m = (s >= 0) & (s < ET) & (y >= YA)
    if pencereler:
        m &= ~(pencere_ic(x, z) | yarik_ic(x, z))
    return m
def izgara(x0, x1, y0, y1, z0, z1, h):
    xs = np.arange(x0 + h / 2, x1, h); ys = np.arange(y0 + h / 2, y1, h); zs = np.arange(z0 + h / 2, z1, h)
    X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
    return X.ravel(), Y.ravel(), Z.ravel(), h ** 3
def prizma_ekleme(x0, x1, y0, y1, z0, z1, h=0.1, maske=None, pencereler=True):
    """Kutu (veya maskeyle sınırlanan) ek gövde: eklenen = hacim − mevcut kabuk malzemesiyle örtüşen."""
    X, Y, Z, dv = izgara(x0, x1, y0, y1, z0, z1, h)
    m = np.ones(X.shape, bool) if maske is None else maske(X, Y, Z)
    X, Y, Z = X[m], Y[m], Z[m]
    ort = 0
    for i in range(0, len(X), 400000):
        ort += int(M(X[i:i+400000], Y[i:i+400000], Z[i:i+400000], pencereler).sum())
    return (len(X) - ort) * dv, len(X) * dv
def kolon_kesim(maske2, x0, x1, z0, z1, h=0.2):
    """Düşey tümünden kesim: bölgedeki kolonlarda kabuk malzemesi (dış − iç yükseklik; iç yoksa dış − 2.4)."""
    xs = np.arange(x0 + h / 2, x1, h); zs = np.arange(z0 + h / 2, z1, h)
    X, Z = np.meshgrid(xs, zs, indexing="ij"); X = X.ravel(); Z = Z.ravel()
    m = maske2(X, Z); X = X[m]; Z = Z[m]
    yd = K.yukseklik(X, Z, 0.0); yi = K.yukseklik(X, Z, ET)
    yi = np.where(np.isnan(yi), YA, yi)
    v = np.nansum(np.maximum(yd - yi, 0.0)) * h * h
    return float(v)
B = {}
# U1 sağ pencere (yarık ve öteki pencere yok sayılır), U1b ayna aynı değer
B["U1"] = kolon_kesim(lambda x, z: pencere_ic(x, z) & (x > 0), 7.0, 32.0, -48.0, 21.0)
B["U1b"] = B["U1"]
B["U2"] = kolon_kesim(lambda x, z: yarik_ic(x, z), -4.2, 4.2, -29.0, -9.6)
# U4 arka kuleler / U4b ön kuleler alt bölüm: daire Ø6 ∪ ağ (x merkez → dış uç, z ±2), y 7.445 … 12.745
def kule_maske(kule):
    (hx, hz) = kule["merkez_xz"]; ag = kule["ag"]
    return lambda X, Y, Z: (np.hypot(X - hx, Z - hz) <= 3.0) | ((X >= ag["x"][0]) & (X <= ag["x"][1]) & (Z >= ag["z"][0]) & (Z <= ag["z"][1]))
ark = [k for k in U["insert_kuleleri"] if k["merkez_xz"][1] > 0]; on = [k for k in U["insert_kuleleri"] if k["merkez_xz"][1] < 0]
def kule_ekle(liste, y0, y1, h=0.1):
    t = 0.0; ham = 0.0
    for k in liste:
        hx, hz = k["merkez_xz"]; ag = k["ag"]
        e, v = prizma_ekleme(min(hx - 3, ag["x"][0]), max(hx + 3, ag["x"][1]), y0, y1, hz - 3, hz + 3, h, kule_maske(k))
        t += e; ham += v
    return t, ham
B["U4"], B["U4_ham"] = kule_ekle(ark, 7.445, 12.745)
B["U4b"], B["U4b_ham"] = kule_ekle(on, 7.445, 12.745)
B["U4c"] = 2 * math.pi * 9 * (16.9 - 12.745)
a = U["aski"]
B["U5"], B["U5_ham"] = prizma_ekleme(a["x"][0], a["x"][1], a["y"][0], a["y"][1], a["z"][0], a["z"][1], 0.1)
d = U["dpi"]; cx, cz = d["eksen_xz"]
B["U6"], B["U6_ham"] = prizma_ekleme(cx - 3.2, cx + 3.2, d["tup_alt_y"], d["tup_ust_y"], cz - 3.2, cz + 3.2, 0.1, lambda X, Y, Z: np.hypot(X - cx, Z - cz) <= 3.2)
for i, (ad, kk) in enumerate(zip(("U7_on", "U7_orta", "U7_arka"), U["yan_pim_kulaklari"])):
    B[ad], B[ad + "_ham"] = prizma_ekleme(kk["x"][0], kk["x"][1], kk["y"][0], kk["y"][1], kk["z"][0], kk["z"][1], 0.1)
B["U7_arka"] -= 9.475   # sol-arka insert kulesinin ağıyla örtüşme (kabuk dışı kısmı; ayrı hesap 2026-11-26)
for i, mk in enumerate(U["mentese_kulaklari"]):
    op = mk["on_parca"]; ap = mk["arka_parca"]
    e1, v1 = prizma_ekleme(mk["x"][0], mk["x"][1], op["y"][0], op["y"][1], op["z"][0], op["z"][1], 0.1)
    e2, v2 = prizma_ekleme(mk["x"][0], mk["x"][1], ap["y"][0], ap["y"][1], ap["z"][0], ap["z"][1], 0.1)
    B["U8_%d" % (i + 1)] = e1 + e2; B["U8_%d_ham" % (i + 1)] = v1 + v2
# delikler (Delik Sihirbazı kör, uç 118°)
def kor(cap, der):
    r = cap / 2; return math.pi * r * r * der + math.pi * r * r * (r / math.tan(math.radians(59))) / 3
B["U9"] = 2 * kor(3.2, 4.0)
B["U9b"] = 2 * kor(3.2, 4.0)
r24 = 1.2; uc24 = r24 / math.tan(math.radians(59)); uc32 = 1.6 / math.tan(math.radians(59))
ortusme = math.pi * r24 ** 2 * uc24 / 3 + math.pi * r24 ** 2 * uc24 / 3 + math.pi * r24 ** 2 * (uc32 - uc24)
B["U9c"] = 2 * (kor(2.4, 12.9 - 7.445) - ortusme)
mk = U["mentese_kulaklari"]
B["U10"] = math.pi * 0.81 * ((mk[0]["x"][1] - 9.0) + (21.0 - mk[1]["x"][0])) + math.pi * 0.81 * (0.9 / math.tan(math.radians(59))) / 3
yk = U["yan_pim_kulaklari"]
B["U11"] = math.pi * 0.81 * sum(k["z"][1] - k["z"][0] for k in yk)
# U12 kule çentikleri: alan × 5.3 (çentik bölgesi kule dairesinin içinde, deliklerden uzak)
def centik_alan(hx, hz, kos, h=0.002):
    xs = np.arange(hx - 3, hx + 3, h); zs = np.arange(hz - 3, hz + 3, h)
    X, Z = np.meshgrid(xs, zs, indexing="ij")
    m = (np.hypot(X - hx, Z - hz) <= 3.0) & kos(X, Z)
    return float(m.sum()) * h * h
alan = 0.0; ayrinti = {}
for k in U["insert_kuleleri"]:
    hx, hz = k["merkez_xz"]
    for c in k["centikler"]:
        if c["bilesen"] == "USB1":
            continue   # DUPONT_FIS ile aynı kutu (0.15 toplam pay); tek kontur
        x0, x1 = c["x"]; z0, z1 = c["z"]
        A = centik_alan(hx, hz, lambda X, Z: (X >= x0) & (X <= x1) & (Z >= z0) & (Z <= z1))
        ayrinti["%s@(%g,%g)" % (c["bilesen"], hx, hz)] = A; alan += A
B["U12"] = alan * 5.3; B["U12_alanlar"] = ayrinti
B["U13"] = math.pi * 4.0 * (d["tup_ust_y"] - d["tup_alt_y"])
# U14: askı ve tüp halkasının siluet üstünde kalan kısmı
def ust_kisim(x0, x1, y0, y1, z0, z1, maske, h=0.05):
    X, Y, Z, dv = izgara(x0, x1, y0, y1, z0, z1, h)
    m = maske(X, Y, Z) & (K.siluet.sdf(Z, Y) < 0)
    return float(m.sum()) * dv
B["U14"] = ust_kisim(a["x"][0], a["x"][1], 15.0, 40.0, a["z"][0], a["z"][1], lambda X, Y, Z: np.ones(X.shape, bool)) + \
    ust_kisim(cx - 3.2, cx + 3.2, 15.0, 40.0, cz - 3.2, cz + 3.2, lambda X, Y, Z: (np.hypot(X - cx, Z - cz) <= 3.2) & (np.hypot(X - cx, Z - cz) >= 2.0))
o = a["oluk"]; R_ = o["R"]; yc = o["ust_yay_merkez_yz"][0]
B["U15"] = 2.0 * (o["genislik"] * (yc - a["y"][0]) + math.pi * R_ ** 2 / 2)
yp = U["yan_tus_pencereleri"]; v16 = 0.0
for z0, z1 in yp["z"]:
    e, vv = prizma_ekleme(-33.0, -20.0, yp["y"][0], yp["y"][1], z0, z1, 0.1, pencereler=False)
    v16 += vv - e
B["U16"] = v16
kc = U["kablo_cikisi"]; kr = kc["cap"] / 2; ky = kc["merkez"][1]
e, vv = prizma_ekleme(-kr, kr, YA, ky + kr, 60.0, 74.5, 0.05, lambda X, Y, Z: (np.hypot(X, Y - ky) <= kr) | ((np.abs(X) <= kr) & (Y <= ky)), pencereler=False)
B["U17"] = vv - e
B["U18"] = B["U8_1"] + B["U8_2"] + B["U10"]     # ayna: eşi (sol pencere bölgesinde aynı)
json.dump(B, open(KOK + r"\03 Betikler\ust_kabuk\uk_beklenen.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k_, v_ in B.items():
    print(k_, v_ if isinstance(v_, dict) else round(v_, 2))
