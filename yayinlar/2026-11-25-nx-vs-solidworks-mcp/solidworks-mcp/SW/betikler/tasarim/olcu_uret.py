# -*- coding: utf-8 -*-
"""DIY oyuncu faresi: tasarım ölçülerini üretir -> 02 Tasarım\\olculer.json (SW çerçevesi, mm).
Çalıştır: python -I olcu_uret.py
Çerçeve: SW X = kart X (sağ +), Y = yukarı (masa Y=0), Z = -kart Y (ön -, arka +).
KiCad global -> SW: xs = xg - 39.370 ; ys = zg + H_PCB ; zs = -(yg + 45.593).
"""
import json, math, importlib.util
import numpy as np

KOK = r"C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma"
spec = importlib.util.spec_from_file_location("kubbe_geo", KOK + r"\03 Betikler\tasarim\kubbe_geo.py")
kg = importlib.util.module_from_spec(spec); spec.loader.exec_module(kg)

PCB = json.load(open(KOK + r"\01 Analiz\pcb_geometri.json", encoding="utf-8"))

def r3(v):
    if isinstance(v, dict):
        return {k: r3(x) for k, x in v.items()}
    if isinstance(v, (list, tuple, np.ndarray)):
        return [r3(a) for a in v]
    if isinstance(v, (float, np.floating)):
        return round(float(v), 3)
    return v

# ------------------------------------------------------------------ sabitler
H_PCB = 5.85                 # kart alt yüzü (masadan)
KART_T = 1.595               # bileşen oturma düzlemi (STEP: gövde 1.51 + 0.085)
Y_KART_ALT = H_PCB
Y_KART_UST = H_PCB + KART_T  # 7.445 = kule alt yüzü (kartı sıkar)
ET = 2.0; TUS_ET = 1.6
B_TUS = 0.35; B_TEK = 0.6; B_KAYAR = 0.2; B_PLUNGER = 0.2
STROK = 0.9                  # sürüm 3 (lider S1): 0.2 boşluk + 0.5 PT + 0.2 OT; gerçek D2F ölçülünce kesinleşir
OT_PAYI = STROK - B_PLUNGER - 0.5
# sürüm 3.3 (düzeltme turu 3, görev A2): dönen parçalarda (yan tuş, orta tık) plunger kutusunun en çok basılan kenarında
# iniş = STROK + KENAR_EK; basılma her köşede 0.6 … 0.75 (kenar hesabı: temas yüzeyi rijit dönmüş, plunger kutusunun dört köşesi).
# SW denklemleriyle aynı bağıntı: T = dur açısının tanjantı (yaklaşık çözüm, kesinden fark < 3e-6), dur yüzü/bileziği kesin rijit dönmeyle.
KENAR_EK_YAN = 0.044; KENAR_EK_TEK = 0.04
BASILMA_SINIR = (0.6, 0.75)
def dur_tan(E, yn, Lc):
    """Lc·tan + yn·(sec − 1) = E çözümü (SW denklemi "DurEgim" ile aynı ifade)."""
    return (E - yn * (E / Lc) ** 2 / 2) / Lc
def basilma_don(px, py, th, y_temas, xc):
    """Dinlenmede y = y_temas olan düz temas çizgisi (px, py) çevresinde th (negatif = basma) dönünce, sabit x = xc'deki plunger basılması."""
    c, s = math.cos(th), math.sin(th); yr = y_temas - py
    u = (xc - px + yr * s) / c
    return PLUNGER_UST - (py + u * s + yr * c)
PLUNGER_UST = 13.445
Y_AYRIM = 2.4                # üst/alt kabuk birleşim çizgisi (= taban üstü)
Y_TABAN_ALT = 0.40

def g2s(p):
    xg, yg, zg = p
    return [xg - 39.370, zg + H_PCB, -(yg + 45.593)]

def kutu_g2s(mn, mx):
    a = g2s(mn); b = g2s(mx)
    return [min(a[0], b[0]), min(a[1], b[1]), min(a[2], b[2])], [max(a[0], b[0]), max(a[1], b[1]), max(a[2], b[2])]

# ------------------------------------------------------------------ PCB -> SW
bilesenler = {}
for b in PCB["bilesenler"]:
    g = b["global_kutu"]; p = b.get("govde_kutu_pinsiz", g)
    mn, mx = kutu_g2s(p["min"], p["max"])
    e = {"urun": b["urun"], "govde_min": r3(mn), "govde_max": r3(mx)}
    if g["min"][2] < 0:
        e["tht_uc_y"] = r3(g["min"][2] + H_PCB)
    if "plunger" in b:
        pl = b["plunger"]; a, c = kutu_g2s(pl["kutu_min"], pl["kutu_max"])
        e["plunger_ust"] = r3(g2s(pl["ust_merkez"])); e["plunger_min"] = r3(a); e["plunger_max"] = r3(c)
        e["govde_ust_y"] = r3(a[1])        # D2F gövde üstü (kutu üstü plunger'ı da içerir)
    bilesenler[b["ad"]] = e
# Dupont dişi fiş (USB1 başlığına dikey takılı): 4'lü gövde 10.16 x 2.54, başlık plastik üstünden 14 yüksek, +0.1 pay
u = bilesenler["USB1"]
y_plastik_ust = Y_KART_UST + 2.54
bilesenler["DUPONT_FIS"] = {"urun": "Dupont 1x4 dişi fiş (varsayım: gövde 14 mm, başlık plastiğine oturur)",
    "govde_min": r3([u["govde_min"][0] - 0.1, y_plastik_ust, u["govde_min"][2] - 0.1]),
    "govde_max": r3([u["govde_max"][0] + 0.1, y_plastik_ust + 14.0, u["govde_max"][2] + 0.1]),
    "kablo_payi_ust": 2.0}
ec = PCB["ozel"]["EC10E"]
enc_eksen_y = ec["mil_merkez_z_global"] + H_PCB           # 14.445
enc_eksen_z = -(ec["mil_uc1"][1] + 45.593)                 # -17.693
enc_gobek_x = sorted([ec["mil_uc1"][0] - 39.37, ec["mil_uc2"][0] - 39.37])   # [-15.39, -7.39]
delikler_sw = []
for h in PCB["delikler"]:
    d = {"tip": h["tip"], "sinif": h["sinif"], "x": r3(h["x"] - 39.37), "z": r3(-(h["y"] + 45.593))}
    if h.get("cap"): d["cap"] = h["cap"]
    if h["tip"] == "kesik": d["boy_x"] = h["boy_x"]; d["boy_z"] = h["boy_y"]
    if h["tip"] == "oval_yuva": d["boy_x"] = h["boy_x"]; d["boy_z"] = h["boy_y"]
    delikler_sw.append(d)
m2 = [d for d in delikler_sw if d["sinif"].startswith("M2")]
kart_kontur = [[r3(s["bas"][0] - 39.37), r3(-(s["bas"][1] + 45.593))] for s in PCB["kart"]["kontur"]]
pcb_sw = {
    "donusum": "xs = xg - 39.370 ; ys = zg + 5.85 ; zs = -(yg + 45.593)",
    "kart": {"y_alt": Y_KART_ALT, "y_ust_step": r3(H_PCB + 1.51), "y_ust_bilesen": Y_KART_UST,
             "x": [-24.892, 24.892], "z": [-30.861, 30.861], "kontur_xz": kart_kontur,
             "centik": {"x": [-6.35, 6.35], "z": [-30.861, -6.223], "dip_pahi": 1.27, "agiz_pahi": 0.508},
             "lens_kesigi": {"merkez_xz": [0.0, 11.657], "boy_x": 8.6, "boy_z": 17.26}},
    "m2_delikler_xz": [[d["x"], d["z"]] for d in m2],
    "bilesenler": bilesenler,
    "tht_delikler": [d for d in delikler_sw if not d["sinif"].startswith("M2")],
    "ec10e": {"eksen_y": r3(enc_eksen_y), "eksen_z": r3(enc_eksen_z), "gobek_x": r3(enc_gobek_x), "gobek_cap": 5.2, "ic_delik_cap": 3.6},
    "sensor_optik_merkez_xz": [0.0, 10.927],
}

# ------------------------------------------------------------------ kubbe parametreleri
H_KESIT = 44.0; R_YAN = 16.0; X_DUSEY = 33.0; Y_DUSEY = 21.0
R_ORTA = kg.kesit_yay_coz(H_KESIT, R_YAN, X_DUSEY, Y_DUSEY)
kubbe_p = {
    "y_ayrim": Y_AYRIM, "y_kutuk_ust": 50.0, "et": ET,
    "kontur": {"z_on": -48.0, "z_arka": 74.0, "R_arka": 32.0, "R_on": 80.0, "R_kose": 13.0, "yan_aci_deg": 1.5},
    "siluet": {"z_on": -48.0, "H_on": 19.5, "on_egim_deg": 4.0, "z_tepe": 26.0, "H_tepe": 39.0,
               "R_on_sirt": 40.0, "R_arka_sirt": 70.0, "R_ic": 80.0, "R_son": 16.0, "z_son": 76.0},
    "kesit": {"H_kesit": H_KESIT, "R_orta": R_ORTA, "R_yan": R_YAN, "x_dusey": X_DUSEY, "y_dusey": Y_DUSEY},
    "radyuslar": {"R_sirt": 7.5, "R_ust_kenar": 6.0},   # sürüm 3.1 (lider S13): R12 SW'de kurulamadı -> SirtR 7.5, teğet yayılım kapalı
}
OLC = {"kubbe": kubbe_p}
K = kg.Kubbe(OLC)

def dis(x, z):
    return float(K.yukseklik(x, z, 0.0))
def ic(x, z, t=ET):
    return float(K.yukseklik(x, z, t))
def W_at(z, y):
    """(z, y) düzleminde dış yüzeyin yarı genişliği (x>0)."""
    xs = np.linspace(0, 40, 4001)
    s = K.sdf(xs, np.full_like(xs, y), np.full_like(xs, z))
    return float(xs[s > 0].max()) if (s > 0).any() else float("nan")
def Wic_at(z, y, t=ET):
    xs = np.linspace(0, 40, 4001)
    s = K.sdf(xs, np.full_like(xs, y), np.full_like(xs, z))
    return float(xs[s > t].max()) if (s > t).any() else float("nan")
def ayak_izi(cx, cz, r=None, kutu=None, n=9):
    if kutu is not None:
        (x0, x1), (z0, z1) = kutu
        X, Z = np.meshgrid(np.linspace(x0, x1, n), np.linspace(z0, z1, n))
    else:
        t = np.linspace(0, 2 * math.pi, 24, endpoint=False)
        X = np.concatenate([[cx], cx + r * np.cos(t), cx + 0.5 * r * np.cos(t)]); Z = np.concatenate([[cz], cz + r * np.sin(t), cz + 0.5 * r * np.sin(t)])
    return X.ravel(), Z.ravel()
T12 = kg.SirtTam(K, (8.0, 23.0), (14.0, 25.0))   # menteşe bölgesinde sırt radyusunun tam eşi (sürüm 2, A2; sürüm 3.1 R_sirt)
def gomme_ust(X, Z, t_ic, pay_dis=0.4, tam=False):
    """Kabuğa gömülen unsurun düz üst yüzü: [max iç + 0.3, min dış - 0.4] aralığının ortası (0.05'e yuvarlı).
    Aralık boşsa (eğim büyük) None döner -> unsur yüksek çekilip 'Siluet Tekrar Kesimi' ile kırpılır.
    tam=True: menteşe bölgesinde kubbe yaklaşığı ile tam sırt radyusu eşinden kötü olanı alınır."""
    yo = K.yukseklik(X, Z, 0.0); yi = K.yukseklik(X, Z, t_ic)
    if tam:
        yo = np.minimum(yo, T12.yukseklik(X, Z, 0.0)); yi = np.maximum(yi, T12.yukseklik(X, Z, t_ic))
    hi = float(np.nanmin(yo)) - pay_dis; lo = float(np.nanmax(yi)) + 0.3
    if hi < lo:
        return None, float(np.nanmin(yo)), float(np.nanmax(yi))
    return round((hi + lo) / 2 * 20) / 20, float(np.nanmin(yo)), float(np.nanmax(yi))

ki = K.kinfo; si = K.sinfo; ci = K.cinfo
kubbe = dict(kubbe_p)
kubbe["kontur"] = dict(kubbe_p["kontur"], turetilen={
    "on_yay_merkez_xz": r3(ki["Cf"]), "kose_yay_merkez_xz_sag": r3(ki["K"]),
    "on_yay_kose_teget_xz_sag": r3(ki["Tf"]), "kose_yan_teget_xz_sag": r3(ki["Tk"]),
    "yan_arka_teget_xz_sag": r3(ki["Tr"]), "arka_yay_merkez_xz": [0.0, r3(ki["zcr"])],
    "en_genis_yari": r3(W_at(42.0, 5.0)), "toplam_boy": 122.0})
kubbe["siluet"] = dict(kubbe_p["siluet"], turetilen={k2: r3(v) for k2, v in si.items()},
    aciklama="(z, y) noktaları; Sağ Düzlem taslağında taslak-x = -z, taslak-y = y")
kubbe["kesit"] = dict(kubbe_p["kesit"], R_orta=r3(R_ORTA), turetilen={"orta_merkez_xy": r3(ci["C1"]), "yan_merkez_xy_sag": r3(ci["C2"]), "teget_xy_sag": r3(ci["T"])})
# örnek yükseklikler
zs_ornek = [-48, -44, -40, -30, -22.5, -17.69, -10, 0, 10, 18, 26, 34, 42, 50, 58, 66, 72]
kubbe["ornek_yukseklik_x0"] = [[z, r3(dis(0.0, z)), r3(ic(0.0, z))] for z in zs_ornek]
kubbe["ornek_yari_genislik_y5"] = [[z, r3(W_at(z, 5.0))] for z in zs_ornek]
kubbe["yan_siluet_ornek"] = {"x0": [[z, r3(dis(0.0, z))] for z in np.arange(-48, 74.1, 2.0).tolist()]}
kubbe["dis_olcu"] = {"boy": 122.0, "en": r3(2 * W_at(42.0, 5.0)), "yukseklik_masadan": r3(dis(0.0, 26.0))}

# ------------------------------------------------------------------ tekerlek ve aks (sürüm 2: kısa sokma, eksenel dayanaklar)
TEK_R = 11.0; TEK_W = 7.0
YARIK_X = TEK_W / 2 + B_TEK
ASKI_X = [YARIK_X + 0.5, YARIK_X + 2.5]          # 4.6 … 6.6
GOBEK_IC_CAP = pcb_sw["ec10e"]["ic_delik_cap"]    # 3.6 (yer kaplama; DOĞRULANACAK)
SAP_CAP = 3.40                                    # sürüm 2: 3.5 -> 3.40 (eğilme payı, B2)
SOKMA = 2.2                                       # sürüm 2: 6.0 -> 2.2 (takma yolu, B1)
EKS_BOS = 0.25                                    # eksenel dayanak boşluğu, iki yönde (B3)
SAP_D = 3.0                                       # D yüzü: düz yüzden karşı yüze
gob_uc = enc_gobek_x[1]                           # -7.39 (göbeğin tekerlek tarafı ucu)
sap_x0 = gob_uc - SOKMA
omuz_sol_x0 = gob_uc + EKS_BOS
omuz_sag_x1 = ASKI_X[0] - EKS_BOS
OMUZ3_X1 = 8.0; UC_X1 = 13.5
# sürüm 3 (lider S1): orta tık dur bileziği uç ucunda; eğik aksta önce bileziğin dış alt kenarı SW3 gövdesine oturur.
# Çap (sürüm 3.3): kenar ölçütüyle denklemden (≈2.071); önceki sürüm plunger ortasında STROK, Ø2.0'a yuvarlanmıştı (kenar basılması 0.778)
BIL_X = [13.2, UC_X1]
_x_piv = gob_uc - SOKMA / 2
# sürüm 3.3 (düzeltme turu 3, A2): en çok basılan plunger kenarında (x plunger_max) iniş = STROK + KENAR_EK_TEK; Ø yuvarlanmaz (SW denklemi sürer)
_T_tek = dur_tan(STROK + KENAR_EK_TEK, enc_eksen_y - (bilesenler["SW3"]["plunger_ust"][1] + B_PLUNGER), bilesenler["SW3"]["plunger_max"][0] - _x_piv)
BIL_CAP_TAM = 2 * ((enc_eksen_y - bilesenler["SW3"]["govde_ust_y"]) * math.sqrt(1 + _T_tek ** 2) - (BIL_X[1] - _x_piv) * _T_tek)
BIL_CAP = BIL_CAP_TAM
tek ={"merkez": [0.0, r3(enc_eksen_y), r3(enc_eksen_z)], "cap": 2 * TEK_R, "genislik": TEK_W,
       "oluk": {"adet": 24, "genislik": 1.0, "derinlik": 0.6, "yon": "X'e paralel (eksenel)"},
       "kenar_pahi": 0.5,
       "aks": [
           {"ad": "Encoder Saplaması", "cap": SAP_CAP, "d_kesik_duz": SAP_D, "d_kesim_y": r3(enc_eksen_y + SAP_D - SAP_CAP / 2),
            "x": [r3(sap_x0), r3(omuz_sol_x0)], "uc_pahi": 0.3, "sokma": SOKMA,
            "not": "EC10E içi boş mil (Ø3.6 yer kaplama) - DOĞRULANACAK: saplama Ø = delik Ø − 0.2, D = delik D − 0.2"},
           {"ad": "Göbek Dayama Omzu", "cap": 5.0, "x": [r3(omuz_sol_x0), -TEK_W / 2], "not": "-X dayanağı: EC10E göbek ucuna 0.25"},
           {"ad": "Sağ Dayama Omzu", "cap": 4.2, "x": [TEK_W / 2, r3(omuz_sag_x1)], "not": "+X dayanağı: askı sol yüzüne 0.25"},
           {"ad": "Askı Aksı", "cap": 3.0, "x": [r3(omuz_sag_x1), OMUZ3_X1]},
           {"ad": "Orta Tık Ucu", "cap": 1.6, "x": [OMUZ3_X1, BIL_X[0]], "kok_radyusu": 0.4},
           {"ad": "Orta Tık Dur Bileziği", "cap": BIL_CAP, "x": BIL_X, "tam_cap": r3(BIL_CAP_TAM),
            "not": "lider S1: mekanik dur; dış alt kenarı (x %.1f) SW3 gövde üstüne oturur. −X kaymada da plunger'ın dışında" % BIL_X[1]},
       ]}
tek["alt_y"] = r3(enc_eksen_y - TEK_R); tek["ust_y"] = r3(enc_eksen_y + TEK_R)
uc_alt_y = enc_eksen_y - 0.8
bil_alt_y = enc_eksen_y - BIL_CAP / 2
sw3 = bilesenler["SW3"]
x_piv = gob_uc - SOKMA / 2                      # eğilme merkezi: sokma boyunun ortası
alfa_dur = math.atan(_T_tek)                   # sürüm 3.3: kesin dur açısı (bilezik dış alt kenarı SW3 gövde üstünde)
_pl3 = (sw3["plunger_min"], sw3["plunger_max"])
_kose_tek = [{"x": x_, "z": z_, "basilma": r3(basilma_don(x_piv, enc_eksen_y, -alfa_dur, uc_alt_y, x_))} for x_ in (_pl3[0][0], _pl3[1][0]) for z_ in (_pl3[0][2], _pl3[1][2])]
def alfa_izin(d, D, L):
    """d cos a + L sin a = D  ->  a (saplama delikte en çok bu kadar eğilir)"""
    R_ = math.hypot(d, L); return math.asin(D / R_) - math.atan2(d, L)
tek["orta_tik"] = {"uc_alt_y_dinlenme": r3(uc_alt_y), "sw3_plunger_ust_y": sw3["plunger_ust"][1],
                   "egilme_merkezi_x": r3(x_piv), "alfa_dur_rad": r3(alfa_dur * 1000) / 1000,
                   "alfa_izin_rad": round(alfa_izin(SAP_CAP, GOBEK_IC_CAP, SOKMA + EKS_BOS), 4),
                   "aski_inisi_durda": r3(alfa_dur * (sum(ASKI_X) / 2 - x_piv)),
                   "plunger_inisi_durda": r3(alfa_dur * (sw3["plunger_ust"][0] - x_piv)), "kenar_ek": KENAR_EK_TEK,
                   "plunger_kose_basilma": _kose_tek, "basilma_siniri": list(BASILMA_SINIR),
                   "kenar_not": "en çok basılan plunger kenarında (x %.2f) iniş = STROK + KENAR_EK = %.3f; köşe basılması temas çizgisi (uç altı) rijit dönmüş, dönme Z çevresinde olduğundan z'den bağımsız" % (sw3["plunger_max"][0], STROK + KENAR_EK_TEK),
                   "bilezik_alt_y_dinlenme": r3(bil_alt_y),
                   "mekanik_dur": "dur bileziği Ø%.3f (x %.1f…%.1f) dış alt kenarı SW3 gövde üstüne oturur; eğik aks, dönme merkezi göbekte (lider S1)" % (BIL_CAP, BIL_X[0], BIL_X[1])}
tek["takma"] = {"kayma_payi": r3(SOKMA + 0.2), "sira": "kart elde; tekerlek +X'e 2.4 kaydırılmış olarak çentiğe indirilir, -X'e itilip saplama göbeğe sokulur"}

# ------------------------------------------------------------------ üst kabuk: tekerlek yarığı
def yarik_uc(sgn):
    """Yarık ön/arka duvarı: kabuk iç ve dış yüzü arasındaki her noktada tekerlek çemberine >= 1.0."""
    zc, yc = enc_eksen_z, enc_eksen_y
    def bosluk(dz):
        zw = zc + sgn * dz
        X = np.array([-4.1, 0.0, 4.1]); Z = np.full(3, zw)
        hs = np.concatenate([K.yukseklik(X, Z, ET), K.yukseklik(X, Z, 0.0)])
        ys = np.linspace(np.nanmin(hs), np.nanmax(hs), 30)
        return float(np.min(np.hypot(dz, ys - yc)) - TEK_R)
    lo, hi = 0.0, TEK_R + 1.5          # ikiye bölme: bosluk(dz) dz ile artar
    for _ in range(22):
        mid = 0.5 * (lo + hi)
        if bosluk(mid) >= 1.0 + 0.02: hi = mid
        else: lo = mid
    return zc + sgn * hi
yarik_on = math.floor(yarik_uc(-1) * 10) / 10; yarik_arka = math.ceil(yarik_uc(+1) * 10) / 10
YARIK_X = TEK_W / 2 + B_TEK

# ------------------------------------------------------------------ üst kabuk: DPI
sw4 = bilesenler["SW4"]; dpi_x, dpi_ty, dpi_z = sw4["plunger_ust"]
flans_alt = dpi_ty + B_PLUNGER; flans_ust = flans_alt + 1.0
X, Z = ayak_izi(dpi_x, dpi_z, r=3.2)
tup_ust, _, _ = gomme_ust(X, Z, ET)
tup_kirp = tup_ust is None
if tup_kirp:
    tup_ust = 40.0     # yüksek çek, 'Siluet Tekrar Kesimi' ile dış yüzeyde kırp
X2, Z2 = ayak_izi(dpi_x, dpi_z, r=1.8)
sap_ust = math.ceil((float(np.nanmax(K.yukseklik(X2, Z2, 0.0))) + 1.5) * 10) / 10
# sürüm 3 (lider S1): plunger gövdeden 1.0 çıkık; flanş altı plunger + 0.2 -> gövdeye 1.2. Dur için flanş altında halka:
# alt yüzü gövde üstü + STROK; iç Ø plunger köşegenini (Ø3.14) 0.3'ten fazla açar, dış Ø gövde enine (5.8) sığar
pl4_mn = bilesenler["SW4"]["plunger_min"]; pl4_mx = bilesenler["SW4"]["plunger_max"]
HALKA_IC = 4.0; HALKA_DIS = 5.4
halka_alt = sw4["govde_ust_y"] + STROK
dpi = {"eksen_xz": [dpi_x, dpi_z], "kilavuz_delik_cap": 4.0, "tup_dis_cap": 6.4, "tup_alt_y": r3(flans_ust), "tup_ust_y": tup_ust, "tup_kirpma": "Siluet Tekrar Kesimi" if tup_kirp else None,
       "sap_cap": 3.6, "sap_ust_y": sap_ust, "sap_ust_radyus": 1.5, "flans_cap": 6.4, "flans_kalinlik": 1.0,
       "flans_alt_y": r3(flans_alt), "flans_ust_y": r3(flans_ust),
       "dur_halkasi": {"ic_cap": HALKA_IC, "dis_cap": HALKA_DIS, "y": [r3(halka_alt), r3(flans_alt)], "yukseklik": r3(flans_alt - halka_alt)},
       "strok_dur": "dur halkası alt yüzü %.1f inişte SW4 gövde üstüne (y %.3f) oturur (lider S1)" % (STROK, sw4["govde_ust_y"])}

# ------------------------------------------------------------------ ana tuşlar
Z_MENTESE = 18.0
BANT_PENCERE = 3.0           # pencere dış kenarı = kontur iç ofseti
PEN_IC_X = YARIK_X + 3.5     # orta şerit 3.5 (yarık kenarı -> pencere iç kenarı)
PEN_ARKA_Z = Z_MENTESE + 2.35
tus_cizgi = {"ic_x": r3(PEN_IC_X + B_TUS), "kontur_ofseti": BANT_PENCERE + B_TUS, "arka_z": r3(PEN_ARKA_Z - B_TUS),
             "on_yay_R": r3(80.0 - BANT_PENCERE - B_TUS), "kose_yay_R": r3(13.0 - BANT_PENCERE - B_TUS)}
pencere = {"ic_x": r3(PEN_IC_X), "kontur_ofseti": BANT_PENCERE, "arka_z": r3(PEN_ARKA_Z),
           "on_yay_R": 80.0 - BANT_PENCERE, "kose_yay_R": 13.0 - BANT_PENCERE}
sw1 = bilesenler["SW1"]; nub_x = abs(sw1["plunger_ust"][0]); nub_z = sw1["plunger_ust"][2]; nub_ty = sw1["plunger_ust"][1]
nub_uc = nub_ty + B_PLUNGER
X, Z = ayak_izi(nub_x, nub_z, r=1.25)
nub_ust, nub_dmin, nub_imax = gomme_ust(X, Z, TUS_ET)
theta = STROK / (Z_MENTESE - nub_z)
# strok durdurucu: SW1/SW2 gövde arka kısmı üstünde, ön kenarı z_dur_on
dur_cap = 3.0; dur_z = -17.5
dur_on = dur_z - dur_cap / 2
dur_alt = sw1["govde_ust_y"] + theta * (Z_MENTESE - dur_on)
X, Z = ayak_izi(nub_x, dur_z, r=dur_cap / 2)
dur_ust, _, _ = gomme_ust(X, Z, TUS_ET)
# menteşe ekseni yüksekliği: tuş kulak bölgesinde tuş iç yüzünün 2.6 altı
kulak_x_tus = [[11.3, 13.3], [17.2, 19.2]]
kulak_x_kabuk = [[9.0, 11.0], [19.5, 21.5]]
alt_yuz = []
for xa, xb in kulak_x_tus + kulak_x_kabuk:
    X, Z = ayak_izi(None, None, kutu=((xa, xb), (16.0, 20.0)))
    alt_yuz.append(float(np.nanmin(K.yukseklik(X, Z, TUS_ET))))
y_mentese = math.floor((min(alt_yuz) - 2.6) * 10) / 10
tus_kulaklar = []
for xa, xb in kulak_x_tus:
    X, Z = ayak_izi(None, None, kutu=((xa, xb), (16.0, 20.0)))
    ust, dmin, imax = gomme_ust(X, Z, TUS_ET, tam=True)
    if ust is None:      # sürüm 2: tam sırt eşiyle aralık daralır -> dış yüzden 0.4 içeride, kaynaşma payı ayrıca denetlenir (>= 0.2)
        ust = math.floor((dmin - 0.4) * 20) / 20
    kirp = False
    tus_kulaklar.append({"x": [xa, xb], "z": [16.0, 20.0], "y": [r3(y_mentese - 2.0), 45.0 if kirp else ust], "delik_cap": 2.0,
                         "kirpma": "Siluet + Kesit Tekrar Kesimi" if kirp else None})
kabuk_kulaklar = []
for xa, xb in kulak_x_kabuk:
    X, Z = ayak_izi(None, None, kutu=((xa, xb), (PEN_ARKA_Z + 0.2, 24.0)))
    ust, dmin, imax = gomme_ust(X, Z, ET, tam=True)
    kirp = ust is None
    # sürüm 2: ön parça üstü 0.2 alçak (y_mentese + 1.8): tam sırt eşiyle tuş altı payı + menteşe oynaması 0.125 (A2)
    kabuk_kulaklar.append({"x": [xa, xb], "on_parca": {"z": [16.0, r3(PEN_ARKA_Z + 0.2)], "y": [r3(y_mentese - 2.0), r3(y_mentese + 1.8)]},
                           "arka_parca": {"z": [r3(PEN_ARKA_Z + 0.2), 24.0], "y": [r3(y_mentese - 2.0), 45.0 if kirp else ust],
                                          "kirpma": "Siluet + Kesit Tekrar Kesimi" if kirp else None}, "delik_cap": 1.8})
# ---- üst dur dili (sürüm 2, B5): ön kenarda kabuğun ön bandının altına giren dil; dinlenme konumu = bu dura dayalı konum
DIL_X = [13.0, 19.0]; DIL_R = {"bag_ic": 75.85, "bag_dis": 76.45, "dil_uc": 80.0 - 2.45}; DIL_BOS = 0.05; DIL_KAL = 1.0
def yay_noktalari(R0, R1, x0, x1, n=9):
    Rs = np.linspace(R0, R1, n); xs = np.linspace(x0, x1, n); RR, XX = np.meshgrid(Rs, xs)
    return XX.ravel(), (32.0 - np.sqrt(RR ** 2 - XX ** 2)).ravel()
Xb, Zb = yay_noktalari(80.0 - BANT_PENCERE, DIL_R["dil_uc"], *DIL_X)          # bant altındaki kısım (pencere dışı)
dil_ust = math.floor((float(np.nanmin(K.yukseklik(Xb, Zb, ET))) - DIL_BOS) * 100) / 100
dil_alt = round(dil_ust - DIL_KAL, 2)
Xg, Zg = yay_noktalari(DIL_R["bag_ic"], DIL_R["bag_dis"], *DIL_X)
bag_ust, _, _ = gomme_ust(Xg, Zg, TUS_ET)
ust_dur = {"x": DIL_X, "yay_merkezi_xz": [0.0, 32.0], "R": DIL_R, "dil_y": [dil_alt, dil_ust], "bag_y": [dil_alt, bag_ust],
           "bosluk_tasarim": DIL_BOS,
           "not": "Dil ucu kabuk ön bandının (pencere ön kenarı R 77) 0.55 altına girer; tasarım konumunda kabuk iç yüzüne 0.05. Sol tuşta x aynası."}
tus = {"cizgi": tus_cizgi, "plaka_et": TUS_ET,
       "mentese": {"eksen": "X'e paralel", "z": Z_MENTESE, "y": y_mentese, "pim_cap": 1.75, "pim_x": [9.0, 20.5], "kabuk_delik_derinlik": 11.6,   # sürüm 3.2 (düzeltme turu 3): 12.0 → 11.6, uç konisi kulak 2 içinde (et 0.36); pim 12.0 → 11.5
                   "tus_kulaklari": tus_kulaklar},
       "ust_dur": ust_dur,
       "nub": {"x": r3(nub_x), "z": r3(nub_z), "cap": 2.5, "uc_y": r3(nub_uc), "ust_y": nub_ust},
       "strok_durdurucu": {"x": r3(nub_x), "z": dur_z, "cap": dur_cap, "alt_y": r3(dur_alt), "ust_y": dur_ust,
                           "konan_yer": "SW1/SW2 gövde üstü (y %.3f)" % sw1["govde_ust_y"]},
       "theta_tam_strok_rad": r3(theta),
       "not": "Sol tuş = sağ tuşun Sağ Düzlem'e göre aynası (x -> -x)."}

# ------------------------------------------------------------------ yan tuş kolu (sol yüz)
sw5 = bilesenler["SW5"]; sw6 = bilesenler["SW6"]
PIV = (-26.0, 14.0)
pl_x = sw5["plunger_ust"][0]; zc1 = sw5["plunger_ust"][2]; zc2 = sw6["plunger_ust"][2]
kol_nub_uc = sw5["plunger_ust"][1] + B_PLUNGER
kol_alt = kol_nub_uc + 0.5
tab_x = [-22.0, -20.5]                       # sürüm 2: 0.5 içe (D2F gövde kenarından 0.91)
# sürüm 3.3 (düzeltme turu 3, A2): en çok basılan plunger kenarında (x plunger_max) iniş = STROK + KENAR_EK_YAN (eski: nub ortasında STROK,
# kenar basılması 0.791); durdurucu dış alt kenarı kesin rijit dönmeyle SW5 gövde üstüne oturur (SW denklemi "DurEgim" ile aynı)
_T_yan = dur_tan(STROK + KENAR_EK_YAN, PIV[1] - kol_nub_uc, sw5["plunger_max"][0] - PIV[0])
th_kol = math.atan(_T_yan)
tab_alt = PIV[1] + (tab_x[1] - PIV[0]) * _T_yan - (PIV[1] - sw5["govde_ust_y"]) * math.sqrt(1 + _T_yan ** 2)
_kose_yan = {sw_: [{"x": x_, "z": z_, "basilma": r3(basilma_don(PIV[0], PIV[1], -th_kol, kol_nub_uc, x_))}
                   for x_ in (bilesenler[sw_]["plunger_min"][0], bilesenler[sw_]["plunger_max"][0]) for z_ in (bilesenler[sw_]["plunger_min"][2], bilesenler[sw_]["plunger_max"][2])]
             for sw_ in ("SW5", "SW6")}
# sürüm 3.3 (düzeltme turu 3, A1): sol tuş ile eşzamanlı tam basışta ped üst-ön köşesi sol tuş alt kenarına giriyordu (SW: kesişim, strokun %82'sinde temas).
# Ped üst-ön köşesinde, kabuk içinde kalan x −29.5 … −26 aralığında 1.2 (z) × 0.6 (y) üçgen kesim; ped dış yüzü ve yeri değişmez. SW ölçümü: en az 0.457.
SOL_PAH = {"x_bas": -29.5, "x_son": -26.0, "z_boy": 1.2, "y_boy": 0.6, "kose_yz": [23.75, -5.793], "unsur": "Sol Tuş Boşluk Pahı (Kes-Ekstrüzyon, +X tümünden)",
           "sw_olcum_iki_tus_basili": 0.457, "sw_olcum_yalniz_sol_basili": 0.666, "hedef": 0.3}
PED_Z = [-11.0, 3.0]                         # sürüm 2: ped 4 mm öne (ergonomi; önden 49.2 / 67.0)
W1 = W_at(zc1 + sum(PED_Z) / 2, 21.0); W2 = W_at(zc2 + sum(PED_Z) / 2, 21.0)   # ped merkezinde
ped_dis_x = -(W1 + 1.45)                     # sürüm 2: +0.2 dışa (geri tuşta çıkıntı >= 0.8)
PED_Y = [18.25, 23.75]; PED_L = PED_Z[1] - PED_Z[0]
yan_tus = {
    "pim_ekseni": "Z'ye paralel", "pivot_xy": list(PIV), "pim_cap": 1.75, "delik_cap": 2.0,
    "kesit_xy": {
        "gobek": {"merkez": list(PIV), "R": 2.0},
        "baglanti": {"x": [-27.9, -25.0], "y": [PIV[1], PED_Y[0]]},
        "ped": {"x": [r3(ped_dis_x), -26.0], "y": PED_Y},
    },
    "z_yerel": {"ped": PED_Z, "gobek_baglanti": [-7.0, 2.3], "kol": [-2.0, 2.0]},
    "kol": {"x": [-26.0, r3(pl_x + 1.25)], "y": [r3(kol_alt), r3(kol_alt + 2.0)]},
    "nub": {"x": r3(pl_x), "cap": 2.5, "uc_y": r3(kol_nub_uc), "ust_y": r3(kol_alt)},
    "durdurucu": {"x": tab_x, "y": [r3(tab_alt), r3(kol_alt)], "z_yerel": [-2.0, 2.0]},
    "theta_tam_strok_rad": r3(th_kol), "dur_egim_tan": round(_T_yan, 6), "kenar_ek": KENAR_EK_YAN,
    "plunger_kose_basilma": _kose_yan, "basilma_siniri": list(BASILMA_SINIR), "sol_tus_bosluk_pahi": SOL_PAH,
    "ornekler": [{"ad": ad_, "z_merkez": r3(zc_), "W_y21": r3(W_), "cikinti": r3(-ped_dis_x - W_),
                  "cikinti_on_arka_uc": [r3(-ped_dis_x - W_at(zc_ + PED_Z[0], 21.0)), r3(-ped_dis_x - W_at(zc_ + PED_Z[1], 21.0))]}
                 for ad_, zc_, W_ in (("Yan Tuş İleri (SW5)", zc1, W1), ("Yan Tuş Geri (SW6)", zc2, W2))],
    "not": "Aynı parça iki kez; parça SW5 konumunda (z_merkez %.3f) çizilir, ikinci örnek +%.3f Z ötelenir." % (zc1, zc2 - zc1),
}
# pencere: üst boşluk = pedin yukarı kalkması + 0.35
r_ust = (ped_dis_x - PIV[0], PED_Y[1] - PIV[1])
kalkma = (STROK / (pl_x - PIV[0])) * abs(r_ust[0])   # sürüm 3.2 açısı korunur: Üst Kabuk penceresi değişmez (yeni dur açısı küçük, pay artar)
# sürüm 2 (B6): pencere alt kenarı = ped alt yüzü -> yerçekimi ped'i buraya oturtur; dinlenme dayanağı (boşluk 0)
yan_pencere = {"y": [r3(PED_Y[0]), r3(PED_Y[1] + kalkma + B_TUS)],
               "z": [[r3(zc + PED_Z[0] - B_TUS), r3(zc + PED_Z[1] + B_TUS)] for zc in (zc1, zc2)],
               "alt_kenar": "dinlenme dayanağı (ped alt yüzü oturur)",
               "kesim_baslangic_x": -20.0, "kesim": "tek yön tümünden (-X)"}
# pim kulakları (kabuk)
kulak_z = [[-4.6, r3(zc1 - 7.0 - 0.4)], [r3(zc1 + 2.3 + 0.4), r3(zc2 - 7.0 - 0.4)], [r3(zc2 + 2.3 + 0.4), r3(zc2 + 2.3 + 0.4 + 2.4)]]
kulak_z[0][0] = r3(kulak_z[0][1] - 2.4)
yan_kulaklar = []
for za, zb in kulak_z:
    xo = min(W_at(z, y) for z in np.linspace(za, zb, 5) for y in (11.5, 14.0, 16.5))
    yan_kulaklar.append({"z": [za, zb], "x": [r3(-(xo - 0.8)), -24.0], "y": [11.5, 16.5], "delik_xy": list(PIV), "delik_cap": 1.8})

# ------------------------------------------------------------------ askı
askı_x = [YARIK_X + 0.5, YARIK_X + 2.5]
X, Z = ayak_izi(None, None, kutu=(tuple(askı_x), (enc_eksen_z - 3.5, enc_eksen_z + 3.5)))
aski_ust, _, _ = gomme_ust(X, Z, ET)
aski_kirp = aski_ust is None
if aski_kirp:
    aski_ust = 40.0
aski = {"x": askı_x, "z": [r3(enc_eksen_z - 3.5), r3(enc_eksen_z + 3.5)], "y": [10.6, aski_ust], "kirpma": "Siluet Tekrar Kesimi" if aski_kirp else None,
        # sürüm 2: genişlik 3.4 (yan başına 0.2 kayar), yay merkezi eksenin 0.15 altında -> oluk tepesi aks üstünün 0.05 üstünde (üst dur)
        "oluk": {"tip": "alttan açık U", "genislik": 3.4, "ust_yay_merkez_yz": [r3(enc_eksen_y + 1.5 + 0.05 - 1.7), r3(enc_eksen_z)], "R": 1.7,
                 "giris_pahi": 0.5, "alt_y": 10.0},
        "not": "U oluk tepesi = aks üst durağı (dinlenme, encoder ekseni + 0.05). Aşağı yön SW3 ile sınırlı; aks oluğa alttan girer (giriş pahı 0.5)."}

# ------------------------------------------------------------------ insert kuleleri
INS_D = 3.2; INS_H = 4.0; KULE_D = 6.0; KULE_UST = Y_KART_UST + 5.3; INS_DIS = 3.6; AG_Z = 4.0
INS_H_ARKA = 3.5   # sürüm 3.2 (düzeltme turu 3): arka kör insert deliği 4.0 → 3.5 (uç konisi üstünde kule tepesi eti 0.34 → 0.84); ön kulelerde INS_H 4.0 (üstten, omuza)
# sürüm 2 (B10): ön kulelerde insert D2F gövde üstüne taşınır (üstten basılır, omuz y 13.0), alt bölüm Ø2.4 vida geçişi
INS_OMUZ_ON = 12.9; KULE_UST_ON = INS_OMUZ_ON + INS_H      # üst 16.9: tam stroktaki tuş iç yüzü (3B) ≈17.44 -> pay ≈0.54
def tus_alt_tam_strok(xa, xb, za, zb, n=50):
    """Sağ tuşun iç yüzü, menteşe çevresinde tam strok döndürülmüş: (x, z_dönük, y_dönük) noktaları."""
    th = STROK / (Z_MENTESE - nub_z)
    X, Z = np.meshgrid(np.linspace(xa, xb, n), np.linspace(za - 2, zb + 2, n)); X = X.ravel(); Z = Z.ravel()
    m = (K.kontur.sdf(X, Z) >= tus_cizgi["kontur_ofseti"]) & (X >= tus_cizgi["ic_x"]) & (Z <= tus_cizgi["arka_z"])
    X = X[m]; Z = Z[m]; Y = K.yukseklik(X, Z, TUS_ET); dz = Z - Z_MENTESE; dy = Y - y_mentese
    return X, Z_MENTESE + dz * math.cos(th) - dy * math.sin(th), y_mentese + dz * math.sin(th) + dy * math.cos(th)
kuleler = []
for (hx, hz) in [(d["x"], d["z"]) for d in m2]:
    sgn = 1 if hx > 0 else -1
    on = hz < 0
    W = min(W_at(z, y) for z in (hz - AG_Z / 2, hz, hz + AG_Z / 2) for y in (Y_KART_UST, KULE_UST))
    k = {"merkez_xz": [hx, hz], "cap": KULE_D, "y": [Y_KART_UST, r3(KULE_UST_ON if on else KULE_UST)],
         "centik_y": [Y_KART_UST, r3(KULE_UST)],
         "insert_delik": ({"cap": INS_D, "derinlik": INS_H, "yon": "üstten (y %.3f -> %.3f), omuza kadar" % (KULE_UST_ON, INS_OMUZ_ON), "y": [INS_OMUZ_ON, KULE_UST_ON]} if on else
                          {"cap": INS_D, "derinlik": INS_H_ARKA, "yon": "alttan (kule alt yüzü), kör, uç 118°", "y": [Y_KART_UST, Y_KART_UST + INS_H_ARKA]}),
         "insert_dis_cap": INS_DIS,
         "vida_gecis": ({"cap": 2.4, "y": [Y_KART_UST, INS_OMUZ_ON]} if on else None),
         "vida": "M2×16" if on else "M2×10",
         "ag": {"x": sorted([hx, r3(sgn * (W - 0.8))]), "z": [r3(hz - AG_Z / 2), r3(hz + AG_Z / 2)], "y": [Y_KART_UST, r3(KULE_UST)]},
         "centikler": []}
    if on:
        Xt, Zt, Yt = tus_alt_tam_strok(abs(hx) - 4, abs(hx) + 4, hz - 4, hz + 4)
        kk_ = np.hypot(Xt - abs(hx), Zt - hz) <= KULE_D / 2
        k["tus_alt_tam_strok_min_y"] = r3(float(Yt[kk_].min()))
    kuleler.append(k)
def centik_ekle(ad, pay):
    b = bilesenler[ad]; mn = np.array(b["govde_min"]) - pay; mx = np.array(b["govde_max"]) + pay
    for k in kuleler:
        hx, hz = k["merkez_xz"]
        cx = min(max(hx, mn[0]), mx[0]); cz = min(max(hz, mn[2]), mx[2])
        if math.hypot(cx - hx, cz - hz) < KULE_D / 2 and mn[1] < KULE_UST and mx[1] > Y_KART_UST:
            k["centikler"].append({"bilesen": ad, "pay": pay, "x": r3([mn[0], mx[0]]), "z": r3([mn[2], mx[2]])})
for ad in bilesenler:
    if ad in ("DUPONT_FIS", "USB1"):
        continue
    centik_ekle(ad, 0.2)
# sürüm 3 (lider S2-a): USB/Dupont çentiğinin nominal 10.16 × 2.54 gövdeye payı 0.3 -> 0.15.
# DUPONT_FIS kutusu zaten nominal + 0.1 olduğundan ona 0.05 eklenir (toplam 0.15).
CENTIK_USB = 0.15
centik_ekle("USB1", CENTIK_USB); centik_ekle("DUPONT_FIS", round(CENTIK_USB - 0.1, 3))
for k in kuleler:
    if k["merkez_xz"][0] < 0 and k["merkez_xz"][1] > 0:      # sol-arka kule
        k["insert_et_esik"] = 0.55
        k["sapma"] = "lider sapması S2: insert çevresi et ≈0.6 (kural 0.8); insert düşük sıcaklıkta yavaş basılır"

# ------------------------------------------------------------------ alt kabuk
PUL_T = 0.3
alt = {"y": [Y_TABAN_ALT, Y_AYRIM], "kontur": "kubbe konturu ile aynı",
       "dudak": {"dis_ofset": ET + B_KAYAR, "ic_ofset": ET + B_KAYAR + 1.2, "y": [Y_AYRIM, Y_AYRIM + 2.0], "kablo_boslugu_x": [-3.0, 3.0]},
       # sürüm 2: direk 0.3 kısa + DIN 433 M2 pul (0.3) -> kart altı yine 5.85; pul çıkarılarak / eklenerek ±0.3 ayar
       "direkler": [{"merkez_xz": [d["x"], d["z"]], "cap": 5.0, "y": [Y_AYRIM, r3(Y_KART_ALT - PUL_T)], "pul": "DIN 433 M2 (Ø2.2/Ø4.5 × 0.3)"} for d in m2],
       "pul_kalinlik": PUL_T,
       "tekerlek_cebi": {"x": [-(TEK_W / 2 + 1.0), TEK_W / 2 + 1.0], "z": [r3(enc_eksen_z - 4.5), r3(enc_eksen_z + 4.5)], "derinlik": 0.6, "kose_R": 1.0,
                         "not": "tam orta tıkta eğik tekerlek – taban >= 0.8 için"},
       "vida_delikleri": {"tip": "M2 havşa başlı geçiş (ISO 7046-1 / DIN 965 H; lider S5 onayı)", "gecis_cap": 2.4, "havsa_cap": 4.4, "havsa_aci": 90.0,
                          "havsa_derinlik": 1.0, "konumlar_xz": [[d["x"], d["z"]] for d in m2]},
       "lens_penceresi": {"merkez_xz": [0.0, 10.927], "boy_x": 19.1, "boy_z": 21.4, "kose_R": 1.0, "tip": "tümünden pencere (lider S4)",
                          "durum": "doğrulanmadı (LM19-LSI çizimi)",
                          "not": "Lider S4: tümünden pencere 21.4 × 19.1; lens tabana OTURMAZ, karttan (kılavuz pimleri) asılı durur. Cep + 12 × 10 geçiş LM19-LSI çizimiyle doğrulanınca revizyon"},
       "ayak_cepleri": {"derinlik": 0.25, "kose_R": 2.0, "liste": [
           {"ad": "Ön Ayak", "merkez_xz": [0.0, -40.0], "boy_x": 28.0, "boy_z": 6.0},
           {"ad": "Arka Ayak", "merkez_xz": [0.0, 62.0], "boy_x": 30.0, "boy_z": 6.0},
           {"ad": "Sol Lens Ayağı", "merkez_xz": [-14.55, 10.927], "boy_x": 4.0, "boy_z": 18.0},
           {"ad": "Sağ Lens Ayağı", "merkez_xz": [14.55, 10.927], "boy_x": 4.0, "boy_z": 18.0}]},
       "ptfe_kalinlik": 0.65, "alt_kenar_pahi": 0.5}
# sürüm 3 (lider S3): merkez y = birleşim çizgisi + r (4.65); alt teğet birleşim çizgisinde. Yalnız üst kabukta yarım-açık yuva
# (daire + birleşim çizgisine inen dikdörtgen, alttan açık); alt kabuk düz kalır (kablo kesimi yok, yalnız dudak boşluğu)
KABLO_CAP = 4.5
kablo = {"cap": KABLO_CAP, "merkez": [0.0, r3(Y_AYRIM + KABLO_CAP / 2)], "eksen": "Z", "kesim_baslangic_z": 60.0, "kesim": "tek yön tümünden (+Z)",
         "profil": {"daire_cap": KABLO_CAP, "dikdortgen_x": [-KABLO_CAP / 2, KABLO_CAP / 2], "dikdortgen_y": [Y_AYRIM, r3(Y_AYRIM + KABLO_CAP / 2)],
                    "aciklama": "yarım-açık yuva: daire ∪ dikdörtgen tek kapalı kontur (U), alt kenar birleşim çizgisinde açık"},
         "yalniz_ust_kabuk": True, "kablo_en_cok_cap": 4.3,
         "not": "Lider S3: yalnız üst kabukta; alt kabuk düz (kablo alt kabuğun üst yüzüne yaslanır). Alt kabuk dudağında x ±3.0 boşluk kalır"}

z_orta = r3((kulak_z[1][0] + kulak_z[1][1]) / 2)
ust = {"et": ET, "tekerlek_yarigi": {"x": [-YARIK_X, YARIK_X], "z": [yarik_on, yarik_arka]},
       "tus_pencereleri": pencere, "dpi": dpi, "yan_tus_pencereleri": yan_pencere,
       "yan_pim_kulaklari": yan_kulaklar,
       # sürüm 2 (B9): tek 32.7 pim yerine iki kısa pim; orta kulakta uç uca. Ön pim önden, arka pim arkadan itilir
       "yan_pim": {"cap": 1.75, "z": [kulak_z[0][0], kulak_z[2][1]], "xy": list(PIV),
                   "pimler": [{"ad": "Ön", "z": [kulak_z[0][0], z_orta], "itme": "önden (-Z tarafından)"},
                              {"ad": "Arka", "z": [z_orta, kulak_z[2][1]], "itme": "arkadan (+Z tarafından)"}]},
       "mentese_kulaklari": kabuk_kulaklar, "aski": aski, "insert_kuleleri": kuleler, "kablo_cikisi": kablo,
       "orta_serit": {"x": [r3(YARIK_X), r3(PEN_IC_X)]}}

satin = [
    {"ad": "M2×10 havşa başlı vida (ISO 7046-1 / DIN 965 H)", "adet": 2, "not": "arka kuleler; uç y 10.4 insert içinde (lider S5 onayı)"},
    {"ad": "M2×16 havşa başlı vida (ISO 7046-1 / DIN 965 H)", "adet": 2, "not": "ön kuleler (insert D2F üstünde, y 12.9…16.9); uç y 16.4 (lider S5 onayı)"},
    {"ad": "M2×3 ısıl insert (dış Ø3.5–3.6)", "adet": 4, "not": "delik Ø3.2; ön kulelerde üstten × 4.0 (omuza kadar), arka kulelerde alttan kör × 3.5 (sürüm 3.2)"},
    {"ad": "M2 pul DIN 433 (Ø2.2/Ø4.5 × 0.3)", "adet": 4, "not": "direk ile kart altı arasında; kart yüksekliği ayarı ±0.3"},
    {"ad": "Ø1.75 PLA filament pim", "adet": 4, "not": "sol tuş 11.5, sağ tuş 11.5 (sürüm 3.2), yan tuş 2 × %.2f mm" % (z_orta - kulak_z[0][0])},
    {"ad": "PTFE ayak 0.65 mm (yapışkanlı levhadan kesilir)", "adet": 4, "not": "ölçüler alt_kabuk.ayak_cepleri"},
    {"ad": "Omron D2F-01 (PCB'de, 6 adet)", "adet": 0, "not": "PCB ile gelir; listeye bilgi için"},
    {"ad": "LM19-LSI lens", "adet": 1, "not": "PMW3360 ile; modellenmez"},
    {"ad": "4 telli kablo + Dupont 1x4 dişi fiş", "adet": 1, "not": "dış çap en çok Ø4.3 (çıkış Ø4.5, 0.2 çap boşluğu)"},
]

olc = {
    "meta": {"birim": "mm", "cerceve": "SW: X sağ, Y yukarı (Üst Düzlem = masa), Z arka(+)/ön(-); Sağ Düzlem = simetri",
             "H_PCB": H_PCB, "kart_ust_y": Y_KART_UST, "et": ET, "tus_plaka_et": TUS_ET,
             "surum": "3.3 (lider yanıtları S1–S16; S13 SirtR 7.5; düzeltme turu 3: plunger kenar basılması 0.6…0.75, yan tuş sol tuş boşluk pahı)",
             "bosluklar": {"tus_kenari": B_TUS, "tekerlek_yarik_yan": B_TEK, "kayar": B_KAYAR, "plunger": B_PLUNGER, "strok_dur": STROK,
                           "eksenel_dayanak": EKS_BOS},
             "d2f": {"PT_en_cok": 0.5, "OT_en_az": 0.25, "OP_tolerans": 0.3, "kaynak": "arastirma.md §1 [DS]",
                     "strok_dur_not": "lider S1: %.1f = 0.2 boşluk + 0.5 PT + %.1f OT; gerçek D2F (FP, gövde yüksekliği) ölçülünce kesinleşir" % (STROK, OT_PAYI),
                     "ot_payi_tasarim": round(OT_PAYI, 3)},
             "taslak_eslemesi": {"Ön Düzlem": "(u,v)=(x,y)", "Üst Düzlem": "(u,v)=(x,-z)", "Sağ Düzlem": "(u,v)=(-z,y)"},
             "uretim": "03 Betikler\\tasarim\\olcu_uret.py"},
    "kubbe": kubbe, "ust_kabuk": ust, "alt_kabuk": alt, "tus": tus, "tekerlek": tek, "yan_tus": yan_tus,
    "pcb_sw": pcb_sw, "satin_alinan": satin,
}
json.dump(r3(olc), open(KOK + r"\02 Tasarım\olculer.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
print("yazıldı; yarık", yarik_on, yarik_arka, "menteşe y", y_mentese, "nub ust", nub_ust, "dpi tüp üst", tup_ust, "sap üst", sap_ust)
print("yan tuş çıkıntı", yan_tus["ornekler"], "pencere", yan_pencere)
print("kuleler", [(k["merkez_xz"], k["ag"]["x"], k["centikler"]) for k in kuleler])
print("kulak", yan_kulaklar, "aski ust", aski_ust, "tus kulak", tus_kulaklar, kabuk_kulaklar)
