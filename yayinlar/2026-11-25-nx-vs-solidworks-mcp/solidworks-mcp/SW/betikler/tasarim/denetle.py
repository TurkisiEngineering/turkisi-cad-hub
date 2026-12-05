# -*- coding: utf-8 -*-
"""DIY oyuncu faresi: kritik boşlukların, hareket ve montaj yollarının sayısal denetimi (sürüm 2, denetim sonrası).
Girdi : 02 Tasarım\\olculer.json, 01 Analiz\\pcb_geometri.json (dönüşüm olculer.json'daki ile yeniden yapılır)
Çıktı : 02 Tasarım\\denetim_cikti.txt  (her satır: ad | ölçülen | hedef | GEÇTİ/KALDI; sonda BİLGİ/RİSK satırları sayılmaz)
Kubbe: kubbe_geo.py'deki analitik SDF (kontur ∩ siluet ∩ kesit + radyus yaklaşıklığı); iç yüz = SDF 2.0.
       Menteşe bölgesinde sırt radyusunun (R_sirt) tam eşi (kubbe_geo.SirtTam, morfolojik açma) ile kötü olan değer alınır.
Sürüm 2 ekleri: eğik aks kinematiği ve eğilme payı, tekerlek takma yolu, eksenel dayanaklar, D2F OT sınırı,
       üst dur / dinlenme dayanakları (yerçekimi), tuş dönmesi 3B, insert eti insert dış çapıyla, pim takma yolları.
       Lider kararına bağlı KALDI satırlarının adında [S#] etiketi vardır (denetim_yanitlari.md, lider soruları).
Sürüm 3 (lider_yanitlari.md): STROK 0.9, orta tık dur bileziği, DPI dur halkası, sol-arka kule eşiği 0.55 (lider sapması S2),
       kablo çıkışı yalnız üst kabukta (S3). Lider kararıyla uygulanan satırlarda "lider S#" etiketi.
Sürüm 3.3 (düzeltme turu 3): "Plunger köşelerinde basılma" satırları (dönen parçada temas yüzeyi kesin rijit dönmüş, plunger kutusunun dört köşesi;
       0.6 … 0.75), yan tuş ve orta tık dur açıları kesin rijit çözüm, sol tuş ↔ yan tuş SW ölçümü ve boşluk pahı satırları.
Çalıştır: python -I denetle.py
"""
import json, math, importlib.util, sys
import numpy as np

KOK = r"C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma"
spec = importlib.util.spec_from_file_location("kubbe_geo", KOK + r"\03 Betikler\tasarim\kubbe_geo.py")
kg = importlib.util.module_from_spec(spec); spec.loader.exec_module(kg)
O = json.load(open(KOK + r"\02 Tasarım\olculer.json", encoding="utf-8"))
PCB = json.load(open(KOK + r"\01 Analiz\pcb_geometri.json", encoding="utf-8"))
K = kg.Kubbe(O)
T12 = kg.SirtTam(K, (8.0, 23.0), (14.0, 25.0))
RS = O["kubbe"]["radyuslar"]["R_sirt"]; RSA = "R%g" % RS   # sürüm 3.1: 7.5 (lider S13)
M = O["meta"]; ET = M["et"]; TET = M["tus_plaka_et"]; H_PCB = M["H_PCB"]; YKU = M["kart_ust_y"]
UST = O["ust_kabuk"]; ALT = O["alt_kabuk"]; TUS = O["tus"]; TEK = O["tekerlek"]; YAN = O["yan_tus"]
D2F = M["d2f"]; PT = D2F["PT_en_cok"]; OT = D2F["OT_en_az"]; BPL = M["bosluklar"]["plunger"]; STROK = M["bosluklar"]["strok_dur"]

SATIRLAR = []; BILGI = []
def denet(ad, olculen, hedef_txt, gecti):
    SATIRLAR.append((ad, olculen, hedef_txt, bool(gecti)))
def enaz(ad, deger, hedef, tol=1e-3):
    denet(ad, "%.3f" % deger, ">= %.3f" % hedef, deger >= hedef - tol)
def enfazla(ad, deger, hedef, tol=1e-3):
    denet(ad, "%.3f" % deger, "<= %.3f" % hedef, deger <= hedef + tol)
def esit(ad, deger, hedef, tol):
    denet(ad, "%.3f" % deger, "= %.3f ± %.3f" % (hedef, tol), abs(deger - hedef) <= tol)
def aralik(ad, deger, a, b):
    denet(ad, "%.3f" % deger, "%.3f … %.3f" % (a, b), a - 1e-3 <= deger <= b + 1e-3)
def bilgi(t):
    BILGI.append(t)
# sürüm 3.3 (düzeltme turu 3, A2): plunger köşelerinde basılma — temas yüzeyi/çizgisi kesin rijit dönmüş (olcu_uret.py ile bağımsız yazılmış)
BAS_A, BAS_B = 0.6, 0.75
def dur_aci_rijit(pu, pv, ku, kv, hedef_v):
    """(pu, pv) çevresinde, (ku, kv) köşesi v = hedef_v'ye inene kadar dönme (pozitif açı, köşe aşağı; ikiye bölme)."""
    lo, hi = 0.0, 0.5
    for _ in range(80):
        m = (lo + hi) / 2
        v = pv + (ku - pu) * math.sin(-m) + (kv - pv) * math.cos(m)
        if v > hedef_v: lo = m
        else: hi = m
    return (lo + hi) / 2
def basilma_rijit(pu, pv, a, v_temas, uc, v_plunger):
    """Dinlenmede v = v_temas düz temas çizgisi (pu, pv) çevresinde a (pozitif = basma) dönünce, sabit u = uc'deki plunger basılması."""
    c, s_ = math.cos(a), math.sin(-a); vr = v_temas - pv
    w = (uc - pu + vr * s_) / c
    return v_plunger - (pv + w * s_ + vr * c)
def kose_satirlari(etiket, koseler):
    """koseler: [(köşe adı, basılma)]: en çok ve en az basılan köşe."""
    mx = max(koseler, key=lambda k: k[1]); mn = min(koseler, key=lambda k: k[1])
    aralik("Plunger köşelerinde basılma – %s en çok basılan köşe %s (lider: 0.6 … 0.75)" % (etiket, mx[0]), mx[1], BAS_A, BAS_B)
    aralik("Plunger köşelerinde basılma – %s en az basılan köşe %s (lider: 0.6 … 0.75)" % (etiket, mn[0]), mn[1], BAS_A, BAS_B)

# ------------------------------------------------------------------ PCB'yi bağımsız dönüştür
def g2s(p):
    return [p[0] - 39.370, p[2] + H_PCB, -(p[1] + 45.593)]
BIL = {}
for b in PCB["bilesenler"]:
    g = b.get("govde_kutu_pinsiz", b["global_kutu"])
    a = g2s(g["min"]); c = g2s(g["max"])
    mn = np.minimum(a, c); mx = np.maximum(a, c)
    BIL[b["ad"]] = {"mn": mn, "mx": mx, "urun": b["urun"], "tht": (b["global_kutu"]["min"][2] + H_PCB) if b["global_kutu"]["min"][2] < 0 else None}
    if "plunger" in b:
        BIL[b["ad"]]["pl"] = np.array(g2s(b["plunger"]["ust_merkez"]))
fark = max(float(np.max(np.abs(np.array(O["pcb_sw"]["bilesenler"][k]["govde_min"]) - BIL[k]["mn"]))) for k in BIL)
for b in PCB["bilesenler"]:
    if "plunger" in b:
        a = g2s(b["plunger"]["kutu_min"]); c = g2s(b["plunger"]["kutu_max"])
        BIL[b["ad"]]["mx"] = BIL[b["ad"]]["mx"].copy(); BIL[b["ad"]]["mx"][1] = min(a[1], c[1])
        BIL[b["ad"] + "_plunger"] = {"mn": np.minimum(a, c), "mx": np.maximum(a, c), "urun": "plunger", "tht": None}
esit("PCB dönüşümü: olculer.json kutuları ↔ bağımsız dönüşüm (en büyük fark)", fark, 0.0, 0.002)
d = O["pcb_sw"]["bilesenler"]["DUPONT_FIS"]
BIL["DUPONT_FIS"] = {"mn": np.array(d["govde_min"]), "mx": np.array(d["govde_max"]), "urun": "Dupont", "tht": None}
THT = []
for h in PCB["delikler"]:
    if h["sinif"].startswith("THT") or h["tip"] == "oval_yuva":
        THT.append((h["x"] - 39.370, -(h["y"] + 45.593)))
THT_UC_Y = min(v["tht"] for v in BIL.values() if v["tht"] is not None)

# ------------------------------------------------------------------ geometri yardımcıları
def kutu_kutu(a_mn, a_mx, b_mn, b_mx):
    g = np.maximum(0.0, np.maximum(np.asarray(b_mn) - np.asarray(a_mx), np.asarray(a_mn) - np.asarray(b_mx)))
    return float(np.linalg.norm(g))
def nokta_dikdortgen(px, py, x0, x1, y0, y1):
    dx = np.maximum(0, np.maximum(x0 - px, px - x1)); dy = np.maximum(0, np.maximum(y0 - py, py - y1))
    return np.hypot(dx, dy)
def nokta_kutu3(X, Y, Z, mn, mx):
    dx = np.maximum(0, np.maximum(mn[0] - X, X - mx[0])); dy = np.maximum(0, np.maximum(mn[1] - Y, Y - mx[1])); dz = np.maximum(0, np.maximum(mn[2] - Z, Z - mx[2]))
    d = np.sqrt(dx * dx + dy * dy + dz * dz)
    return np.where(d == 0, -1.0, d)
TC = np.array(TEK["merkez"]); TR = TEK["cap"] / 2; TW = TEK["genislik"] / 2
def kutu_tekerlek(mn, mx, xw=(-TW, TW), R=TR):
    dx = max(0.0, mn[0] - xw[1], xw[0] - mx[0])
    dr = max(0.0, float(nokta_dikdortgen(TC[2], TC[1], mn[2], mx[2], mn[1], mx[1])) - R)
    if dr == 0.0 and dx == 0.0:
        return -1.0
    return math.hypot(dx, dr)
def silindir_y_kutu(cx, cz, r, y0, y1, mn, mx):
    dy = max(0.0, mn[1] - y1, y0 - mx[1])
    dr = max(0.0, float(nokta_dikdortgen(cx, cz, mn[0], mx[0], mn[2], mx[2])) - r)
    return -1.0 if (dy == 0 and dr == 0) else math.hypot(dy, dr)
def dis_y(x, z):
    return K.yukseklik(np.asarray(x, float), np.asarray(z, float), 0.0)
def ic_y(x, z, t=ET):
    return K.yukseklik(np.asarray(x, float), np.asarray(z, float), t)
def dis_y_tam(x, z):           # menteşe bölgesi: kötü olan (alçak) dış yüz
    return np.minimum(dis_y(x, z), T12.yukseklik(np.asarray(x, float), np.asarray(z, float), 0.0))
def ic_y_tam_ust(x, z, t):     # kaynaşma için kötü olan (yüksek) iç yüz
    return np.maximum(ic_y(x, z, t), T12.yukseklik(np.asarray(x, float), np.asarray(z, float), t))
def ic_y_tam_alt(x, z, t):     # boşluk için kötü olan (alçak) iç yüz
    return np.minimum(ic_y(x, z, t), T12.yukseklik(np.asarray(x, float), np.asarray(z, float), t))

TC_ = TUS["cizgi"]; PEN = UST["tus_pencereleri"]
def bolge_ici(x, z, ofset, ic_x, arka_z):
    a = K.kontur.sdf(np.abs(x), z)
    return (a >= ofset) & (np.abs(x) >= ic_x) & (z <= arka_z)
def pencere_ici(x, z):
    return bolge_ici(x, z, PEN["kontur_ofseti"], PEN["ic_x"], PEN["arka_z"])
def tus_ici(x, z):
    return bolge_ici(x, z, TC_["kontur_ofseti"], TC_["ic_x"], TC_["arka_z"])
ZH = TUS["mentese"]["z"]; YH = TUS["mentese"]["y"]; TH_TUS = TUS["theta_tam_strok_rad"]
def tus_inis(z):
    return TH_TUS * (ZH - np.asarray(z, float))
def tus_dondur(Z, Y, th):
    """Menteşe çevresinde dönme; th > 0: ön aşağı (basma), th < 0: ön yukarı."""
    dz = Z - ZH; dy = Y - YH
    return ZH + dz * math.cos(th) - dy * math.sin(th), YH + dz * math.sin(th) + dy * math.cos(th)
YR = UST["tekerlek_yarigi"]
def yarik_ici(x, z):
    return (np.abs(x) <= YR["x"][1]) & (z >= YR["z"][0]) & (z <= YR["z"][1])

# ================================================================== 1. Kubbe iç yüzeyi / tuş alt yüzü – bileşenler
def kutu_ust_noktalar(mn, mx, adim=0.8):
    xs = np.linspace(mn[0], mx[0], max(2, int((mx[0] - mn[0]) / adim) + 2))
    zs = np.linspace(mn[2], mx[2], max(2, int((mx[2] - mn[2]) / adim) + 2))
    X, Z = np.meshgrid(xs, zs)
    return X.ravel(), Z.ravel()
def tus_3b(mn, mx, th=TH_TUS, adim=0.4, pay=4.0):
    """Tuş iç yüzü menteşe çevresinde th kadar döndürülür; bileşen kutusuna 3B en küçük uzaklık (içteyse -1)."""
    xs = np.arange(mn[0] - pay, mx[0] + pay + 1e-9, adim); zs = np.arange(mn[2] - pay, mx[2] + pay + 1e-9, adim)
    X, Z = np.meshgrid(xs, zs); X = X.ravel(); Z = Z.ravel()
    m = tus_ici(X, Z)
    if not m.any():
        return None
    X = X[m]; Z = Z[m]; Y = ic_y(X, Z, TET)
    Zr, Yr = tus_dondur(Z, Y, th)
    return float(np.nanmin(nokta_kutu3(X, Yr, Zr, mn, mx)))
def bilesen_bosluk(ad):
    b = BIL[ad]; mn, mx = b["mn"], b["mx"]
    X, Z = kutu_ust_noktalar(mn, mx)
    top = mx[1]
    pen = pencere_ici(X, Z); yar = yarik_ici(X, Z)
    sonuc = {}
    sb = ~pen & ~yar
    if sb.any():
        Y = np.full(X[sb].shape, top)
        s = K.sdf(X[sb], Y, Z[sb]) - ET
        s2 = K.sdf(X[sb], Y - 2.0, Z[sb]) - ET
        sonuc["kabuk"] = float(min(s.min(), s2.min()))
    t3 = tus_3b(mn, mx)
    if t3 is not None and t3 < 10:
        sonuc["tus"] = t3
    return sonuc
kritik = {"EC10E (Encoder1)": "Encoder1", "USB1 başlığı": "USB1", "Dupont fiş (+2.0 kablo payı hedefi)": "DUPONT_FIS",
          "SW1 (sol tık)": "SW1", "SW2 (sağ tık)": "SW2", "SW3 (orta tık)": "SW3", "SW4 (DPI)": "SW4", "SW5 (ileri)": "SW5", "SW6 (geri)": "SW6",
          "PMW3360 (U2)": "U2"}
for etiket, ad in kritik.items():
    s = bilesen_bosluk(ad)
    hedef_k = 2.0 if ad == "DUPONT_FIS" else 1.0
    if "kabuk" in s:
        enaz("Kubbe iç yüzü – %s" % etiket, s["kabuk"], hedef_k)
    if "tus" in s:
        enaz("Tuş alt yüzü (tam strok, menteşe çevresinde döndürülmüş, 3B) – %s" % etiket, s["tus"], 0.5)
en_k = (None, 1e9); en_t = (None, 1e9)
for ad in BIL:
    if ad in kritik.values() or ad.endswith("_plunger"):
        continue
    s = bilesen_bosluk(ad)
    if "kabuk" in s and s["kabuk"] < en_k[1]: en_k = (ad, s["kabuk"])
    if "tus" in s and s["tus"] < en_t[1]: en_t = (ad, s["tus"])
enaz("Kubbe iç yüzü – diğer bileşenler (en kötü: %s)" % en_k[0], en_k[1], 1.0)
if en_t[0]:
    enaz("Tuş alt yüzü (tam strok, 3B) – diğer bileşenler (en kötü: %s)" % en_t[0], en_t[1], 0.5)
# EC10E: menteşe oynaması etkisi. Tam strokta tuş durdurucuya (z_dur) oturur; menteşe ±0.125 oynarsa tuş dur noktası çevresinde döner
dr = TUS["strok_durdurucu"]; ec = BIL["Encoder1"]
etki = 0.125 * abs(dr["z"] - 0.5 * (ec["mn"][2] + ec["mx"][2])) / (ZH - dr["z"])
enaz("Tuş alt yüzü – EC10E, menteşe oynaması (±0.125) dahil (3B − etki)", bilesen_bosluk("Encoder1")["tus"] - etki, 0.5)

# ================================================================== 2. Tekerlek, aks ve orta tık (sürüm 2: eğik aks, takma yolu)
aks = {a["ad"]: a for a in TEK["aks"]}
sap = aks["Encoder Saplaması"]; omz_sol = aks["Göbek Dayama Omzu"]; omz_sag = aks["Sağ Dayama Omzu"]
omz = aks["Askı Aksı"]; uc = aks["Orta Tık Ucu"]
# sürüm 3 (lider S1): uç ucunda dur bileziği; aksın son ucu bileziğin sağ yüzü
bil = aks.get("Orta Tık Dur Bileziği")
uc_son = bil["x"][1] if bil else uc["x"][1]
dur_cap = bil["cap"] if bil else uc["cap"]
EC = O["pcb_sw"]["ec10e"]; gob = EC["gobek_x"]; D_del = EC["ic_delik_cap"]
AS = UST["aski"]; oluk = AS["oluk"]
sw3 = BIL["SW3"]; pl3 = sw3["pl"]; sw2 = BIL["SW2"]
pl_mn = np.array(O["pcb_sw"]["bilesenler"]["SW3"]["plunger_min"]); pl_mx = np.array(O["pcb_sw"]["bilesenler"]["SW3"]["plunger_max"])
ct = O["pcb_sw"]["kart"]["centik"]
sokma = gob[1] - sap["x"][0]
bos_sol = omz_sol["x"][0] - gob[1]           # -X dayanağı: göbek dayama omzu – göbek ucu
bos_sag = AS["x"][0] - omz_sag["x"][1]       # +X dayanağı: sağ omuz – askı
x_piv = gob[1] - sokma / 2
uc_alt = TC[1] - uc["cap"] / 2
alfa_dur = dur_aci_rijit(x_piv, TC[1], uc_son, TC[1] - dur_cap / 2, sw3["mx"][1])     # sürüm 3.3: kesin rijit dönme (önceki doğrusal yaklaşım)
def alfa_izin(dd, D, L):
    R_ = math.hypot(dd, L); return math.asin(D / R_) - math.atan2(dd, L)
a_izin = alfa_izin(sap["cap"], D_del, sokma + bos_sol)
def aks_dondur(x, y, a):
    """Aks eksenindeki noktaları göbekteki merkez çevresinde döndür (a > 0: uç aşağı)."""
    dx = np.asarray(x, float) - x_piv; dy = np.asarray(y, float) - TC[1]
    return x_piv + dx * math.cos(a) + dy * math.sin(a), TC[1] - dx * math.sin(a) + dy * math.cos(a)

taban_ust = ALT["y"][1]
TCB = ALT["tekerlek_cebi"]
def taban_y(x, z):
    icinde = (x >= TCB["x"][0]) & (x <= TCB["x"][1]) & (z >= TCB["z"][0]) & (z <= TCB["z"][1])
    return np.where(icinde, taban_ust - TCB["derinlik"], taban_ust)
fi = np.linspace(-math.pi, 0, 181)          # alt yarı çember
def tekerlek_taban(a):
    en = 1e9
    for xw in (-TW, TW):
        y = TC[1] + TR * np.sin(fi); z = TC[2] + TR * np.cos(fi)
        xr, yr = aks_dondur(np.full_like(y, xw), y, a)
        en = min(en, float(np.min(yr - taban_y(xr, z))))
    return en
enaz("Tekerlek alt – taban (dinlenme; tekerlek cebi dahil)", tekerlek_taban(0.0), 0.8)
enaz("Tekerlek alt – taban (tam orta tıkta, eğik aks)", tekerlek_taban(alfa_dur), 0.8)
enaz("Tekerlek – yarık yan boşluğu (dinlenme)", YR["x"][1] - TW, M["bosluklar"]["tekerlek_yarik_yan"])
dy_ust = float(dis_y(YR["x"][1], TC[2])) - TC[1]
ys_ = TC[1] + np.linspace(0.0, dy_ust, 40)
xr_sag, _ = aks_dondur(np.full_like(ys_, TW), ys_, alfa_dur); xr_sol, _ = aks_dondur(np.full_like(ys_, -TW), ys_, alfa_dur)
enaz("Tekerlek – yarık yan boşluğu (tam orta tıkta, eğik aks)", float(min(YR["x"][1] - xr_sag.max(), xr_sol.min() + YR["x"][1])), 0.1)
def yarik_uc_bosluk(zw):
    hs = []
    for x in (-YR["x"][1], 0.0, YR["x"][1]):
        hs += [float(ic_y(x, zw)), float(dis_y(x, zw))]
    ys = np.linspace(min(hs), max(hs), 40)
    return float(np.min(np.hypot(zw - TC[2], ys - TC[1])) - TR)
enaz("Tekerlek – yarık ön ucu (kabuk kalınlığı boyunca)", yarik_uc_bosluk(YR["z"][0]), 1.0)
enaz("Tekerlek – yarık arka ucu (kabuk kalınlığı boyunca)", yarik_uc_bosluk(YR["z"][1]), 1.0)
tasma = TC[1] + TR - float(dis_y(0.0, TC[2]))
aralik("Tekerlek kabuk üstü taşma (hedef ~2.5)", tasma, 2.0, 3.5)
ys = np.linspace(H_PCB, YKU, 9)
dz_dip = float(np.min(ct["z"][1] - (TC[2] + np.sqrt(np.maximum(TR**2 - (ys - TC[1])**2, 0)))))
enaz("Tekerlek – kart çentiği dip kenarı", dz_dip, 0.5)
enaz("Tekerlek – kart çentiği yan kenarı", ct["x"][1] - TW, 0.5)
for ad, etiket in (("Encoder1", "EC10E gövdesi"), ("SW3", "SW3 gövdesi"), ("SW4", "SW4 gövdesi")):
    enaz("Tekerlek – %s" % etiket, kutu_tekerlek(BIL[ad]["mn"], BIL[ad]["mx"]), 0.5)
en = min(((kutu_tekerlek(v["mn"], v["mx"]), k) for k, v in BIL.items() if k not in ("Encoder1", "SW3", "SW4")))
enaz("Tekerlek – diğer bileşenler (en kötü: %s)" % en[1], en[0], 0.5)
# takma yolu (B1): tekerlek kart elde iken +X'e kaydırılıp çentiğe indirilir, sonra -X'e itilir
kayma = sokma + 0.2
enaz("Takma yolu: çentikte kalan pay (çentik yanı − tekerlek sağ yüzü − kayma (sokma + 0.2))", ct["x"][1] - TW - kayma, 0.2)
enaz("Takma yolu: kaymış konumda uç ucu (dur bileziği dahil) – SW2 gövdesi (X)", sw2["mn"][0] - (uc_son + kayma), 0.2)
if bil:
    enaz("Takma yolu: kaymış konumda dur bileziği – SW2 gövdesi üstü (Y)", (TC[1] - bil["cap"] / 2) - sw2["mx"][1], 0.3)
    enaz("Takma yolu: itilirken dur bileziği SW3 gövdesi üstünden geçer (Y)", (TC[1] - bil["cap"] / 2) - sw3["mx"][1], 0.3)
enaz("Takma yolu: kaymış konumda Ø3 bölümü SW3 gövdesi üstünden geçer (Y)", (TC[1] - omz["cap"] / 2) - sw3["mx"][1], 0.3)
enaz("Takma yolu: göbek dayama omzu kart üstünde (Y)", (TC[1] - omz_sol["cap"] / 2) - YKU, 1.0)
# saplama ve eksenel dayanaklar (B3)
esit("Saplama – göbek deliği çap boşluğu (eğilme payı için)", D_del - sap["cap"], 0.2, 0.01)
esit("Saplama D yüzü: düz yüzden karşı yüze (W3 kesimi)", sap["d_kesim_y"] - TC[1] + sap["cap"] / 2, sap["d_kesik_duz"], 0.01)
esit("Eksenel dayanak −X: göbek dayama omzu – EC10E göbek ucu", bos_sol, M["bosluklar"]["eksenel_dayanak"], 0.01)
esit("Eksenel dayanak +X: sağ dayama omzu – askı sol yüzü", bos_sag, M["bosluklar"]["eksenel_dayanak"], 0.01)
enaz("Saplama en az sokma (+X kayma dahil)", sokma - bos_sag, 1.8)
enaz("Sağ dayama omzu askıya dayanır (omuz yarıçapı – oluk yarı genişliği)", omz_sag["cap"] / 2 - oluk["genislik"] / 2, 0.3)
enaz("Göbek dayama omzu göbek ucuna dayanır (omuz yarıçapı – delik yarıçapı)", omz_sol["cap"] / 2 - D_del / 2, 0.5)
enfazla("Göbek dayama omzu yalnız göbek ucu yüzüne oturur (omuz Ø – göbek Ø)", omz_sol["cap"] - EC["gobek_cap"], 0.0)
if bil:
    enaz("Aks ucu Ø1.6 bölümü plunger'ı X'te örter (−X yanı, +X kayma dahil)", pl_mn[0] - (uc["x"][0] + uc.get("kok_radyusu", 0) + bos_sag), 0.3)
    enaz("Dur bileziği – SW3 plunger X boşluğu (−X kayma dahil; Ø1.6 bölümü plunger'ı örter) [lider S1]", (bil["x"][0] - bos_sol) - pl_mx[0], 0.05)
else:
    enaz("Aks ucu plunger'ı X'te örter (eksenel kayma dahil, her yan)", min(pl_mn[0] - (uc["x"][0] + uc.get("kok_radyusu", 0) + bos_sag), (uc["x"][1] - bos_sol) - pl_mx[0]), 0.3)
enaz("Aks ucu ekseni – plunger merkezi Z farkı (0.2 – |dz|)", 0.2 - abs(TC[2] - pl3[2]), 0.0)
enaz("Aks Ø3 omzu – SW3 gövdesi (X, +X kayma dahil)", sw3["mn"][0] - (omz["x"][1] + bos_sag), 0.25)
enaz("Aks ucu ucu SW3 gövdesi üstünde (oturma; +X kayma dahil pay)", sw3["mx"][0] - (uc_son + bos_sag), 0.3)
# orta tık kinematiği (B2, B4): dönme merkezi göbekte, aks eğik iner
esit("Aks ucu – SW3 plunger (tasarım konumu)", uc_alt - pl3[1], BPL, 0.01)
ust_dur_aski = (oluk["ust_yay_merkez_yz"][0] + oluk["R"]) - (TC[1] + omz["cap"] / 2)
aralik("Askı U oluk tepesi – aks üstü (üst dur payı)", ust_dur_aski, 0.0, 0.1)
x_as = 0.5 * (AS["x"][0] + AS["x"][1])
aralik("Aks ucu – SW3 plunger (üst durda, eğik)", (uc_alt - pl3[1]) + ust_dur_aski * (pl3[0] - x_piv) / (x_as - x_piv), 0.1, 0.3)
enaz("Orta tık eğilme payı: göbekte izin verilen / durda gereken açı", a_izin / alfa_dur, 1.2)
inis_pl = alfa_dur * (pl3[0] - x_piv)
aralik("Orta tık: durda askıdaki iniş (lider: ≈0.8)", alfa_dur * (x_as - x_piv), 0.6, 1.0)
OT_ = TEK["orta_tik"]; KE_TEK = OT_.get("kenar_ek", 0.0)
kose_tek = [("(x %.2f; z %.3f)" % (xk, zk), basilma_rijit(x_piv, TC[1], alfa_dur, uc_alt, xk, pl3[1])) for xk in (pl_mn[0], pl_mx[0]) for zk in (pl_mn[2], pl_mx[2])]
esit("Orta tık: dur bileziği oturduğunda en çok basılan plunger kenarında iniş (Strok + KenarEk = %.3f; düzeltme turu 3)" % (STROK + KE_TEK), max(k[1] for k in kose_tek) + BPL, STROK + KE_TEK, 0.005)
kose_satirlari("orta tık (SW3)", kose_tek)
bilgi("BİLGİ (düzeltme turu 3): orta tık plunger ortasında iniş %.3f (önceki ölçüt STROK %.1f; plunger 2.9 genişliğinde, dönme merkezine 18.5…21.4 → kenarlar arası %.3f fark)" % (inis_pl, STROK, max(k[1] for k in kose_tek) - min(k[1] for k in kose_tek)))
# eğik aksta Ø3 bölümünün SW3 gövdesine yaklaşması (tam tık): Ø3 sağ ucu alt noktası
xr, yr = aks_dondur(omz["x"][1] + bos_sag, TC[1] - omz["cap"] / 2, alfa_dur)
enaz("Aks Ø3 bölümü (tam tıkta) – SW3 gövdesi (X yönünde, gövde köşesi)", float(math.hypot(max(0.0, sw3["mn"][0] - xr), max(0.0, yr - sw3["mx"][1]))), 0.25)
# tam tıkta askı ve sağ omuz
dy_as = float(np.nanmin(ic_y(np.array(AS["x"]), np.full(2, TC[2])))) - TC[1]
enaz("Tekerlek sağ yüzü – askı (tam tıkta, eğik)", AS["x"][0] - (TW + dy_as * math.sin(alfa_dur)), 0.3)
enaz("Sağ dayama omzu – askı (tam tıkta, nominal eksenel konum)", bos_sag - omz_sag["cap"] / 2 * math.sin(alfa_dur), 0.1)

# ================================================================== 3. Askı
enaz("Askı – SW3 gövdesi", kutu_kutu([AS["x"][0], AS["y"][0], AS["z"][0]], [AS["x"][1], AS["y"][1], AS["z"][1]], sw3["mn"], sw3["mx"]), 0.5)
en = min(((kutu_kutu([AS["x"][0], AS["y"][0], AS["z"][0]], [AS["x"][1], AS["y"][1], AS["z"][1]], v["mn"], v["mx"]), k) for k, v in BIL.items()))
enaz("Askı – bileşenler (en kötü: %s)" % en[1], en[0], 0.5)
enaz("Askı alt – kart üstü", AS["y"][0] - YKU, 1.0)
enaz("Askı oluk genişliği – aks Ø3 (kayar, yan başına 0.2)", oluk["genislik"] - omz["cap"], 0.4)
enaz("Askı oluğu alttan açık (oluk alt ucu askı altından taşar)", AS["y"][0] - oluk["alt_y"], 0.3)
def gomme(ad, X, Z, ust, t_ic, tam=False, kaynasma=0.3):
    yo = dis_y_tam(X, Z) if tam else dis_y(X, Z)
    yi = ic_y_tam_ust(X, Z, t_ic) if tam else ic_y(X, Z, t_ic)
    enaz("%s üst yüzü – dış yüzey (taşmaz)%s" % (ad, (" [tam %s]" % RSA) if tam else ""), float(np.nanmin(yo) - ust), 0.4)
    enaz("%s üst yüzü – iç yüzey (kaynaşır)%s" % (ad, (" [tam %s]" % RSA) if tam else ""), float(ust - np.nanmax(yi)), kaynasma)
def ham_y(X, Z):
    X = np.asarray(X, float); Z = np.asarray(Z, float); lo = np.full(X.shape, 0.0); hi = np.full(X.shape, 60.0)
    for _ in range(40):
        m = 0.5 * (lo + hi); f = np.minimum(K._b(X, m, Z), K._c(X, m, Z)) > 0
        lo = np.where(f, m, lo); hi = np.where(f, hi, m)
    return 0.5 * (lo + hi)
def gomme_kirp(ad, X, Z):
    tas = float(np.nanmax(ham_y(X, Z) - dis_y(X, Z)))
    enaz("%s (Tekrar Kesimi ile kırpılır) – radyus bölgesinde dışa taşma yok (0.02 – taşma)" % ad, 0.02 - tas, 0.0)
def gomme_sec(ad, X, Z, ust, t_ic, kirp, tam=False, kaynasma=0.3):
    if kirp: gomme_kirp(ad, X, Z)
    else: gomme(ad, X, Z, ust, t_ic, tam, kaynasma)
def izgara(x0, x1, z0, z1, n=7):
    X, Z = np.meshgrid(np.linspace(x0, x1, n), np.linspace(z0, z1, n)); return X.ravel(), Z.ravel()
def daire(cx, cz, r):
    t = np.linspace(0, 2 * math.pi, 24, endpoint=False)
    return np.concatenate([[cx], cx + r * np.cos(t), cx + .5 * r * np.cos(t)]), np.concatenate([[cz], cz + r * np.sin(t), cz + .5 * r * np.sin(t)])
gomme_sec("Askı", *izgara(AS["x"][0], AS["x"][1], AS["z"][0], AS["z"][1]), AS["y"][1], ET, AS.get("kirpma"))

# ================================================================== 4. Ana tuşlar
dr = TUS["strok_durdurucu"]; nb = TUS["nub"]
for taraf, sgn, sw in (("Sol", -1, "SW1"), ("Sağ", 1, "SW2")):
    pl = BIL[sw]["pl"]
    esit("%s tuş nub – plunger (tasarım konumu)" % taraf, nb["uc_y"] - pl[1], BPL, 0.01)
    enaz("%s tuş nub merkezi – plunger merkezi (X,Z) uyumu (0.1 – fark)" % taraf, 0.1 - math.hypot(sgn * nb["x"] - pl[0], nb["z"] - pl[2]), 0.0)
    gomme("%s tuş nub" % taraf, *daire(sgn * nb["x"], nb["z"], nb["cap"] / 2), nb["ust_y"], TET)
    dur_on = dr["z"] - dr["cap"] / 2
    inis_nub_durda = (dr["alt_y"] - BIL[sw]["mx"][1]) * (ZH - nb["z"]) / (ZH - dur_on)
    esit("%s tuş strok durdurucu: oturduğunda nub inişi (lider S1: %.1f)" % (taraf, STROK), inis_nub_durda, STROK, 0.05)
    pm = O["pcb_sw"]["bilesenler"][sw]["plunger_min"]; px = O["pcb_sw"]["bilesenler"][sw]["plunger_max"]
    enaz("%s tuş durdurucu – plunger kutusu (XZ)" % taraf, float(nokta_dikdortgen(sgn * dr["x"], dr["z"], pm[0], px[0], pm[2], px[2])) - dr["cap"] / 2, 0.3)
    enaz("%s tuş durdurucu oturma yüzü SW gövdesi üstünde (kenardan pay)" % taraf,
         min(sgn * dr["x"] - dr["cap"] / 2 - BIL[sw]["mn"][0], BIL[sw]["mx"][0] - sgn * dr["x"] - dr["cap"] / 2, dur_on - BIL[sw]["mn"][2], BIL[sw]["mx"][2] - dr["z"] - dr["cap"] / 2), 0.2)
    gomme("%s tuş durdurucu" % taraf, *daire(sgn * dr["x"], dr["z"], dr["cap"] / 2), dr["ust_y"], TET)
    kay = TH_TUS * abs(nb["uc_y"] - YH)
    denet("%s tuş nub Z kayması tam strokta" % taraf, "%.3f" % kay, "<= 0.80", kay <= 0.8)
# D2F aşırı hareket (B7): eski satır (1.2 − 0.2 = 1.0 sabit karşılaştırması) kaldırıldı; gerçek ölçüyle
basilma_ana = inis_nub_durda - BPL
enaz("Ana tuş: durda plunger basılması ≥ PT 0.5 + 0.1 (kesin çalışır)", basilma_ana, PT + 0.1)
enfazla("Ana tuş: durda plunger basılması ≤ PT 0.5 + OT_en_az 0.25 (lider S1)", basilma_ana, PT + OT)
# sürüm 3: "OP ±0.3 en kötü durumda da çalışır" (basılma ≥ PT + 0.3 = 0.8) ile "basılma ≤ PT + OT_en_az = 0.75" aynı anda sağlanamaz.
# Lider S1 0.2 OT payını seçti (0.9 dur); OP toleransı satırı RİSK olarak BİLGİ bölümüne alındı, yerine OT payı denetlenir.
aralik("Ana tuş: durda OT payı (basılma − PT_en_çok; lider S1: 0.2)", basilma_ana - PT, 0.15, OT)
# köşe hesabı (düzeltme turu 3): menteşe (Y, Z) düzleminde u = −z (ön aşağı = pozitif açı), durdurucu ön alt kenarı SW gövde üstüne oturur
a_ana = dur_aci_rijit(-ZH, YH, -dur_on, dr["alt_y"], BIL["SW1"]["mx"][1])
for taraf, sw in (("Sol tuş (SW1)", "SW1"), ("Sağ tuş (SW2)", "SW2")):
    pm = O["pcb_sw"]["bilesenler"][sw]["plunger_min"]; px = O["pcb_sw"]["bilesenler"][sw]["plunger_max"]
    kose_satirlari(taraf, [("(x %.2f; z %.3f)" % (xk, zk), basilma_rijit(-ZH, YH, a_ana, nb["uc_y"], -zk, BIL[sw]["pl"][1])) for xk in (pm[0], px[0]) for zk in (pm[2], px[2])])
OP_RISK = basilma_ana - PT - D2F["OP_tolerans"]
# üst dur dili (B5)
UD = TUS["ust_dur"]
def dil_noktalari(R0, R1, n=11):
    Rs = np.linspace(R0, R1, n); xs = np.linspace(UD["x"][0], UD["x"][1], n); RR, XX = np.meshgrid(Rs, xs)
    return XX.ravel(), (UD["yay_merkezi_xz"][1] - np.sqrt(RR ** 2 - XX ** 2)).ravel()
R_pen = 80.0 - PEN["kontur_ofseti"]
Xd, Zd = dil_noktalari(R_pen, UD["R"]["dil_uc"])
bos_dil = float(np.nanmin(ic_y(Xd, Zd) - UD["dil_y"][1]))
aralik("Üst dur dili üstü – kabuk iç yüzü (bant altı, tasarım konumu)", bos_dil, 0.03, 0.08)
enaz("Üst dur dili bant altına girer (dil ucu R – pencere ön kenarı R)", UD["R"]["dil_uc"] - R_pen, 0.4)
enaz("Üst dur dili ucu – kabuk iç duvarı (yatay)", (80.0 - ET) - UD["R"]["dil_uc"], 0.3)
enaz("Üst dur bağı tuş çizgisi içinde (tuş çizgisi R – bağ dış R)", (80.0 - TC_["kontur_ofseti"]) - UD["R"]["bag_dis"], 0.15)
# üst durda dönme açısı: dil üstü kabuk iç yüzüne değene kadar ön yukarı
Xa, Za = dil_noktalari(R_pen - 0.2, UD["R"]["dil_uc"], 9)
phi_dur = None
for phi in np.linspace(0, 0.01, 101):
    Zr, Yr = tus_dondur(Za, np.full_like(Za, UD["dil_y"][1]), -phi)
    disari = K.kontur.sdf(Xa, Zr) < PEN["kontur_ofseti"]          # pencere ön kenarının dışı = bant altı
    if np.any(disari & (Yr >= ic_y(Xa, Zr))):
        phi_dur = phi; break
phi_dur = 0.01 if phi_dur is None else phi_dur
aralik("Üst durda nub – plunger boşluğu (dinlenme konumu)", BPL + phi_dur * (ZH - nb["z"]), 0.15, 0.3)
enfazla("Üst durda tuş ön ucu kalkması", phi_dur * (ZH + 44.6), 0.2)
Zr, Yr = tus_dondur(Za, np.full_like(Za, UD["dil_y"][0]), TH_TUS)
enaz("Üst dur dili (tam strok) – alt kabuk dudağı", float(Yr.min()) - ALT["dudak"]["y"][1], 1.0)
Xg_, Zg_ = dil_noktalari(UD["R"]["bag_ic"], UD["R"]["bag_dis"], 7)
gomme("Üst dur bağı", Xg_, Zg_, UD["bag_y"][1], TET)
# takma: tuş dil ucu çevresinde döndürülerek iner; arka kenar pencere arka kenarını geçmemeli
Pz = UD["yay_merkezi_xz"][1] - math.sqrt(UD["R"]["dil_uc"] ** 2 - 16.0 ** 2); Py = UD["dil_y"][1]
ark_z = TC_["arka_z"]; ark_y = float(dis_y(16.0, ark_z))
dzp, dyp = ark_z - Pz, ark_y - Py
zmax = max(Pz + dzp * math.cos(b) - dyp * math.sin(b) for b in np.linspace(0, 0.35, 71))
enaz("Takma: dil ucu çevresinde döndürülürken tuş arka kenarı – pencere arka kenarı (Z)", PEN["arka_z"] - zmax, 0.3)
# pencere kenarı boşluğu
xs = np.linspace(5, 32, 1100); zs = np.linspace(-50, 22, 2600)
X, Z = np.meshgrid(xs, zs); X = X.ravel(); Z = Z.ravel()
ti = tus_ici(X, Z)
a = K.kontur.sdf(X, Z)
pen_mesafe = np.minimum(np.minimum(a - PEN["kontur_ofseti"], X - PEN["ic_x"]), PEN["arka_z"] - Z)
tus_mesafe = np.minimum(np.minimum(a - TC_["kontur_ofseti"], X - TC_["ic_x"]), TC_["arka_z"] - Z)
sinir = ti & (tus_mesafe < 0.03)
gmin = float(pen_mesafe[sinir].min()); gmax = float(np.percentile(pen_mesafe[sinir], 95))
esit("Tuş pencere kenarı boşluğu (en az)", gmin, 0.35, 0.03)
esit("Tuş pencere kenarı boşluğu (düz kenarlarda, %95)", gmax, 0.35, 0.04)
enaz("Orta şerit genişliği (yarık – tuş penceresi)", PEN["ic_x"] - YR["x"][1], 1.6)
enaz("Tuş penceresi dış bandı (kontur → pencere, yatay)", PEN["kontur_ofseti"], 1.6)
# menteşe (tam sırt radyusu eşiyle)
mk = UST["mentese_kulaklari"]; tk = TUS["mentese"]["tus_kulaklari"]
gx = min(tk[0]["x"][0] - mk[0]["x"][1], mk[1]["x"][0] - tk[1]["x"][1])
esit("Menteşe: tuş kulağı – kabuk kulağı X boşluğu", gx, 0.3, 0.01)
for i, k in enumerate(mk):
    X, Z = izgara(k["x"][0], k["x"][1], k["on_parca"]["z"][0], k["on_parca"]["z"][1])
    alt_t = ic_y_tam_alt(X, Z, TET) - tus_inis(Z)
    enaz("Menteşe kabuk kulağı %d ön parça üstü – tuş alt yüzü (tam strok, menteşe oynaması 0.125 düşülmüş) [tam %s]" % (i + 1, RSA),
         float(np.nanmin(alt_t) - k["on_parca"]["y"][1]) - 0.125, 0.5)
    X, Z = izgara(k["x"][0], k["x"][1], k["arka_parca"]["z"][0], k["arka_parca"]["z"][1])
    gomme_sec("Menteşe kabuk kulağı %d arka parça" % (i + 1), X, Z, k["arka_parca"]["y"][1], ET, k["arka_parca"].get("kirpma"), tam=True)
    enaz("Menteşe kabuk kulağı %d arka parça pencerenin arkasında" % (i + 1), k["arka_parca"]["z"][0] - PEN["arka_z"], 0.0)
    enaz("Menteşe kabuk kulağı %d ön parça: pim deliği üstü et" % (i + 1), k["on_parca"]["y"][1] - (YH + k["delik_cap"] / 2), 0.8)
for i, k in enumerate(tk):
    X, Z = izgara(k["x"][0], k["x"][1], k["z"][0], k["z"][1])
    gomme_sec("Menteşe tuş kulağı %d" % (i + 1), X, Z, k["y"][1], TET, k.get("kirpma"), tam=True, kaynasma=0.2)
    enaz("Menteşe tuş kulağı %d tuş çizgisi içinde (X)" % (i + 1), min(k["x"][0] - TC_["ic_x"], float(np.min(K.kontur.sdf(np.array([k["x"][1]]), np.array([k["z"][0]])))) - TC_["kontur_ofseti"]), 0.0)
enaz("Menteşe ekseni – tuş kulağı üst malzeme (eksen → tuş iç yüzü) [tam %s]" % RSA, float(np.nanmin(ic_y_tam_alt(*izgara(tk[0]["x"][0], tk[1]["x"][1], 16.0, 20.0), TET))) - YH - TUS["mentese"]["pim_cap"] / 2, 1.5)
# pim (B9)
pim_x = TUS["mentese"]["pim_x"]
# sürüm 3.2 (düzeltme turu 3): kör delik dibi = omuz + 118° uç konisi; ölçüt koninin ucu (SW'de 12.0'da uç kulak 2 dış yüzünü deliyordu)
_der = TUS["mentese"]["kabuk_delik_derinlik"]; _omuz = mk[0]["x"][0] + _der; _uc = _omuz + (mk[1]["delik_cap"] / 2) / math.tan(math.radians(59))
enaz("Menteşe pim deliği uç konisi kulak 2 içinde (kulak dış yüzü – koni ucu)", mk[1]["x"][1] - _uc, 0.3)
enaz("Menteşe pimi ucu delik omzunda değil (omuz – pim ucu)", _omuz - pim_x[1], 0.05)
enaz("Menteşe pimi kulak 2'de tutunma boyu (sürüm 3.2: eşik 1.2 → 1.0, uç konisi eti için; lider onayına)", pim_x[1] - mk[1]["x"][0], 1.0)
enaz("Menteşe pimi takma yolu: kabuk kulakları arası boş X – pim boyu", 2 * mk[0]["x"][0] - (pim_x[1] - pim_x[0]), 3.0)

# ================================================================== 5. DPI
DP = UST["dpi"]; pl4 = BIL["SW4"]["pl"]; sw4 = BIL["SW4"]
esit("DPI flanş alt – SW4 plunger", DP["flans_alt_y"] - pl4[1], BPL, 0.01)
HL = DP.get("dur_halkasi")
dur_alt_dpi = HL["y"][0] if HL else DP["flans_alt_y"]
esit("DPI dur halkası alt – SW4 gövde üstü (strok durdurucu, lider S1: %.1f)" % STROK, dur_alt_dpi - sw4["mx"][1], STROK, 0.01)
basilma_dpi = (dur_alt_dpi - sw4["mx"][1]) - BPL
_pm4 = O["pcb_sw"]["bilesenler"]["SW4"]["plunger_min"]; _px4 = O["pcb_sw"]["bilesenler"]["SW4"]["plunger_max"]
kose_satirlari("DPI (SW4, öteleme)", [("(x %.2f; z %.3f)" % (xk, zk), (dur_alt_dpi - sw4["mx"][1]) - (DP["flans_alt_y"] - pl4[1])) for xk in (_pm4[0], _px4[0]) for zk in (_pm4[2], _px4[2])])
enaz("DPI: durda plunger basılması ≥ PT 0.5 + 0.1 (kesin çalışır)", basilma_dpi, PT + 0.1)
enfazla("DPI: durda plunger basılması ≤ PT 0.5 + OT_en_az 0.25 (lider S1)", basilma_dpi, PT + OT)
if HL:
    plk = BIL["SW4_plunger"]
    kose = max(math.hypot(x - DP["eksen_xz"][0], z - DP["eksen_xz"][1]) for x in (plk["mn"][0], plk["mx"][0]) for z in (plk["mn"][2], plk["mx"][2]))
    enaz("DPI dur halkası iç yüzü – SW4 plunger köşesi (radyal)", HL["ic_cap"] / 2 - kose, 0.3)
    enaz("DPI dur halkası SW4 gövde üstüne tam oturur (gövde kenarı – halka dış yüzü, XZ)",
         min(DP["eksen_xz"][0] - HL["dis_cap"] / 2 - sw4["mn"][0], sw4["mx"][0] - DP["eksen_xz"][0] - HL["dis_cap"] / 2,
             DP["eksen_xz"][1] - HL["dis_cap"] / 2 - sw4["mn"][2], sw4["mx"][2] - DP["eksen_xz"][1] - HL["dis_cap"] / 2), 0.2)
    esit("DPI dur halkası üstü = flanş altı (flanşa bitişik)", HL["y"][1] - DP["flans_alt_y"], 0.0, 0.001)
    enaz("DPI dur halkası et (dış − iç) / 2", (HL["dis_cap"] - HL["ic_cap"]) / 2, 0.6)
    enaz("DPI dur halkası – tekerlek", max(0.0, math.hypot((DP["eksen_xz"][1] - HL["dis_cap"] / 2) - TC[2], HL["y"][0] - TC[1]) - TR), 0.5)
esit("DPI flanş üstü = tüp altı (üst dur, içeriden dayanır)", DP["tup_alt_y"] - DP["flans_ust_y"], 0.0, 0.001)
r_d = DP["kilavuz_delik_cap"] / 2
web = (DP["eksen_xz"][1] - r_d) - YR["z"][1]
enaz("DPI deliği – tekerlek yarığı arası et", web, 2.5)
_tz = DP["eksen_xz"][1] - DP["tup_dis_cap"] / 2
enaz("DPI tüpü – tekerlek", float(min(math.hypot(_tz - TC[2], y - TC[1]) - TR for y in np.linspace(DP["tup_alt_y"], DP["tup_ust_y"], 30))), 0.5)
enaz("DPI flanşı – tekerlek", math.hypot(0, max(0.0, math.hypot((DP["eksen_xz"][1] - DP["flans_cap"] / 2) - TC[2], DP["flans_alt_y"] - TC[1]) - TR)), 0.5)
X, Z = daire(DP["eksen_xz"][0], DP["eksen_xz"][1], DP["sap_cap"] / 2)
enaz("DPI sapı tam basışta dış yüzeyden çıkıntı", DP["sap_ust_y"] - STROK - float(np.nanmax(dis_y(X, Z))), 0.2)
gomme_sec("DPI kılavuz tüpü", *daire(DP["eksen_xz"][0], DP["eksen_xz"][1], DP["tup_dis_cap"] / 2), DP["tup_ust_y"], ET, DP.get("tup_kirpma"))
enaz("DPI sap–kılavuz deliği çap boşluğu (kayar)", DP["kilavuz_delik_cap"] - DP["sap_cap"], 0.2 * 2 - 0.001)
enaz("DPI flanşı kılavuz deliğinden büyük (tutucu)", DP["flans_cap"] - DP["kilavuz_delik_cap"], 1.0)
en = min(((kutu_kutu([DP["eksen_xz"][0] - DP["tup_dis_cap"] / 2, DP["tup_alt_y"], DP["eksen_xz"][1] - DP["tup_dis_cap"] / 2], [DP["eksen_xz"][0] + DP["tup_dis_cap"] / 2, DP["tup_ust_y"], DP["eksen_xz"][1] + DP["tup_dis_cap"] / 2], v["mn"], v["mx"]), k) for k, v in BIL.items()))
enaz("DPI tüpü – bileşenler (en kötü: %s)" % en[1], en[0], 0.5)

# ================================================================== 6. Yan tuş kolu
P = np.array(YAN["pivot_xy"]); TH_K = YAN["theta_tam_strok_rad"]
ks = YAN["kesit_xy"]
def dikd(x0, x1, y0, y1, n=12):
    xs = np.linspace(x0, x1, n); ys = np.linspace(y0, y1, n)
    return np.concatenate([np.c_[xs, np.full(n, y0)], np.c_[xs, np.full(n, y1)], np.c_[np.full(n, x0), ys], np.c_[np.full(n, x1), ys]])
def cember(c, r, n=40):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False); return np.c_[c[0] + r * np.cos(t), c[1] + r * np.sin(t)]
def dondur(pts, th):
    """Basma yönü: saat yönü (kol ucu aşağı) -> açı -th. th < 0: ped dışa/aşağı (yerçekimi yönü)."""
    c, s = math.cos(-th), math.sin(-th); d = pts - P
    return P + np.c_[c * d[:, 0] - s * d[:, 1], s * d[:, 0] + c * d[:, 1]]
zl = YAN["z_yerel"]
parcalar = {
    "göbek": (cember(ks["gobek"]["merkez"], ks["gobek"]["R"]), zl["gobek_baglanti"]),
    "bağlantı": (dikd(*ks["baglanti"]["x"], *ks["baglanti"]["y"]), zl["gobek_baglanti"]),
    "ped": (dikd(*ks["ped"]["x"], *ks["ped"]["y"]), zl["ped"]),
    "kol": (dikd(*YAN["kol"]["x"], *YAN["kol"]["y"]), zl["kol"]),
    "durdurucu": (dikd(*YAN["durdurucu"]["x"], *YAN["durdurucu"]["y"]), YAN["durdurucu"]["z_yerel"]),
    "nub": (dikd(YAN["nub"]["x"] - 1.25, YAN["nub"]["x"] + 1.25, YAN["nub"]["uc_y"], YAN["nub"]["ust_y"]), [-1.25, 1.25]),
}
# ağırlık merkezi (B6): pivota göre dx < 0 ise yerçekimi ped'i dışa/aşağı, pencere alt kenarına (dinlenme dayanağı) bastırır
hac = []
r_ = ks["gobek"]["R"]; hac.append((math.pi * (r_ * r_ - 1.0), np.array(ks["gobek"]["merkez"]), zl["gobek_baglanti"][1] - zl["gobek_baglanti"][0]))
for kut, zr in ((ks["baglanti"], zl["gobek_baglanti"]), (ks["ped"], zl["ped"]), (YAN["kol"], zl["kol"]), (YAN["durdurucu"], YAN["durdurucu"]["z_yerel"])):
    A_ = (kut["x"][1] - kut["x"][0]) * (kut["y"][1] - kut["y"][0]); hac.append((A_, np.array([sum(kut["x"]) / 2, sum(kut["y"]) / 2]), zr[1] - zr[0]))
V_ = sum(A_ * l for A_, c_, l in hac); G_ = sum(A_ * l * c_ for A_, c_, l in hac) / V_
enfazla("Yan tuş ağırlık merkezi pivotun dışında (dx < 0: ped dayanağa oturur)", float(G_[0] - P[0]), -0.5)
for ornek, sw in zip(YAN["ornekler"], ("SW5", "SW6")):
    zc = ornek["z_merkez"]; ad0 = ornek["ad"]
    pl = BIL[sw]["pl"]
    esit("%s nub – plunger (dinlenme = dayanak konumu)" % ad0, YAN["nub"]["uc_y"] - pl[1], BPL, 0.01)
    enaz("%s nub merkezi – plunger merkezi uyumu (0.1 – fark)" % ad0, 0.1 - math.hypot(YAN["nub"]["x"] - pl[0], zc - pl[2]), 0.0)
    xfar = YAN["durdurucu"]["x"][1]
    th_dur = dur_aci_rijit(P[0], P[1], xfar, YAN["durdurucu"]["y"][0], BIL[sw]["mx"][1])     # sürüm 3.3: kesin rijit dönme
    inis_kol = (P[1] - YAN["nub"]["uc_y"]) * (1 - math.cos(th_dur)) + (YAN["nub"]["x"] - P[0]) * math.sin(th_dur)
    _pm = O["pcb_sw"]["bilesenler"][sw]["plunger_min"]; _px = O["pcb_sw"]["bilesenler"][sw]["plunger_max"]
    kose_yan = [("(x %.2f; z %.3f)" % (xk, zk), basilma_rijit(P[0], P[1], th_dur, YAN["nub"]["uc_y"], xk, pl[1])) for xk in (_pm[0], _px[0]) for zk in (_pm[2], _px[2])]
    esit("%s durdurucu oturduğunda en çok basılan plunger kenarında iniş (Strok + KenarEk = %.3f; düzeltme turu 3)" % (ad0, STROK + YAN.get("kenar_ek", 0.0)), max(k[1] for k in kose_yan) + BPL, STROK + YAN.get("kenar_ek", 0.0), 0.005)
    kose_satirlari(ad0, kose_yan)
    esit("%s dur açısı (olculer.json theta_tam_strok_rad ile bağımsız rijit çözüm)" % ad0, th_dur, YAN["theta_tam_strok_rad"], 0.001)
    enaz("%s durdurucu – SW gövdesi kenarından pay (D2F tol. ±0.4)" % ad0, min(YAN["durdurucu"]["x"][0] - BIL[sw]["mn"][0], BIL[sw]["mx"][0] - YAN["durdurucu"]["x"][1]), 0.5)
    aralik("%s ped çıkıntısı (ped merkezinde; araştırma 0.8–1.5)" % ad0, ornek["cikinti"], 0.8, 1.5)
    aralik("%s ped çıkıntısı (ön/arka uçlarda)" % ad0, min(ornek["cikinti_on_arka_uc"]), 0.6, 1.8)
    aralik("%s ped çıkıntısı (ön/arka uçlarda, en büyük)" % ad0, max(ornek["cikinti_on_arka_uc"]), 0.6, 1.8)
    enaz("%s çalışma anında ped çıkıntısı (nub inişi 0.7)" % ad0, ornek["cikinti"] - (BPL + PT) / (YAN["nub"]["x"] - P[0]) * (21.0 - P[1]), 0.2)
    for durum, th in (("dinlenme", 0.0), ("tam basılı", TH_K)):
        en = (1e9, None)
        for pad, (pts, zr) in parcalar.items():
            q = dondur(pts, th); z0, z1 = zc + zr[0], zc + zr[1]
            for k, v in BIL.items():
                if k == sw + "_plunger" and (pad == "nub" or th > 0): continue
                if pad in ("durdurucu", "nub") and k == sw and th > 0: continue
                dz = max(0.0, v["mn"][2] - z1, z0 - v["mx"][2])
                dxy = nokta_dikdortgen(q[:, 0], q[:, 1], v["mn"][0], v["mx"][0], v["mn"][1], v["mx"][1])
                ins = np.any((q[:, 0] > v["mn"][0]) & (q[:, 0] < v["mx"][0]) & (q[:, 1] > v["mn"][1]) & (q[:, 1] < v["mx"][1]))
                dd = math.hypot(dz, 0.0 if ins else float(dxy.min()))
                if dd < en[0]: en = (dd, "%s/%s" % (pad, k))
        enaz("%s (%s) – bileşenler (en kötü: %s)" % (ad0, durum, en[1]), en[0], 0.3)
        en = 1e9
        for pad, (pts, zr) in parcalar.items():
            q = dondur(pts, th)
            en = min(en, float(nokta_dikdortgen(q[:, 0], q[:, 1], -24.892, 24.892, H_PCB, YKU).min()))
        enaz("%s (%s) – kart" % (ad0, durum), en, 0.5)
        q = dondur(np.vstack([parcalar["göbek"][0], parcalar["bağlantı"][0]]), th)
        zz = np.linspace(zc + zl["gobek_baglanti"][0], zc + zl["gobek_baglanti"][1], 5)
        s = min(float((K.sdf(q[:, 0], q[:, 1], np.full(len(q), z)) - ET).min()) for z in zz)
        enaz("%s (%s) göbek/bağlantı – kabuk iç duvarı" % (ad0, durum), s, 0.3)
    yp = UST["yan_tus_pencereleri"]; zr = yp["z"][0] if sw == "SW5" else yp["z"][1]
    q = dondur(parcalar["ped"][0], TH_K)
    enaz("%s ped tam basılı – pencere üst kenarı" % ad0, yp["y"][1] - float(q[:, 1].max()), 0.3)
    esit("%s ped alt yüzü – pencere alt kenarı (dinlenme dayanağı, temas)" % ad0, ks["ped"]["y"][0] - yp["y"][0], 0.0, 0.001)
    xs_d = np.linspace(-34.0, -20.0, 1401); s_d = K.sdf(xs_d, np.full_like(xs_d, ks["ped"]["y"][0] - 0.05), np.full_like(xs_d, zc + sum(zl["ped"]) / 2))
    x_duvar_ic = float(xs_d[s_d >= ET].min()) if (s_d >= ET).any() else -29.0      # dayanak kenarının iç ucu (sol duvar iç yüzü)
    alt_pts = parcalar["ped"][0]; alt_pts = alt_pts[(np.abs(alt_pts[:, 1] - ks["ped"]["y"][0]) < 1e-6) & (alt_pts[:, 0] <= x_duvar_ic)]
    q5 = dondur(alt_pts, 0.02)
    enaz("%s basınca (0.02 rad) ped dayanak kenarından kalkar (duvar bölgesindeki ped alt yüzü)" % ad0, float(q5[:, 1].min()) - ks["ped"]["y"][0], 0.01)
    esit("%s ped – pencere ön/arka kenarı" % ad0, zr[1] - (zc + zl["ped"][1]), 0.35, 0.01)
bilgi("BİLGİ (düzeltme turu 3): yan tuş nub ortasında iniş %.3f (önceki ölçüt STROK %.1f); pim plunger'a 7.0…8.2 uzak olduğundan kenarlar arası basılma farkı %.3f, 0.6…0.75 aralığına ancak sığar" % (inis_kol, STROK, max(k[1] for k in kose_yan) - min(k[1] for k in kose_yan)))
# sol tuş – yan tuş eşzamanlı tam basış (A1): 3B ölçüm SW montajında (Düzeltme 3 / m1_olcum.ps1); pah kabuk içinde mi
SP = YAN.get("sol_tus_bosluk_pahi")
if SP:
    enaz("Sol tuş ↔ yan tuş 1, ikisi tam basılı (SW Measure, düzeltme turu 3) [hedef 0.3]", SP["sw_olcum_iki_tus_basili"], SP["hedef"])
    enaz("Sol tuş ↔ yan tuş 1, yalnız sol tuş basılı (SW Measure)", SP["sw_olcum_yalniz_sol_basili"], SP["hedef"])
    _zf = YAN["ornekler"][0]["z_merkez"] + zl["ped"][0]
    _xs = np.linspace(-34.0, -26.0, 1601); _sd = K.sdf(_xs, np.full_like(_xs, SP["kose_yz"][0]), np.full_like(_xs, _zf))
    _xdis = float(_xs[_sd >= 0].min())
    enaz("Sol tuş boşluk pahı kabuk dış yüzünün içinde başlar (pah x başı – kabuk dış yüzü x, ped üst-ön köşesinde)", SP["x_bas"] - _xdis, 1.0)
    enfazla("Sol tuş boşluk pahı ped dış yüzüne ulaşmaz (pah x başı – ped dış x; negatif değil)", -(SP["x_bas"] - ks["ped"]["x"][0]), -2.0)
yp = UST["yan_tus_pencereleri"]
enaz("Yan tuş pencereleri arası et", yp["z"][1][0] - yp["z"][0][1], 1.6)
yk = UST["yan_pim_kulaklari"]
z_kol = [(o["z_merkez"] + zl["gobek_baglanti"][0], o["z_merkez"] + zl["gobek_baglanti"][1]) for o in YAN["ornekler"]]
bos = [z_kol[0][0] - yk[0]["z"][1], yk[1]["z"][0] - z_kol[0][1], z_kol[1][0] - yk[1]["z"][1], yk[2]["z"][0] - z_kol[1][1]]
aralik("Yan kol göbeği – pim kulakları Z boşluğu (en az)", min(bos), 0.3, 0.6)
for o in YAN["ornekler"]:
    z0, z1 = o["z_merkez"] + zl["ped"][0], o["z_merkez"] + zl["ped"][1]
    for k in yk:
        if k["z"][1] > z0 and k["z"][0] < z1:
            enaz("%s ped altı – yan pim kulağı üstü (Z örtüşen kulak)" % o["ad"], ks["ped"]["y"][0] - k["y"][1], 1.0)
for i, k in enumerate(yk):
    X = np.full(9, k["x"][0]); Y = np.repeat(np.array(k["y"][0:1] + [sum(k["y"]) / 2] + k["y"][1:]), 3); Z = np.tile(np.linspace(k["z"][0], k["z"][1], 3), 3)
    s = K.sdf(X, Y, Z)
    enaz("Yan pim kulağı %d dış ucu – dış yüzey (taşmaz)" % (i + 1), float(s.min()), 0.4)
    enaz("Yan pim kulağı %d dış ucu – iç yüzey (kaynaşır)" % (i + 1), float(ET - s.max()), 0.3)
    en = min(((kutu_kutu([k["x"][0], k["y"][0], k["z"][0]], [k["x"][1], k["y"][1], k["z"][1]], v["mn"], v["mx"]), kk) for kk, v in BIL.items()))
    enaz("Yan pim kulağı %d – bileşenler (en kötü: %s)" % (i + 1, en[1]), en[0], 0.5)

# ================================================================== 7. Insert kuleleri (sürüm 2: ön kulelerde insert D2F üstünde)
def centik_uzaklik(k):
    c = np.array(k["merkez_xz"]); em = 1e9
    for ct_ in k["centikler"]:
        dx = max(ct_["x"][0] - c[0], c[0] - ct_["x"][1], 0); dz = max(ct_["z"][0] - c[1], c[1] - ct_["z"][1], 0)
        em = min(em, math.hypot(dx, dz))
    return em
def kule_noktalari(k, centikli, n=48):
    c = np.array(k["merkez_xz"]); t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    pts = np.c_[c[0] + k["cap"] / 2 * np.cos(t), c[1] + k["cap"] / 2 * np.sin(t)]
    keep = np.ones(len(pts), bool)
    if centikli:
        for ct_ in k["centikler"]:
            keep &= ~((pts[:, 0] >= ct_["x"][0]) & (pts[:, 0] <= ct_["x"][1]) & (pts[:, 1] >= ct_["z"][0]) & (pts[:, 1] <= ct_["z"][1]))
    return pts[keep]
def kule_bilesen(k, y0, y1, centikli):
    c = k["merkez_xz"]; pts = kule_noktalari(k, centikli); en = (1e9, None)
    for kk, v in BIL.items():
        dy = max(0.0, v["mn"][1] - y1, y0 - v["mx"][1])
        dxz = float(nokta_dikdortgen(pts[:, 0], pts[:, 1], v["mn"][0], v["mx"][0], v["mn"][2], v["mx"][2]).min())
        ins = np.any((pts[:, 0] > v["mn"][0]) & (pts[:, 0] < v["mx"][0]) & (pts[:, 1] > v["mn"][2]) & (pts[:, 1] < v["mx"][2]))
        kose = np.array([[v["mn"][0], v["mn"][2]], [v["mn"][0], v["mx"][2]], [v["mx"][0], v["mn"][2]], [v["mx"][0], v["mx"][2]]])
        icd = np.hypot(kose[:, 0] - c[0], kose[:, 1] - c[1]) < k["cap"] / 2 - 0.01
        icinde = np.any(icd) and not (centikli and any(all(ct_["x"][0] <= q[0] <= ct_["x"][1] and ct_["z"][0] <= q[1] <= ct_["z"][1] for q in kose[icd]) for ct_ in k["centikler"]))
        dd = 0.0 if (ins or icinde) and dy == 0 else math.hypot(dy, dxz)
        if dd < en[0]: en = (dd, kk)
    return en
for k in UST["insert_kuleleri"]:
    c = k["merkez_xz"]; ad0 = "Kule (%.2f, %.2f)" % (c[0], c[1])
    cy = k["centik_y"]; ins = k["insert_delik"]; Rk = k["cap"] / 2; em = centik_uzaklik(k)
    en = kule_bilesen(k, cy[0], cy[1], True)
    enaz("%s alt bölüm (çentikli) – bileşenler (en kötü: %s)" % (ad0, en[1]), en[0], 0.2)
    if k["y"][1] > cy[1] + 1e-6:
        en = kule_bilesen(k, cy[1], k["y"][1], False)
        enaz("%s üst bölüm (tam Ø6) – bileşenler (en kötü: %s)" % (ad0, en[1]), en[0], 0.2)
    ins_centikte = ins["y"][0] < cy[1] - 1e-6
    et_ins = (min(Rk, em) if ins_centikte else Rk) - k["insert_dis_cap"] / 2
    esik = k.get("insert_et_esik", 0.8)
    etiket = "(lider sapması S2, kural 0.8) " if esik < 0.8 else ""
    enaz("%s %sinsert çevresi et (insert dış Ø%.1f, çentik dahil)" % (ad0, etiket, k["insert_dis_cap"]), et_ins, esik)
    if k.get("vida_gecis"):
        enaz("%s vida geçişi Ø%.1f çevresi et (çentik dahil)" % (ad0, k["vida_gecis"]["cap"]), min(Rk, em) - k["vida_gecis"]["cap"] / 2, 0.8)
        enaz("%s insert omzu çentik üstünde (insert çentiksiz bölümde)" % ad0, ins["y"][0] - cy[1], 0.1)
        # tam stroktaki sağ tuşun iç yüzü (3B döndürülmüş) kule üstünde
        xs_ = np.linspace(abs(c[0]) - 4, abs(c[0]) + 4, 60); zs_ = np.linspace(c[1] - 5, c[1] + 5, 60)
        XX, ZZ = np.meshgrid(xs_, zs_); XX = XX.ravel(); ZZ = ZZ.ravel(); m = tus_ici(XX, ZZ)
        Zr, Yr = tus_dondur(ZZ[m], ic_y(XX[m], ZZ[m], TET), TH_TUS)
        kk_ = np.hypot(XX[m] - abs(c[0]), Zr - c[1]) <= Rk
        enaz("%s üstü – tuş alt yüzü (tam strok, 3B)" % ad0, float(Yr[kk_].min()) - k["y"][1], 0.5)
        v_uc = ALT["y"][0] + 16.0
        aralik("%s M2×16 vida ucu (insert y %.2f…%.2f, delik üstü %.2f)" % (ad0, ins["y"][0], ins["y"][0] + 3.0, ins["y"][1]), v_uc, ins["y"][0] + 2.5, ins["y"][1] - 0.3)
    else:
        v_uc = ALT["y"][0] + 10.0
        aralik("%s M2×10 vida ucu (insert boyu içinde)" % ad0, v_uc, YKU + 2.5, ins["y"][1] - 0.3)
        # sürüm 3.2 (düzeltme turu 3): kör insert deliğinin 118° uç konisi üstünde kule tepesi eti (ısıl insert basılırken delinmesin)
        enaz("%s insert deliği uç konisi – kule tepesi eti" % ad0, k["y"][1] - (ins["y"][1] + (ins["cap"] / 2) / math.tan(math.radians(59))), 0.8)
        enaz("%s insert deliği boyu – insert boyu (M2×3)" % ad0, ins["derinlik"] - 3.0, 0.5)
    ag = k["ag"]
    en = min(((kutu_kutu([ag["x"][0], ag["y"][0], ag["z"][0]], [ag["x"][1], ag["y"][1], ag["z"][1]], v["mn"], v["mx"]), kk) for kk, v in BIL.items()))
    enaz("%s bağlantı ağı – bileşenler (en kötü: %s)" % (ad0, en[1]), en[0], 0.3)
    enaz("%s bağlantı ağı z eni (nervür)" % ad0, ag["z"][1] - ag["z"][0], 4.0)
    xe = ag["x"][1] if c[0] > 0 else ag["x"][0]
    Y = np.linspace(ag["y"][0], ag["y"][1], 5); Z = np.linspace(ag["z"][0], ag["z"][1], 3)
    YY, ZZ = np.meshgrid(Y, Z); s = K.sdf(np.full(YY.size, xe), YY.ravel(), ZZ.ravel())
    enaz("%s ağ ucu – dış yüzey (taşmaz)" % ad0, float(s.min()), 0.4)
    enaz("%s ağ ucu – iç yüzey (kaynaşır)" % ad0, float(ET - s.max()), 0.3)
kl = [k for k in UST["insert_kuleleri"] if k["merkez_xz"][0] < 0 and k["merkez_xz"][1] > 0][0]
zc2 = YAN["ornekler"][1]["z_merkez"]
en = 1e9
for th in (0.0, TH_K):
    for pad, (pts, zr) in parcalar.items():
        q = dondur(pts, th); z0, z1 = zc2 + zr[0], zc2 + zr[1]
        for mn, mx in (([kl["merkez_xz"][0] - 3, kl["y"][0], kl["merkez_xz"][1] - 3], [kl["merkez_xz"][0] + 3, kl["y"][1], kl["merkez_xz"][1] + 3]),
                       ([kl["ag"]["x"][0], kl["ag"]["y"][0], kl["ag"]["z"][0]], [kl["ag"]["x"][1], kl["ag"]["y"][1], kl["ag"]["z"][1]])):
            dz = max(0.0, mn[2] - z1, z0 - mx[2])
            dxy = float(nokta_dikdortgen(q[:, 0], q[:, 1], mn[0], mx[0], mn[1], mx[1]).min())
            ins_ = np.any((q[:, 0] > mn[0]) & (q[:, 0] < mx[0]) & (q[:, 1] > mn[1]) & (q[:, 1] < mx[1]))
            en = min(en, math.hypot(dz, 0.0 if ins_ else dxy))
enaz("Sol-arka kule/ağ – yan tuş geri kolu (dinlenme+basılı)", en, 0.5)

# ================================================================== 8. Yan pim takma yolları (B9: iki kısa pim)
YPIM = UST["yan_pim"]; rp = YPIM["cap"] / 2; px_, py_ = YPIM["xy"]
def pim_engel(z):
    """Pim ekseninde (x -26, y 14) z kesitinde: kabuk iç duvarı payı ve kule çakışması."""
    pts_x = np.array([px_ - rp, px_ - rp, px_, px_ + rp]); pts_y = np.array([py_ - rp, py_ + rp, py_ + rp, py_])
    s = float((K.sdf(pts_x, pts_y, np.full(4, z)) - ET).min())
    if s < 0.2: return True
    for k in UST["insert_kuleleri"]:
        c = k["merkez_xz"]
        if k["y"][1] > py_ - rp and k["y"][0] < py_ + rp:
            dx = max(0.0, abs(px_ - c[0]) - rp)
            if dx < k["cap"] / 2 and abs(z - c[1]) < math.sqrt((k["cap"] / 2) ** 2 - dx * dx):
                return True
    return False
for pim in YPIM["pimler"]:
    L_ = pim["z"][1] - pim["z"][0]
    if pim["ad"] == "Ön":
        z = pim["z"][0]
        while z > -48 and not pim_engel(z - 0.1): z -= 0.1
        bos_yol = pim["z"][0] - z
    else:
        z = pim["z"][1]
        while z < 74 and not pim_engel(z + 0.1): z += 0.1
        bos_yol = z - pim["z"][1]
    enaz("Yan pim (%s, %.2f mm) takma yolu: boş yol – pim boyu (itme payı)" % (pim["ad"], L_), bos_yol - L_, 3.0)
esit("Yan pimler orta kulakta uç uca (ön pim sonu = arka pim başı = orta kulak ortası)", YPIM["pimler"][0]["z"][1] - 0.5 * (yk[1]["z"][0] + yk[1]["z"][1]), 0.0, 0.01)
enaz("Yan pim ön: orta kulakta tutunma boyu", YPIM["pimler"][0]["z"][1] - yk[1]["z"][0], 3.0)

# ================================================================== 9. Direkler, taban, tekerlek cebi
enaz("Taban üstü – kart altı", H_PCB - taban_ust, 2.5)
enaz("Taban üstü – kart altı THT uçları (y %.3f)" % THT_UC_Y, THT_UC_Y - taban_ust, 1.0)
en = 1e9
for drk in ALT["direkler"]:
    c = drk["merkez_xz"]
    for (x, z) in THT:
        en = min(en, math.hypot(x - c[0], z - c[1]) - drk["cap"] / 2 - 0.6)
enaz("Direk – kart altı THT pin uçları (yatay, pin Ø1.2 varsayımı)", en, 0.5)
en = min(silindir_y_kutu(drk["merkez_xz"][0], drk["merkez_xz"][1], drk["cap"] / 2, drk["y"][0], drk["y"][1], [-TW, TC[1] - TR, TC[2] - TR], [TW, TC[1] + TR, TC[2] + TR]) for drk in ALT["direkler"])
enaz("Direk – tekerlek (kutu yaklaşığı)", en, 0.5)
esit("Direk boyu + ayar pulu = kart altı – taban üstü", ALT["direkler"][0]["y"][1] - ALT["direkler"][0]["y"][0] + ALT["pul_kalinlik"], H_PCB - taban_ust, 0.001)
dud = ALT["dudak"]
esit("Alt kabuk dudağı – üst kabuk iç duvarı (kayar geçme)", dud["dis_ofset"] - ET, 0.2, 0.001)
enaz("Dudak üstü – kule ağı altı", YKU - dud["y"][1], 1.0)
enaz("Taban et (ayak cebi altında)", (ALT["y"][1] - ALT["y"][0]) - ALT["ayak_cepleri"]["derinlik"], 1.6)
enaz("Taban et (tekerlek cebi altında)", (ALT["y"][1] - ALT["y"][0]) - TCB["derinlik"], 1.2)
enaz("Havşa derinliği < taban kalınlığı (havşa altında silindirik pay)", (ALT["y"][1] - ALT["y"][0]) - ALT["vida_delikleri"]["havsa_derinlik"], 0.5)
# kablo çıkışı (sürüm 3, lider S3): yalnız üst kabukta yarım-açık yuva, alt teğet birleşim çizgisinde
KB = UST["kablo_cikisi"]; kb_r = KB["cap"] / 2; kb_y = KB["merkez"][1]
esit("Kablo çıkışı alt teğeti = birleşim çizgisi (lider S3)", kb_y - kb_r, taban_ust, 0.001)
enaz("Kablo çıkışı merkezi y (lider S3: ≥ 4.65)", kb_y, 4.65)
denet("Kablo çıkışı yalnız üst kabukta (alt kabukta kablo kesimi yok; lider S3)", "üst" if KB.get("yalniz_ust_kabuk") else "iki", "yalnız üst", bool(KB.get("yalniz_ust_kabuk")) and "kablo_cikisi" not in ALT)
enaz("Kablo (en çok Ø%.1f) – yuva çap boşluğu" % KB["kablo_en_cok_cap"], KB["cap"] - KB["kablo_en_cok_cap"], 0.2)
enaz("Kablo – alt kabuk dudak boşluğu (yan pay)", ALT["dudak"]["kablo_boslugu_x"][1] - kb_r, 0.5)
zs_k = np.linspace(KB["kesim_baslangic_z"], 74.0, 300); xs_k = np.linspace(-kb_r, kb_r, 5)
XK, ZK = np.meshgrid(xs_k, zs_k); dyk = dis_y(XK.ravel(), ZK.ravel())
duvar = np.isfinite(dyk) & (K.kontur.sdf(XK.ravel(), ZK.ravel()) < ET + 0.5)       # arka duvar bandı
enaz("Kablo yuvası üstü – üst kabuk dış yüzü (arka duvar bandı, yuva eni boyunca)", float(np.nanmin(dyk[duvar])) - (kb_y + kb_r), 2.0)
kesim_k = ([-kb_r, taban_ust, KB["kesim_baslangic_z"]], [kb_r, kb_y + kb_r, 80.0])
ic_unsur = [([k["merkez_xz"][0] - 3, k["y"][0], k["merkez_xz"][1] - 3], [k["merkez_xz"][0] + 3, k["y"][1], k["merkez_xz"][1] + 3]) for k in UST["insert_kuleleri"]]
ic_unsur += [([k["ag"]["x"][0], k["ag"]["y"][0], k["ag"]["z"][0]], [k["ag"]["x"][1], k["ag"]["y"][1], k["ag"]["z"][1]]) for k in UST["insert_kuleleri"]]
ic_unsur += [([k["x"][0], k["y"][0], k["z"][0]], [k["x"][1], k["y"][1], k["z"][1]]) for k in UST["yan_pim_kulaklari"]]
enaz("Kablo kesim prizması – üst kabuk iç unsurları (kule, ağ, yan kulak)", min(kutu_kutu(kesim_k[0], kesim_k[1], a, b) for a, b in ic_unsur), 1.0)

# ================================================================== 10. Lens penceresi, ayak cepleri, tekerlek cebi
LP = ALT["lens_penceresi"]
lp_mn = [LP["merkez_xz"][0] - LP["boy_x"] / 2, LP["merkez_xz"][1] - LP["boy_z"] / 2]; lp_mx = [LP["merkez_xz"][0] + LP["boy_x"] / 2, LP["merkez_xz"][1] + LP["boy_z"] / 2]
lk = O["pcb_sw"]["kart"]["lens_kesigi"]
kap = min(lk["merkez_xz"][0] - lk["boy_x"] / 2 - lp_mn[0], lp_mx[0] - lk["merkez_xz"][0] - lk["boy_x"] / 2, lk["merkez_xz"][1] - lk["boy_z"] / 2 - lp_mn[1], lp_mx[1] - lk["merkez_xz"][1] - lk["boy_z"] / 2)
enaz("Lens penceresi kart lens kesiğini kapsar (her yan pay)", kap, 0.5)
esit("Lens penceresi merkezi – sensör optik merkezi", math.hypot(LP["merkez_xz"][0] - 0.0, LP["merkez_xz"][1] - 10.927), 0.0, 0.01)
def rect(c, bx, bz): return [c[0] - bx / 2, c[0] + bx / 2, c[1] - bz / 2, c[1] + bz / 2]
def rr_dist(a, b):
    dx = max(0, a[0] - b[1], b[0] - a[1]); dz = max(0, a[2] - b[3], b[2] - a[3]); return math.hypot(dx, dz)
lpr = rect(LP["merkez_xz"], LP["boy_x"], LP["boy_z"])
ay = ALT["ayak_cepleri"]["liste"]
enaz("Lens penceresi – ayak cepleri", min(rr_dist(lpr, rect(a["merkez_xz"], a["boy_x"], a["boy_z"])) for a in ay), 2.0)
hv = ALT["vida_delikleri"]
enaz("Lens penceresi – direk/havşa", min(rr_dist(lpr, rect(c, hv["havsa_cap"], hv["havsa_cap"])) for c in hv["konumlar_xz"]), 2.0)
enaz("Ayak cepleri – havşa delikleri", min(rr_dist(rect(a["merkez_xz"], a["boy_x"], a["boy_z"]), rect(c, hv["havsa_cap"], hv["havsa_cap"])) for a in ay for c in hv["konumlar_xz"]), 1.0)
tcr = [TCB["x"][0], TCB["x"][1], TCB["z"][0], TCB["z"][1]]
enaz("Tekerlek cebi – lens penceresi / ayak cepleri / havşalar", min([rr_dist(tcr, lpr)] + [rr_dist(tcr, rect(a["merkez_xz"], a["boy_x"], a["boy_z"])) for a in ay] + [rr_dist(tcr, rect(c, 5.0, 5.0)) for c in hv["konumlar_xz"]]), 2.0)
def rect_kontur_pay(r):
    xs = np.array([r[0], r[1], r[0], r[1], (r[0] + r[1]) / 2, (r[0] + r[1]) / 2]); zs = np.array([r[2], r[2], r[3], r[3], r[2], r[3]])
    return float(K.kontur.sdf(xs, zs).min())
enaz("Ayak cepleri – taban kenarı", min(rect_kontur_pay(rect(a["merkez_xz"], a["boy_x"], a["boy_z"])) for a in ay), 1.5)
enaz("Lens penceresi – taban kenarı", rect_kontur_pay(lpr), 3.0)
enaz("Havşa delikleri – taban kenarı", min(float(K.kontur.sdf(np.array([c[0]]), np.array([c[1]]))[0]) - hv["havsa_cap"] / 2 for c in hv["konumlar_xz"]), 1.5)
enaz("Tuş penceresi arka kenarı – yarık/DPI bölgesi arası (şerit) ", UST["tus_pencereleri"]["ic_x"] - (DP["eksen_xz"][0] + r_d), 1.6)
enaz("En küçük dışbükey eğrilik yarıçapı – et", min(O["kubbe"]["radyuslar"]["R_ust_kenar"], O["kubbe"]["radyuslar"]["R_sirt"], O["kubbe"]["kontur"]["R_kose"], O["kubbe"]["kesit"]["R_yan"], O["kubbe"]["siluet"]["R_son"]), ET + 0.5)

# ================================================================== 11. BİLGİ / RİSK (sayılmaz)
from scipy.spatial import cKDTree
from scipy import ndimage
def kesit_et(duzlem, deger, adim=0.2):
    if duzlem == "z":
        u = np.arange(-34, 34 + 1e-9, adim); v = np.arange(ALT["y"][1], 42, adim)
        U, V = np.meshgrid(u, v); S = K.sdf(U, V, np.full_like(U, deger))
    else:
        u = np.arange(-50, 76 + 1e-9, adim); v = np.arange(ALT["y"][1], 42, adim)
        U, V = np.meshgrid(u, v); S = K.sdf(np.full_like(U, deger), V, U)
    lab, _n = ndimage.label(S <= 0)
    kenar = set(np.unique(np.concatenate([lab[-1, :], lab[:, 0], lab[:, -1]]))) - {0}
    ic_ = ~np.isin(lab, list(kenar))
    sinir = ic_ & ~(np.roll(ic_, 1, 0) & np.roll(ic_, -1, 0) & np.roll(ic_, 1, 1) & np.roll(ic_, -1, 1))
    sinir[0, :] = False
    bos_ = S >= ET
    if not bos_.any() or not sinir.any():
        return None
    tr = cKDTree(np.c_[U[bos_], V[bos_]])
    dd, ii = tr.query(np.c_[U[sinir], V[sinir]])
    j = int(np.argmin(dd)); q = np.c_[U[sinir], V[sinir]][j]
    return float(dd[j]) + adim / 2, q
etler = []
for zz in (-40, -26, -17.7, -8, 0, 13, 26, 42, 56, 66):
    t = kesit_et("z", zz)
    if t is not None: etler.append(("z=%g" % zz, t[0], t[1]))
for xx in (0, 12, 20, 26):
    t = kesit_et("x", xx)
    if t is not None: etler.append(("x=%g" % xx, t[0], t[1]))
en = min(etler, key=lambda e: e[1])
bilgi("Kabuk et (model): %d kesitte en ince %.3f (%s, nokta %.2f, %.2f). SW kabuğu her yerde 2.0 yapar; 2.0'dan sapma MODEL HATASIDIR, geçti sayılmaz. "
      "Sapma bölgesi sırt radyusu ucu ile R6'nın kesiştiği yer (A1/A3); yakındaki hareketli parça yan tuş pedi (tam basılı en üst y %.2f, pencere üstü %.3f): pay ≥ 1.0." % (
          len(etler), en[1], en[0], en[2][0], en[2][1], float(dondur(parcalar["ped"][0], TH_K)[:, 1].max()), yp["y"][1]))
# Sırt kenarının duvara ulaştığı uçlar (A1 / DG6)
def kok(f, lo, hi, it=50):
    flo = f(lo)
    for _ in range(it):
        m = 0.5 * (lo + hi); fm = f(m)
        if (fm > 0) == (flo > 0): lo, flo = m, fm
        else: hi = m
    return 0.5 * (lo + hi)
Sx = lambda z: kok(lambda y: float(K.siluet.sdf(np.array(z), np.array(y))), 0.0, 60.0)
Cy = lambda x: kok(lambda y: float(K.kesit.sdf(np.array(x), np.array(y))), 0.0, 60.0)
Wz = lambda z: kok(lambda x: float(K.kontur.sdf(np.array(x), np.array(z))), 0.0, 40.0)
uclar = []
for z in np.arange(-6, 64.01, 0.5):
    ys_ = Sx(z)
    if Cy(0.0) <= ys_ or Cy(32.9) >= ys_:
        continue
    xe = kok(lambda x: Cy(x) - ys_, 0.0, 32.9); w = Wz(z)
    if xe < w: uclar.append((z, xe, w))
if uclar:
    bilgi("BİLGİ (DG6, SW'de kuruldu: %s teğet yayılım kapalı, lider S13): S∩C sırt kenarı z %.1f … %.1f arasında, x %.2f … %.2f; iki ucunda yan duvara ulaşır (uçta duvara pay %.2f / %.2f). "
          "Ön uçta radyus yüzü duvar–siluet kenarı boyunca z ≈ −32.6'ya kadar uzanan dar bir şerit verir (R7 ile aynı topoloji; görsel denetim önerilir)." % (
              RSA, uclar[0][0], uclar[-1][0], min(u[1] for u in uclar), max(u[1] for u in uclar), uclar[0][2] - uclar[0][1], uclar[-1][2] - uclar[-1][1]))
bilgi("RİSK (lider S1, kanıtsız): dur %.1f ile durda plunger basılması %.2f; OT payı %.2f. D2F OP toleransı ±%.1f en kötü yönde gelirse "
      "çalışma için PT + %.1f = %.2f gerekir, pay %.2f (tık kaçabilir). Gerçek D2F'de FP ve gövde yüksekliği ölçülünce STROK kesinleşir; "
      "tek sabit (olcu_uret.py STROK)." % (STROK, basilma_ana, basilma_ana - PT, D2F["OP_tolerans"], D2F["OP_tolerans"], PT + D2F["OP_tolerans"], OP_RISK))
if bil:
    bilgi("RİSK (lider S1): orta tık dur bileziği Ø%.1f × %.1f, Ø1.6 uçta 0.2 radyal basamak; FDM'de bu ölçek çözünürlük sınırında. "
          "Bilezik −X kaymada plunger'a %.2f yatay boşlukta iner: baskıdan sonra ölç." % (bil["cap"], bil["x"][1] - bil["x"][0], (bil["x"][0] - bos_sol) - pl_mx[0]))
bilgi("BİLGİ: tam sırt radyusu eşi (" + RSA + ", morfolojik açma) yalnız menteşe bölgesinde (x 8…23, z 14…25) kullanıldı; diğer radyus bölgelerinde analitik model SW'den ~0.2 sapabilir.")
bilgi("BİLGİ: dinlenme konumu = üst dur konumu. Fare düz dururken tuşlar ve tekerlek ağırlıkla plunger'a iner (boşluk 0); ters çevrilince üst dura kalkar.")

# ================================================================== çıktı
gecen = sum(1 for s in SATIRLAR if s[3]); kalan = len(SATIRLAR) - gecen
kalan_lider = sum(1 for s in SATIRLAR if not s[3] and ("[S" in s[0] or "lider S" in s[0] or "lider sapması" in s[0]))
gen = max(len(s[0]) for s in SATIRLAR)
out = ["DIY oyuncu faresi – boşluk, hareket ve montaj yolu denetimi (denetle.py, sürüm 3: lider yanıtları S1–S12)",
       "Kaynak: olculer.json + pcb_geometri.json; kubbe analitik SDF modeli (kubbe_geo.py) + menteşe bölgesinde tam sırt radyusu eşi (" + RSA + ")", ""]
out.append("%-*s | %-10s | %-22s | %s" % (gen, "Denetim", "Ölçülen", "Hedef", "Sonuç"))
out.append("-" * (gen + 50))
for ad, ol, hd, ok_ in SATIRLAR:
    out.append("%-*s | %-10s | %-22s | %s" % (gen, ad, ol, hd, "GEÇTİ" if ok_ else "KALDI"))
out.append("")
out.append("BİLGİ / RİSK (sayılmaz):")
out += ["- " + b for b in BILGI]
out.append("")
out.append("ÖZET: %d denetim, %d GEÇTİ, %d KALDI (KALDI'ların %d'i lider kararı satırı)" % (len(SATIRLAR), gecen, kalan, kalan_lider))
txt = "\n".join(out)
open(KOK + r"\02 Tasarım\denetim_cikti.txt", "w", encoding="utf-8").write(txt + "\n")
sys.stdout.reconfigure(encoding="utf-8")
print("\n".join(l for l in out if "KALDI" in l or l.startswith("ÖZET") or l.startswith("- ")))
