# -*- coding: utf-8 -*-
"""mouse_pcb.step -> pcb_geometri.json + pcb_ustten.svg (+ özet için veriler).
Kullanım: python -I pcb_analiz.py <girdi.step> <cikti_klasoru>"""
import sys
import os
import json
import math
import hashlib
from collections import Counter
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from step_ayristir import oku, montaj, Geo, R, donustur  # noqa: E402

GIRDI, CIKTI = sys.argv[1], sys.argv[2]
EPS = 1e-4


def r3(v, n=3):
    return [round(float(x), n) for x in v]


sha = hashlib.sha256(open(GIRDI, "rb").read()).hexdigest()
E = oku(GIRDI)
G, pd_urun, pd_temsil, ornekler = montaj(E)

# ------------------------------------------------------------------ ürün yerel verileri
urun_veri = {}
for pd, rep in pd_temsil.items():
    ad = pd_urun[pd]
    katilar = G.temsil_katilari(rep)
    if not katilar:
        continue
    noktalar = [G.kati_noktalari(k) for k in katilar]
    hepsi = np.vstack(noktalar)
    urun_veri[ad] = {"katilar": katilar, "noktalar": noktalar, "tum": hepsi,
                     "min": hepsi.min(0), "max": hepsi.max(0)}


def yatay_yuzler(msb):
    """Yukarı/aşağı bakan düzlemsel yüzler: (z, xy_min, xy_max, sınır sayısı)."""
    out = []
    for f in G.kabuk_yuzleri(msb):
        sid, st = G.yuz_yuzeyi(f)
        if st != "PLANE":
            continue
        o, x, y, z = G.eksen(R(G.a(sid)[1]))
        if abs(abs(z[2]) - 1) > 1e-6:
            continue
        pts = np.vstack([G.kenar_noktalari(ec)[1] for _, ecs in G.yuz_kenarlari(f) for ec, _ in ecs])
        out.append({"z": float(pts[:, 2].mean()), "min": pts.min(0), "max": pts.max(0),
                    "sinir": len(G.yuz_kenarlari(f)), "yuz": f})
    return out


def silindirler(msb):
    out = []
    for f in G.kabuk_yuzleri(msb):
        sid, st = G.yuz_yuzeyi(f)
        if st != "CYLINDRICAL_SURFACE":
            continue
        o, x, y, z = G.eksen(R(G.a(sid)[1]))
        pts = np.vstack([G.kenar_noktalari(ec)[1] for _, ecs in G.yuz_kenarlari(f) for ec, _ in ecs])
        out.append({"o": o, "eksen": z, "r": float(G.a(sid)[2]), "min": pts.min(0), "max": pts.max(0)})
    return out


# ------------------------------------------------------------------ PCB
PCB_AD = "pcb_girdi_PCB"
pcb_occ = [o for o in ornekler if o["urun"] == PCB_AD][0]
pcb_msb = urun_veri[PCB_AD]["katilar"][0]
M_pcb = pcb_occ["M"]
yy = yatay_yuzler(pcb_msb)
z_alt = min(f["z"] for f in yy)
z_ust = max(f["z"] for f in yy)
alt_yuz = [f for f in yy if abs(f["z"] - z_alt) < EPS][0]["yuz"]


def _cz(a, b):
    return a[0] * b[1] - a[1] * b[0]


def dongu_parcalari(ecs):
    """Kenar döngüsü -> sıralı parça listesi (LINE / ARC / B_SPLINE) ve örnek noktalar."""
    parcalar, poly = [], []
    for ec, ayni in ecs:
        tip, pts, bilgi = G.kenar_noktalari(ec)
        pts = donustur(M_pcb, pts)
        if not ayni:
            pts = pts[::-1]
        if tip == "LINE":
            parcalar.append({"tip": "LINE", "bas": r3(pts[0][:2], 4), "son": r3(pts[-1][:2], 4)})
        elif tip == "CIRCLE":
            c = donustur(M_pcb, [bilgi["merkez"]])[0]
            tam = abs(bilgi["t2"] - bilgi["t1"] - 2 * math.pi) < 1e-6
            parcalar.append({"tip": "CIRCLE" if tam else "ARC", "merkez": r3(c[:2], 4),
                             "r": round(bilgi["r"], 4), "bas": r3(pts[0][:2], 4),
                             "son": r3(pts[-1][:2], 4),
                             "yon": "CCW" if _cz(pts[0][:2] - c[:2], pts[len(pts) // 2][:2] - c[:2]) >= 0 else "CW"})
        else:
            parcalar.append({"tip": tip, "kontrol_noktalari": [r3(p[:2], 4) for p in pts]})
        poly.extend(pts[:, :2].tolist() if not poly else pts[1:, :2].tolist())
    return parcalar, np.array(poly)


# KiCad/OCC çıktısında tüm sınırlar FACE_BOUND olabilir: dış döngü = en büyük kutu alanlı döngü
donguler = [dongu_parcalari(ecs) for _, ecs in G.yuz_kenarlari(alt_yuz)]
alanlar = [np.prod(p.max(0) - p.min(0)) for _, p in donguler]
i_dis = int(np.argmax(alanlar))
dis_kontur = donguler[i_dis]
delikler_ham = [d for i, d in enumerate(donguler) if i != i_dis]

kart_min = poly_min = dis_kontur[1].min(0)
kart_max = dis_kontur[1].max(0)
kart_merkez = (kart_min + kart_max) / 2
kalinlik = z_ust - z_alt

# delik sınıflandırma
delikler = []
for parcalar, poly in delikler_ham:
    tipler = Counter(p["tip"] for p in parcalar)
    mn, mx = poly.min(0), poly.max(0)
    c = (mn + mx) / 2
    w, h = mx - mn
    if tipler.get("CIRCLE", 0) == 1 and len(parcalar) == 1:
        r = parcalar[0]["r"]
        d = 2 * r
        if abs(d - 2.2) < 0.05:
            sinif, kap = "M2 montaj deliği", "kaplamasız (NPTH) - tahmin"
        else:
            sinif, kap = "THT pin deliği", "kaplamalı (PTH) - tahmin"
        delikler.append({"tip": "yuvarlak", "x": round(c[0], 3), "y": round(c[1], 3),
                         "cap": round(d, 3), "sinif": sinif, "kaplamali_mi": kap})
    elif tipler.get("ARC", 0) == 2 and tipler.get("LINE", 0) == 2:
        r = [p["r"] for p in parcalar if p["tip"] == "ARC"][0]
        delikler.append({"tip": "oval_yuva", "x": round(c[0], 3), "y": round(c[1], 3),
                         "cap": round(2 * r, 3), "boy_x": round(w, 3), "boy_y": round(h, 3),
                         "sinif": "THT oval yuva (encoder)", "kaplamali_mi": "kaplamalı (PTH) - tahmin"})
    else:
        delikler.append({"tip": "kesik", "x": round(c[0], 3), "y": round(c[1], 3),
                         "boy_x": round(w, 3), "boy_y": round(h, 3), "cap": None,
                         "sinif": "dikdörtgen kesik (sensör lens açıklığı)" if w > 5 else "kesik",
                         "kaplamali_mi": "kaplamasız (kart kesiği)",
                         "kontur": parcalar})


# ------------------------------------------------------------------ bileşenler
def kisa_ad(urun):
    tablo = {"SW_Tactile_SPDT_Omron_D2F": "Omron D2F", "Alps_EC10E": "Alps EC10E",
             "PixArt_PDIP-16_10.9x16.2mm_P1.78mm": "PMW3360 (PDIP-16)",
             "QFN-56-1EP_7x7mm_P0.4mm_EP5.6x5.6mm": "RP2040 (QFN-56)",
             "PinHeader_1x04_P2.54mm_Vertical": "USB başlığı 1x04"}
    return tablo.get(urun, urun)


sayac = Counter()
bilesenler = []
for o in ornekler:
    if o["urun"] == PCB_AD:
        continue
    M = o["M"]
    sayac[o["urun"]] += 1
    uv = urun_veri[o["urun"]]
    g = donustur(M, uv["tum"])
    gmin, gmax = g.min(0), g.max(0)
    ang = math.degrees(math.atan2(M[1, 0], M[0, 0]))
    ang = round(ang + 0.0, 1)
    if ang <= -180:
        ang += 360
    taraf = "üst" if M[2, 2] > 0 else "alt"
    # gövde (pinler hariç): z >= montaj düzlemi olan noktalar
    yerel = uv["tum"]
    govde = yerel[yerel[:, 2] > 1e-3]
    gg = donustur(M, govde)  # xy için (pinler hariç); z alt sınırı montaj düzlemi
    gg = np.vstack([gg, donustur(M, [[govde[0, 0], govde[0, 1], max(0.0, float(yerel[:, 2].min()))]])])
    b = {"ad": o["ad"], "urun": o["urun"], "tanim": kisa_ad(o["urun"]),
         "adet_sirasi": sayac[o["urun"]], "nauo_sira": int(o["sira"]),
         "merkez_xy": r3(M[:2, 3]), "merkez_kart_xy": r3(M[:2, 3] - kart_merkez), "montaj_z": round(float(M[2, 3]), 3),
         "donus_deg": ang, "taraf": taraf,
         "global_kutu": {"min": r3(gmin), "max": r3(gmax)},
         "govde_kutu_pinsiz": {"min": r3(gg.min(0)), "max": r3(gg.max(0))},
         "kutu_merkez_xy": r3(((gg.min(0) + gg.max(0)) / 2)[:2])}
    bilesenler.append(b)

# ------------------------------------------------------------------ D2F plunger
d2f_ad = "SW_Tactile_SPDT_Omron_D2F"
d2f_msb = urun_veri[d2f_ad]["katilar"][0]
yy_d = sorted([f for f in yatay_yuzler(d2f_msb) if f["z"] > 0.0], key=lambda f: -f["z"])
ust = yy_d[0]
govde_ust = [f for f in yy_d if f["z"] < ust["z"] - EPS][0]
plunger_yerel = {"min": np.array([ust["min"][0], ust["min"][1], govde_ust["z"]]),
                 "max": np.array([ust["max"][0], ust["max"][1], ust["z"]])}
plunger_kaynak = "STEP geometrisi (gövde üstünde ayrı prizmatik çıkıntı)"
for b in bilesenler:
    if b["urun"] != d2f_ad:
        continue
    M = [o for o in ornekler if o["ad"] == b["ad"]][0]["M"]
    k = donustur(M, [plunger_yerel["min"], plunger_yerel["max"]])
    pm, px = k.min(0), k.max(0)
    ust_merkez = donustur(M, [[(plunger_yerel["min"][0] + plunger_yerel["max"][0]) / 2,
                               (plunger_yerel["min"][1] + plunger_yerel["max"][1]) / 2,
                               plunger_yerel["max"][2]]])[0]
    b["plunger"] = {"kutu_min": r3(pm), "kutu_max": r3(px), "ust_merkez": r3(ust_merkez),
                    "ust_merkez_kart": r3(ust_merkez - np.array([kart_merkez[0], kart_merkez[1], z_alt])),
                    "basma_yonu": r3(-M[:3, 2]), "kaynak": plunger_kaynak,
                    "not": "yer kaplama modeli; gerçek D2F plunger konumu/yüksekliği ±0.5 mm farklı olabilir"}

# ------------------------------------------------------------------ EC10E mil
ec_ad = "Alps_EC10E"
ec_msb = urun_veri[ec_ad]["katilar"][0]
sil = silindirler(ec_msb)
mil_dis = max(sil, key=lambda s: s["r"])
mil_ic = min(sil, key=lambda s: s["r"])
ec_occ = [o for o in ornekler if o["urun"] == ec_ad][0]
Mec = ec_occ["M"]
eks = Mec[:3, :3] @ mil_dis["eksen"]
# mil boyunca uç noktalar
dz = np.dot(mil_dis["min"] - mil_dis["o"], mil_dis["eksen"]), np.dot(mil_dis["max"] - mil_dis["o"], mil_dis["eksen"])
# mil göbeği birden çok silindir yüzüne bölünmüş olabilir: eş eksenli tüm yüzlerin eksen boyu uçları
ess = [c for c in sil if np.linalg.norm(np.cross(c["eksen"], mil_dis["eksen"])) < 1e-6
       and np.linalg.norm(np.cross(c["o"] - mil_dis["o"], mil_dis["eksen"])) < 1e-6]
ylok = [min(c["min"][1] for c in ess), max(c["max"][1] for c in ess)]
uc1 = donustur(Mec, [[mil_dis["o"][0], ylok[0], mil_dis["o"][2]]])[0]
uc2 = donustur(Mec, [[mil_dis["o"][0], ylok[1], mil_dis["o"][2]]])[0]
ec_bilgi = {"mil_ekseni_global": r3(np.abs(eks)), "mil_ekseni_aciklama": "global X'e paralel (kart düzlemine paralel, yatay)",
            "mil_merkez_z_global": round(float(uc1[2]), 3),
            "mil_merkez_kart_ustunden": round(float(uc1[2] - (z_ust)), 3),
            "mil_merkez_montaj_duzleminden": round(float(mil_dis["o"][2]), 3),
            "mil_uc1": r3(uc1), "mil_uc2": r3(uc2),
            "mil_dis_cap": round(2 * mil_dis["r"], 3), "mil_ic_delik_cap": round(2 * mil_ic["r"], 3),
            "not": "Ø5.2 dış göbek / Ø3.6 iç delik yer kaplama modeli; gerçek EC10E D-mil deliği datasheet'ten alınmalı"}

# ------------------------------------------------------------------ PMW3360
pmw_ad = "PixArt_PDIP-16_10.9x16.2mm_P1.78mm"
pmw_occ = [o for o in ornekler if o["urun"] == pmw_ad][0]
gv = G.kati_noktalari(urun_veri[pmw_ad]["katilar"][0])
gvg = donustur(pmw_occ["M"], gv)
pmw_bilgi = {"govde_min": r3(gvg.min(0)), "govde_max": r3(gvg.max(0)),
             "govde_merkez_xy": r3(((gvg.min(0) + gvg.max(0)) / 2)[:2]),
             "taraf": "üst (gövde kartın üst yüzünde, z>=%.3f)" % pmw_occ["M"][2, 3]}

# ------------------------------------------------------------------ koordinat sistemleri
T_kart = {"orijin_global": r3([kart_merkez[0], kart_merkez[1], z_alt]),
          "eksenler": {"X": "global +X (sağ)", "Y": "global +Y (farenin önü, tekerlek yuvası kenarı)", "Z": "global +Z (kartın alt yüzünden yukarı)"},
          "donusum": "kart = global - orijin_global (dönme yok)",
          "kose_referansi_global": r3([kart_min[0], kart_min[1], z_alt]),
          "kose_donusum": "kose = global - kose_referansi_global (sol-arka-alt köşe = 0,0,0)"}


def kart(p):
    return r3(np.asarray(p[:2]) - kart_merkez[:2])


veri = {
    "kaynak": {"dosya": os.path.basename(GIRDI), "sha256": sha, "birim": "mm",
               "ayristirici": "step_ayristir.py (OCC yok, metin ayrıştırma)"},
    "koordinat_sistemi": {"global": "KiCad STEP global (X sağ, Y yukarı = KiCad ekranının üstü, Z kart normali; kart alt yüzü z=%.3f)" % z_alt,
                          "kart_onerisi": T_kart},
    "kart": {"kontur": dis_kontur[0], "kontur_parca_sayisi": len(dis_kontur[0]),
             "kalinlik_govde": round(kalinlik, 3),
             "bilesen_montaj_z": 1.595,
             "kalinlik_notu": "STEP'teki kart gövdesi %.3f mm; bileşenler z=1.595'e yerleştirilmiş (0.085 mm bakır/maske payı). Nominal 1.6 mm." % kalinlik,
             "kutu": {"min": r3([kart_min[0], kart_min[1], z_alt]), "max": r3([kart_max[0], kart_max[1], z_ust]),
                      "boyut": r3([kart_max[0] - kart_min[0], kart_max[1] - kart_min[1], kalinlik])},
             "merkez_xy": r3(kart_merkez)},
    "delikler": [dict(d, x_kart=round(d["x"] - kart_merkez[0], 3), y_kart=round(d["y"] - kart_merkez[1], 3)) for d in delikler],
    "kart_centik": {"var": True, "tanim": "ön kenarda (y max) tekerlek yuvası: dikdörtgen kesik, köşeleri pahlı",
                    "x_min": 33.02, "x_max": 45.72, "y_ust": round(float(kart_max[1]), 3), "y_dip": -39.37,
                    "genislik": 12.7, "derinlik": round(float(kart_max[1]) + 39.37, 3),
                    "pah": {"agiz_koseleri": 0.508, "dip_koseleri": 1.27},
                    "kart_dis_kose_pahi": 0.508},
    "bilesenler": bilesenler,
    "ozel": {"EC10E": ec_bilgi, "PMW3360": pmw_bilgi},
}
os.makedirs(CIKTI, exist_ok=True)
with open(os.path.join(CIKTI, "pcb_geometri.json"), "w", encoding="utf-8") as f:
    json.dump(veri, f, ensure_ascii=False, indent=1)

# ------------------------------------------------------------------ SVG
S, PAD = 9.0, 30.0
W = (kart_max[0] - kart_min[0]) * S + 2 * PAD + 230
H = (kart_max[1] - kart_min[1]) * S + 2 * PAD + 60


def sx(x):
    return PAD + (x - kart_min[0]) * S


def sy(y):
    return PAD + (kart_max[1] - y) * S


renk = {"Omron D2F": "#c0392b", "Alps EC10E": "#8e44ad", "PMW3360 (PDIP-16)": "#16a085",
        "RP2040 (QFN-56)": "#2c3e50", "USB başlığı 1x04": "#d35400"}
L = []
L.append('<svg xmlns="http://www.w3.org/2000/svg" width="%.0f" height="%.0f" viewBox="0 0 %.0f %.0f" font-family="Arial, sans-serif">' % (W, H, W, H))
L.append('<rect width="100%" height="100%" fill="#ffffff"/>')
L.append('<text x="%.1f" y="18" font-size="13" font-weight="bold">mouse_pcb - üstten görünüş (KiCad global, mm)</text>' % PAD)
# ızgara 10 mm
gx0 = math.ceil(kart_min[0] / 10) * 10
for gx in np.arange(gx0, kart_max[0] + 0.01, 10):
    L.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#eee" stroke-width="0.6"/>' % (sx(gx), sy(kart_max[1]), sx(gx), sy(kart_min[1])))
    L.append('<text x="%.1f" y="%.1f" font-size="7" fill="#999" text-anchor="middle">%g</text>' % (sx(gx), sy(kart_min[1]) + 10, gx))
gy0 = math.ceil(kart_min[1] / 10) * 10
for gy in np.arange(gy0, kart_max[1] + 0.01, 10):
    L.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#eee" stroke-width="0.6"/>' % (sx(kart_min[0]), sy(gy), sx(kart_max[0]), sy(gy)))
    L.append('<text x="%.1f" y="%.1f" font-size="7" fill="#999" text-anchor="end">%g</text>' % (sx(kart_min[0]) - 3, sy(gy) + 2, gy))
pts = " ".join("%.2f,%.2f" % (sx(x), sy(y)) for x, y in dis_kontur[1])
L.append('<polygon points="%s" fill="#e8f3e8" stroke="#1e6b1e" stroke-width="1.4"/>' % pts)
for parcalar, poly in delikler_ham:
    p = " ".join("%.2f,%.2f" % (sx(x), sy(y)) for x, y in poly)
    L.append('<polygon points="%s" fill="#ffffff" stroke="#1e6b1e" stroke-width="0.7"/>' % p)
for d in delikler:
    if d["sinif"].startswith("M2"):
        L.append('<text x="%.1f" y="%.1f" font-size="7" fill="#1e6b1e" text-anchor="middle">M2 (%.2f,%.2f)</text>' % (sx(d["x"]), sy(d["y"]) - 13 if d["y"] < kart_merkez[1] else sy(d["y"]) + 17, d["x"], d["y"]))
        L.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#1e6b1e" stroke-width="0.8" stroke-dasharray="2,1.5"/>' % (sx(d["x"]), sy(d["y"]), 2.2 * S))
for b in bilesenler:
    gm, gx_ = b["govde_kutu_pinsiz"]["min"], b["govde_kutu_pinsiz"]["max"]
    c = renk.get(b["tanim"], "#7f8c8d")
    buyuk = b["tanim"] in renk or b["urun"] in ("SOT-223", "SOIC-8_5.3x5.3mm_P1.27mm", "Crystal_SMD_3225-4Pin_3.2x2.5mm")
    L.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s"/>' % (
        sx(gm[0]), sy(gx_[1]), (gx_[0] - gm[0]) * S, (gx_[1] - gm[1]) * S, c, "0.18" if buyuk else "0.10", c, "1" if buyuk else "0.4"))
    fs = 8 if buyuk else 4.5
    cx, cy = (gm[0] + gx_[0]) / 2, (gm[1] + gx_[1]) / 2
    etiket = b["ad"] + ((" " + b["tanim"]) if buyuk and b["tanim"] != b["urun"] else "")
    L.append('<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="middle">%s</text>' % (sx(cx), sy(cy) + fs / 3, fs, c if buyuk else "#555", etiket))
    if "plunger" in b:
        pm, px = b["plunger"]["kutu_min"], b["plunger"]["kutu_max"]
        L.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#c0392b" fill-opacity="0.7"/>' % (sx(pm[0]), sy(px[1]), (px[0] - pm[0]) * S, (px[1] - pm[1]) * S))
# encoder mil
L.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#8e44ad" stroke-width="2.5"/>' % (sx(ec_bilgi["mil_uc1"][0]), sy(ec_bilgi["mil_uc1"][1]), sx(ec_bilgi["mil_uc2"][0]), sy(ec_bilgi["mil_uc2"][1])))
L.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#8e44ad" stroke-width="0.8" stroke-dasharray="4,2"/>' % (sx(ec_bilgi["mil_uc1"][0]), sy(ec_bilgi["mil_uc1"][1]), sx(53), sy(ec_bilgi["mil_uc1"][1])))
L.append('<text x="%.1f" y="%.1f" font-size="7" fill="#8e44ad">mil ekseni (y=%.2f, z=%.2f)</text>' % (sx(33.4), sy(ec_bilgi["mil_uc1"][1]) - 3, ec_bilgi["mil_uc1"][1], ec_bilgi["mil_merkez_z_global"]))
# sensör merkezi
smx, smy = pmw_bilgi["govde_merkez_xy"]
L.append('<g stroke="#16a085" stroke-width="1"><line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/><line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/></g>' % (sx(smx) - 8, sy(smy), sx(smx) + 8, sy(smy), sx(smx), sy(smy) - 8, sx(smx), sy(smy) + 8))
L.append('<text x="%.1f" y="%.1f" font-size="7" fill="#16a085" text-anchor="middle">sensör merkezi (%.2f, %.2f)</text>' % (sx(smx), sy(smy) + 16, smx, smy))
# ön ok
L.append('<g fill="#1e6b1e"><text x="%.1f" y="%.1f" font-size="9" text-anchor="middle">ÖN (+Y) tahmini</text></g>' % (sx(kart_merkez[0]), PAD - 4))
# ölçek
x0, y0 = sx(kart_min[0]), sy(kart_min[1]) + 30
L.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="2"/>' % (x0, y0, x0 + 10 * S, y0))
L.append('<text x="%.1f" y="%.1f" font-size="8">10 mm</text>' % (x0 + 10 * S + 4, y0 + 3))
L.append('<text x="%.1f" y="%.1f" font-size="8">Kart %.3f x %.3f x %.2f mm</text>' % (x0 + 10 * S + 50, y0 + 3, kart_max[0] - kart_min[0], kart_max[1] - kart_min[1], kalinlik))
# lejant
lx = sx(kart_max[0]) + 25
ly = PAD + 10
for i, (k, c) in enumerate(list(renk.items()) + [("diğer (pasif/SMD)", "#7f8c8d"), ("D2F plunger", "#c0392b")]):
    L.append('<rect x="%.1f" y="%.1f" width="10" height="10" fill="%s" fill-opacity="0.5" stroke="%s"/>' % (lx, ly + i * 16, c, c))
    L.append('<text x="%.1f" y="%.1f" font-size="9">%s</text>' % (lx + 15, ly + i * 16 + 9, k))
yy0 = ly + 8 * 16 + 10
for i, b in enumerate([b for b in bilesenler if "plunger" in b]):
    p = b["plunger"]["ust_merkez"]
    L.append('<text x="%.1f" y="%.1f" font-size="8">%s plunger (%.2f, %.2f, z %.2f)</text>' % (lx, yy0 + i * 13, b["ad"], p[0], p[1], p[2]))
L.append('</svg>')
with open(os.path.join(CIKTI, "pcb_ustten.svg"), "w", encoding="utf-8") as f:
    f.write("\n".join(L))

# ------------------------------------------------------------------ konsol özeti (özet md için)
print("SHA", sha)
print("kart", r3(kart_min), r3(kart_max), "kalinlik", round(kalinlik, 3), "merkez", r3(kart_merkez))
print("kontur parca", Counter(p["tip"] for p in dis_kontur[0]))
for p in dis_kontur[0]:
    print("  ", p)
print("delik sayisi", len(delikler), Counter(d["sinif"] for d in delikler))
for d in delikler:
    if d["tip"] != "yuvarlak" or d["cap"] > 1.5:
        print("  ", {k: v for k, v in d.items() if k != "kontur"})
for b in bilesenler:
    if b["tanim"] != b["urun"] or b["urun"] in ("SOT-223", "SOIC-8_5.3x5.3mm_P1.27mm", "Crystal_SMD_3225-4Pin_3.2x2.5mm"):
        print(b["ad"], b["tanim"], b["merkez_xy"], b["donus_deg"], b["taraf"], b["govde_kutu_pinsiz"], b["global_kutu"]["min"][2], b.get("plunger", {}).get("ust_merkez"),
              "kart:", kart(b["merkez_xy"]))
print("EC10E", ec_bilgi)
print("PMW", pmw_bilgi, "kart:", kart(pmw_bilgi["govde_merkez_xy"]))
zmax = max(bilesenler, key=lambda b: b["global_kutu"]["max"][2])
zmin = min(bilesenler, key=lambda b: b["global_kutu"]["min"][2])
print("en yuksek", zmax["ad"], zmax["global_kutu"]["max"][2], "en alcak", zmin["ad"], zmin["global_kutu"]["min"][2])
for b in sorted(bilesenler, key=lambda b: -b["global_kutu"]["max"][2])[:8]:
    print("   ust", b["ad"], b["global_kutu"]["max"][2], " alt", b["global_kutu"]["min"][2])
print("alt taraf bilesen:", [b["ad"] for b in bilesenler if b["taraf"] == "alt"])
