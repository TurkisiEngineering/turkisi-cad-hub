# -*- coding: utf-8 -*-
"""olculer.json -> 02 Tasarım\\gorunus.svg (üstten ve yandan görünüş, mm ölçekli). Çalıştır: python -I gorunus.py"""
import json, math, importlib.util
import numpy as np

KOK = r"C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma"
spec = importlib.util.spec_from_file_location("kubbe_geo", KOK + r"\03 Betikler\tasarim\kubbe_geo.py")
kg = importlib.util.module_from_spec(spec); spec.loader.exec_module(kg)
O = json.load(open(KOK + r"\02 Tasarım\olculer.json", encoding="utf-8"))
K = kg.Kubbe(O)
S = 4.0  # px / mm
UST_OX, UST_OY = 60 + 36 * S, 70 + 50 * S      # üst görünüş: (x, z) -> (OX + x*S, OY + z*S)  (ön yukarıda)
YAN_OX, YAN_OY = 470 + 52 * S, 70 + 46 * S     # yan görünüş: (z, y) -> (OX + z*S, OY - y*S)  (ön solda)
el = []

def P(x, z): return UST_OX + x * S, UST_OY + z * S
def Q(z, y): return YAN_OX + z * S, YAN_OY - y * S
def poly(pts, f, cls, kapali=True):
    d = " ".join("%.1f,%.1f" % f(*p) for p in pts)
    el.append('<%s points="%s" class="%s"/>' % ("polygon" if kapali else "polyline", d, cls))
def rect_u(x0, x1, z0, z1, cls): poly([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], P, cls)
def rect_y(z0, z1, y0, y1, cls): poly([(z0, y0), (z1, y0), (z1, y1), (z0, y1)], Q, cls)
def circ(f, a, b, r, cls):
    cx, cy = f(a, b); el.append('<circle cx="%.1f" cy="%.1f" r="%.1f" class="%s"/>' % (cx, cy, r * S, cls))
def text(x, y, t, cls="t"): el.append('<text x="%.1f" y="%.1f" class="%s">%s</text>' % (x, y, cls, t))

def isin(sdf_f, t, merkez=(0.0, 13.0), n=360, rmax=90):
    pts = []
    for a in np.linspace(0, 2 * math.pi, n, endpoint=False):
        rs = np.linspace(0, rmax, 3601); x = merkez[0] + rs * math.cos(a); z = merkez[1] + rs * math.sin(a)
        v = sdf_f(x, z); i = np.where(v < t)[0]
        if len(i): pts.append((x[i[0]], z[i[0]]))
    return pts

# ---------------------------------------------------------------- üst görünüş
kon = isin(K.kontur.sdf, 0.0)
poly(kon, P, "kabuk")
alt = O["alt_kabuk"]; ust = O["ust_kabuk"]; pcb = O["pcb_sw"]
poly([tuple(p) for p in pcb["kart"]["kontur_xz"]], P, "kart")
for ad, b in pcb["bilesenler"].items():
    mn, mx = b["govde_min"], b["govde_max"]
    cls = "dup" if ad == "DUPONT_FIS" else ("kritik" if ad in ("Encoder1", "USB1", "U2") or ad.startswith("SW") else "bil")
    rect_u(mn[0], mx[0], mn[2], mx[2], cls)
    if "plunger_ust" in b:
        circ(P, b["plunger_ust"][0], b["plunger_ust"][2], 0.6, "plunger")
# tuş pencereleri ve tuş çizgisi
for ad, tanim, cls in (("pencere", ust["tus_pencereleri"], "pencere"), ("tus", O["tus"]["cizgi"], "tus")):
    of = tanim["kontur_ofseti"]; ix = tanim["ic_x"]; az = tanim["arka_z"]
    for sgn in (1, -1):
        pts = [p for p in isin(K.kontur.sdf, of, n=1440) if sgn * p[0] >= ix and p[1] <= az and p[1] < 30]
        pts.sort(key=lambda p: math.atan2(p[1] - 13.0, sgn * p[0]))
        xs = np.linspace(ix, 35, 3001)
        zf = [z for z in np.linspace(-50, 0, 5001) if K.kontur.sdf(np.array([ix]), np.array([z]))[0] >= of][0]
        xr = max(x for x in xs if K.kontur.sdf(np.array([x]), np.array([az]))[0] >= of)
        tam = [(sgn * ix, az), (sgn * ix, zf)] + sorted([p for p in pts], key=lambda p: (p[1] if True else 0)) + [(sgn * xr, az)]
        # dış kenar noktalarını önden arkaya sırala
        dis = sorted([p for p in pts], key=lambda p: p[1])
        poly([(sgn * ix, az), (sgn * ix, zf)] + dis + [(sgn * xr, az)], P, cls)
yr = ust["tekerlek_yarigi"]; rect_u(yr["x"][0], yr["x"][1], yr["z"][0], yr["z"][1], "yarik")
tk = O["tekerlek"]; c = tk["merkez"]
rect_u(-tk["genislik"] / 2, tk["genislik"] / 2, c[2] - tk["cap"] / 2, c[2] + tk["cap"] / 2, "teker")
for a in tk["aks"]:
    rect_u(a["x"][0], a["x"][1], c[2] - a["cap"] / 2, c[2] + a["cap"] / 2, "teker")
asg = ust["aski"]; rect_u(asg["x"][0], asg["x"][1], asg["z"][0], asg["z"][1], "ic")
dp = ust["dpi"]; circ(P, dp["eksen_xz"][0], dp["eksen_xz"][1], dp["tup_dis_cap"] / 2, "ic"); circ(P, dp["eksen_xz"][0], dp["eksen_xz"][1], dp["kilavuz_delik_cap"] / 2, "pencere")
for k in ust["insert_kuleleri"]:
    circ(P, k["merkez_xz"][0], k["merkez_xz"][1], k["cap"] / 2, "ic"); circ(P, k["merkez_xz"][0], k["merkez_xz"][1], 1.6, "delik")
    rect_u(k["ag"]["x"][0], k["ag"]["x"][1], k["ag"]["z"][0], k["ag"]["z"][1], "ic")
    for ct in k["centikler"]:
        x0 = max(ct["x"][0], k["merkez_xz"][0] - 3); x1 = min(ct["x"][1], k["merkez_xz"][0] + 3)
        z0 = max(ct["z"][0], k["merkez_xz"][1] - 3); z1 = min(ct["z"][1], k["merkez_xz"][1] + 3)
        rect_u(x0, x1, z0, z1, "centik")
for kk in ust["mentese_kulaklari"]:
    for sgn in (1, -1):
        rect_u(*sorted([sgn * kk["x"][0], sgn * kk["x"][1]]), kk["on_parca"]["z"][0], kk["arka_parca"]["z"][1], "ic")
for kk in O["tus"]["mentese"]["tus_kulaklari"]:
    for sgn in (1, -1):
        rect_u(*sorted([sgn * kk["x"][0], sgn * kk["x"][1]]), kk["z"][0], kk["z"][1], "tus")
zh = O["tus"]["mentese"]["z"]; poly([(-25, zh), (25, zh)], P, "eksen", False)
for kk in ust["yan_pim_kulaklari"]:
    rect_u(kk["x"][0], kk["x"][1], kk["z"][0], kk["z"][1], "ic")
yt = O["yan_tus"]
for o in yt["ornekler"]:
    zc = o["z_merkez"]
    rect_u(yt["kesit_xy"]["ped"]["x"][0], yt["kesit_xy"]["ped"]["x"][1], zc + yt["z_yerel"]["ped"][0], zc + yt["z_yerel"]["ped"][1], "kol")
    rect_u(yt["kol"]["x"][0], yt["kol"]["x"][1], zc - 2, zc + 2, "kol")
poly([(-26, ust["yan_pim"]["z"][0]), (-26, ust["yan_pim"]["z"][1])], P, "eksen", False)
tcb = alt["tekerlek_cebi"]; rect_u(tcb["x"][0], tcb["x"][1], tcb["z"][0], tcb["z"][1], "ayak")
ud = O["tus"]["ust_dur"]
for sgn in (1, -1):
    pts = [(sgn * x, 32.0 - math.sqrt(R * R - x * x)) for R, xs_ in ((ud["R"]["bag_ic"], np.linspace(ud["x"][0], ud["x"][1], 9)), (ud["R"]["dil_uc"], np.linspace(ud["x"][1], ud["x"][0], 9))) for x in xs_]
    poly(pts, P, "tus")
lp = alt["lens_penceresi"]; rect_u(-lp["boy_x"] / 2, lp["boy_x"] / 2, lp["merkez_xz"][1] - lp["boy_z"] / 2, lp["merkez_xz"][1] + lp["boy_z"] / 2, "lens")
for a in alt["ayak_cepleri"]["liste"]:
    rect_u(a["merkez_xz"][0] - a["boy_x"] / 2, a["merkez_xz"][0] + a["boy_x"] / 2, a["merkez_xz"][1] - a["boy_z"] / 2, a["merkez_xz"][1] + a["boy_z"] / 2, "ayak")
for d in alt["direkler"]:
    circ(P, d["merkez_xz"][0], d["merkez_xz"][1], d["cap"] / 2, "direk")
circ(P, 0.0, 74.0, 2.25, "pencere")
poly([(0, -52), (0, 78)], P, "eksen", False)
text(UST_OX - 120, 40, "ÜSTTEN GÖRÜNÜŞ (X sağ, ön yukarıda; −Z ön)", "b")

# ---------------------------------------------------------------- yan görünüş (x = 0 siluet ve x = 20 kesit hattı)
for xx, cls in ((0.0, "kabuk"), (20.0, "kabuk2")):
    zs = np.linspace(-48, 74, 245); ys = K.yukseklik(np.full_like(zs, xx), zs)
    pts = [(z, y) for z, y in zip(zs, ys) if not np.isnan(y)]
    pts = [(pts[0][0], 0.4)] + pts + [(pts[-1][0], 0.4)]
    poly(pts, Q, cls, cls == "kabuk")
rect_y(-48, 74, 0.4, 2.4, "taban")
rect_y(-30.861, 30.861, pcb["kart"]["y_alt"], pcb["kart"]["y_ust_bilesen"], "kart")
for ad, b in pcb["bilesenler"].items():
    mn, mx = b["govde_min"], b["govde_max"]
    cls = "dup" if ad == "DUPONT_FIS" else ("kritik" if ad in ("Encoder1", "USB1", "U2") or ad.startswith("SW") else "bil")
    rect_y(mn[2], mx[2], mn[1], mx[1], cls)
circ(Q, c[2], c[1], tk["cap"] / 2, "teker")
yp = ust["yan_tus_pencereleri"]
for zr in yp["z"]:
    rect_y(zr[0], zr[1], yp["y"][0], yp["y"][1], "pencere")
for o in yt["ornekler"]:
    rect_y(o["z_merkez"] + yt["z_yerel"]["ped"][0], o["z_merkez"] + yt["z_yerel"]["ped"][1], yt["kesit_xy"]["ped"]["y"][0], yt["kesit_xy"]["ped"]["y"][1], "kol")
rect_y(dp["eksen_xz"][1] - dp["sap_cap"] / 2, dp["eksen_xz"][1] + dp["sap_cap"] / 2, dp["flans_ust_y"], dp["sap_ust_y"], "kol")
rect_y(dp["eksen_xz"][1] - dp["flans_cap"] / 2, dp["eksen_xz"][1] + dp["flans_cap"] / 2, dp["flans_alt_y"], dp["flans_ust_y"], "kol")
for k in ust["insert_kuleleri"]:
    rect_y(k["merkez_xz"][1] - 3, k["merkez_xz"][1] + 3, k["y"][0], k["y"][1], "ic")
for d in alt["direkler"]:
    rect_y(d["merkez_xz"][1] - 2.5, d["merkez_xz"][1] + 2.5, d["y"][0], d["y"][1], "direk")
nb = O["tus"]["nub"]; rect_y(nb["z"] - 1.25, nb["z"] + 1.25, nb["uc_y"], nb["ust_y"], "tus")
dr = O["tus"]["strok_durdurucu"]; rect_y(dr["z"] - 1.5, dr["z"] + 1.5, dr["alt_y"], dr["ust_y"], "tus")
circ(Q, zh, O["tus"]["mentese"]["y"], 0.9, "eksenp")
circ(Q, 74.0, 2.4, 2.25, "pencere")
for zz, yy, t in ((-48, 22, "ön"), (70, 30, "arka")):
    x, y = Q(zz, yy); text(x - 10, y - 40 if t == "ön" else y - 20, t)
text(YAN_OX - 52 * S, 40, "YANDAN GÖRÜNÜŞ (Z yatay, ön solda; düz çizgi x=0 siluet, kesikli x=20)", "b")
# ölçek ve ana ölçüler
for ox, oy in ((60, 640), (470, 640)):
    el.append('<line x1="%d" y1="%d" x2="%d" y2="%d" class="olcek"/>' % (ox, oy, ox + 10 * S, oy)); text(ox, oy + 16, "10 mm")
d = O["kubbe"]["dis_olcu"]
text(470, 678 - 16, "Sürüm %s. Dış ölçü: %.1f × %.1f × %.1f mm (boy × en × yükseklik). Tekerlek Ø%.0f, kabuk üstü taşma ≈2.4. Ölçek 1 mm = %.0f px." % (O["meta"]["surum"], d["boy"], d["en"], d["yukseklik_masadan"], tk["cap"], S))
text(60, 680, "Renkler: gri = kabuk konturu, yeşil = kart, mavi = bileşen, kırmızı = kritik bileşen, mor = Dupont fiş,")
text(60, 696, "turuncu = tuş çizgisi, kesikli kırmızı = kabuk penceresi, kahve = iç unsurlar (kule, kulak, askı, tüp), camgöbeği = yan kol/DPI, siyah daire = tekerlek")

W_, H_ = 1000, 720
css = """
.kabuk{fill:#eef0f2;stroke:#555;stroke-width:1.2}.kabuk2{fill:none;stroke:#777;stroke-width:1;stroke-dasharray:4 3}
.kart{fill:#cfe8cf;stroke:#2e7d32;stroke-width:0.8}.bil{fill:#d6e4f5;stroke:#1f5fa8;stroke-width:0.5}
.kritik{fill:#f8d7d7;stroke:#b71c1c;stroke-width:0.8}.dup{fill:#ead7f5;stroke:#6a1b9a;stroke-width:0.8;opacity:0.8}
.plunger{fill:#b71c1c}.pencere{fill:none;stroke:#d32f2f;stroke-width:1;stroke-dasharray:3 2}
.tus{fill:none;stroke:#ef6c00;stroke-width:1.1}.yarik{fill:none;stroke:#d32f2f;stroke-width:1}
.teker{fill:none;stroke:#111;stroke-width:1.2}.ic{fill:#e8d5c0;stroke:#795548;stroke-width:0.8;opacity:0.9}
.delik{fill:#fff;stroke:#795548;stroke-width:0.6}.centik{fill:#fff;stroke:#795548;stroke-width:0.5;stroke-dasharray:2 1}
.kol{fill:#c8f0f0;stroke:#00838f;stroke-width:0.9;opacity:0.85}.lens{fill:none;stroke:#2e7d32;stroke-width:1;stroke-dasharray:5 2}
.ayak{fill:none;stroke:#999;stroke-width:0.8;stroke-dasharray:2 2}.direk{fill:none;stroke:#3e2723;stroke-width:0.8}
.taban{fill:#ddd;stroke:#555;stroke-width:0.6}.eksen{fill:none;stroke:#888;stroke-width:0.6;stroke-dasharray:8 3 2 3}
.eksenp{fill:#ef6c00}.olcek{stroke:#000;stroke-width:2}
.t{font:11px sans-serif;fill:#222}.b{font:bold 13px sans-serif;fill:#111}
"""
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (W_, H_, W_, H_),
       "<title>DIY oyuncu faresi – üstten ve yandan görünüş</title>", "<style>%s</style>" % css,
       '<rect width="100%" height="100%" fill="#fff"/>'] + el + ["</svg>"]
open(KOK + r"\02 Tasarım\gorunus.svg", "w", encoding="utf-8").write("\n".join(svg))
print("gorunus.svg yazıldı:", len(el), "öğe")
