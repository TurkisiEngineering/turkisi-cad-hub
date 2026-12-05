# -*- coding: utf-8 -*-
"""Sağ / Sol Tuş (şartname §4, sürüm 3.1) unsur başına beklenen hacim değişimleri (analitik kubbe modeli, Et 1.6) ve kutu.
Çalıştır: python -I tus_beklenen.py -> tus_beklenen.json (aynı klasör). Sol tuş x aynası olduğundan aynı değerler.
Model yaklaşığı: radyus bölgelerinde ~0.2 mm; tolerans geniş tutulur."""
import json, math, sys, importlib.util
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
KOK = r"C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma"
spec = importlib.util.spec_from_file_location("kubbe_geo", KOK + r"\03 Betikler\tasarim\kubbe_geo.py")
kg = importlib.util.module_from_spec(spec); spec.loader.exec_module(kg)
O = json.load(open(KOK + r"\02 Tasarım\olculer.json", encoding="utf-8"))
K = kg.Kubbe(O); T = O["tus"]; ET = 1.6; YA = 2.4
cz = T["cizgi"]; STROK = 0.9; PB = 0.2
NUB_Y = 13.445 + PB; NUB_UST = 21.15
DUR_Y = 12.445 + STROK * (18.0 + 17.5 + 1.5) / (18.0 + 22.063)
DUR_UST = 22.25

def tus_ic(x, z):
    return (x >= cz["ic_x"]) & (z <= cz["arka_z"]) & (K.kontur.sdf(x, z) >= cz["kontur_ofseti"])
def M(x, y, z):
    s = K.sdf(x, y, z)
    return (s >= 0) & (s < ET) & (y >= YA)
def izgara(x0, x1, y0, y1, z0, z1, h):
    xs = np.arange(x0 + h / 2, x1, h); ys = np.arange(y0 + h / 2, y1, h); zs = np.arange(z0 + h / 2, z1, h)
    X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
    return X.ravel(), Y.ravel(), Z.ravel(), h ** 3
def prizma_ekleme(x0, x1, y0, y1, z0, z1, h=0.05, maske=None):
    X, Y, Z, dv = izgara(x0, x1, y0, y1, z0, z1, h)
    m = np.ones(X.shape, bool) if maske is None else maske(X, Y, Z)
    X, Y, Z = X[m], Y[m], Z[m]
    ort = 0
    for i in range(0, len(X), 400000):
        ort += int(M(X[i:i+400000], Y[i:i+400000], Z[i:i+400000]).sum())
    return (len(X) - ort) * dv, len(X) * dv
B = {}
B["DUR_Y"] = DUR_Y
nb = T["nub"]; r = nb["cap"] / 2
B["T1"], B["T1_ham"] = prizma_ekleme(nb["x"] - r, nb["x"] + r, NUB_Y, NUB_UST, nb["z"] - r, nb["z"] + r, 0.04, lambda X, Y, Z: np.hypot(X - nb["x"], Z - nb["z"]) <= r)
sd = T["strok_durdurucu"]; r = sd["cap"] / 2
B["T2"], B["T2_ham"] = prizma_ekleme(sd["x"] - r, sd["x"] + r, DUR_Y, DUR_UST, sd["z"] - r, sd["z"] + r, 0.04, lambda X, Y, Z: np.hypot(X - sd["x"], Z - sd["z"]) <= r)
for ad, kk in zip(("T3_ic", "T3_dis"), T["mentese"]["tus_kulaklari"]):
    B[ad], B[ad + "_ham"] = prizma_ekleme(kk["x"][0], kk["x"][1], kk["y"][0], kk["y"][1], kk["z"][0], kk["z"][1], 0.05)
B["T4"] = math.pi * 1.0 ** 2 * 4.0   # iki kulak (2 + 2 mm); uç konisi x 19.2 … 19.8 havada
# T7: kalan = tuş bölgesindeki kabuk kolonları + bölge içindeki ek gövdeler (nub, durdurucu, kulaklar − delik)
h = 0.1
xs = np.arange(7.0 + h / 2, 30.0, h); zs = np.arange(-46.0 + h / 2, 21.0, h)
X, Z = np.meshgrid(xs, zs, indexing="ij"); X = X.ravel(); Z = Z.ravel()
m = tus_ic(X, Z); X = X[m]; Z = Z[m]
yd = K.yukseklik(X, Z, 0.0); yi = K.yukseklik(X, Z, ET); yi = np.where(np.isnan(yi), YA, yi)
plaka = float(np.nansum(np.maximum(yd - yi, 0.0)) * h * h)
B["plaka"] = plaka; B["plaka_alan"] = float(len(X) * h * h)
B["y_ust_model"] = float(np.nanmax(yd))
kalan = plaka + B["T1"] + B["T2"] + B["T3_ic"] + B["T3_dis"] - B["T4"]
B["V_T7"] = kalan
# T6 bağ (önce, S: gövde sayısı 1 kalsın) ve T5 dil: halka dilimi (merkez (0, 32)), x 13 … 19
ud = T["ust_dur"]; R = ud["R"]
def halka(r0, r1):
    return lambda X, Y, Z: (np.hypot(X, Z - 32.0) >= r0) & (np.hypot(X, Z - 32.0) <= r1)
B["T6"], B["T6_ham"] = prizma_ekleme(13.0, 19.0, ud["bag_y"][0], ud["bag_y"][1], -45.0, -40.5, 0.04, halka(R["bag_ic"], R["bag_dis"]))
B["T5"], B["T5_ham"] = prizma_ekleme(13.0, 19.0, ud["dil_y"][0], ud["dil_y"][1], -46.0, -40.5, 0.04, halka(R["bag_dis"], R["dil_uc"]))
B["z_min_T7"] = 32.0 - math.sqrt(cz["on_yay_R"] ** 2 - cz["ic_x"] ** 2)
B["z_min_T5"] = 32.0 - math.sqrt(R["dil_uc"] ** 2 - 13.0 ** 2)
nx = math.cos(math.radians(1.5)); nzv = -math.sin(math.radians(1.5))
cl = 32 + nzv * 42 - cz["kontur_ofseti"]
B["x_max"] = (cl - nzv * cz["arka_z"]) / nx
json.dump(B, open(KOK + r"\03 Betikler\Sağ Tuş\tus_beklenen.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k_, v_ in B.items():
    print(k_, round(v_, 4))
