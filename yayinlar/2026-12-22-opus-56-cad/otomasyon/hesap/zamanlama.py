"""Zaman diyagramı ve karşılıklı engelleme denetimi. Analitik hesap, CAD ölçümü değildir.
Tek girdi ana mil açısı (teta); bütün durumlar kinematik.durum(teta) ile gelir.
Çıktı: raporlar/zaman_diyagrami.png, raporlar/durum_tablosu.csv, raporlar/ZAMANLAMA.md"""
import sys, csv, logging
from pathlib import Path
sys.dont_write_bytecode = True
HESAP = Path(__file__).resolve().parent
RAPOR = HESAP.parent / "raporlar"
sys.path.insert(0, str(HESAP))
from kinematik import (np, durum, OLAY, FAZ, RR, AX, RT, RPM, T, ZW, ZT, YC, ZL, H_mg, H_ep, S_pl, S_ej, S_ep, S_bu, S_mg)
from kamlar import kam
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)

sys.stdout.reconfigure(encoding="utf-8")
RAPOR.mkdir(exist_ok=True)

# ---- sabit yükseklikler ve yarıçaplar (tasarım verisi: görev metni ve kurulum/a02_cenevre.py) ------
Z_YUVA = 390.0                    # yuva bileziğinin üstü
Z_YUVA_ALT = 357.0                # yuva alt yüzü
R_BILEZIK, R_PARCA, R_TABLA = 27.0, 20.0, 135.0
Z_BURC_ON = ZT + 15.0             # 5 mm ön geçmiş burcun üstü (415)
Z_ZIMBA, Z_PILOT = 447.0, 425.0   # S3 zımba ve S2 pilot, üst konumda uç altı
Z_PROB = 430.0                    # VARSAYIM: S5 prob ucu, üst konumda (altta serbest boy 398, yay 2 mm sıkışır)
Z_KALD = 354.0                    # kaldırıcı üst yüzü, alt konumda
Y_ITICI, R_ZIMBA, Y_S3 = 96.6, 9.75, RT * np.sin(np.pi / 3)
ITICI_Z = (425.0, 443.0)
Z_BURC_IT = (425.0, 445.0)        # VARSAYIM: itilen burcun altı ve üstü (20 mm burç boyu)
D_BURC, Z_DISK = 20.0, 375.0      # burç dış çapı; tabla diskinin üstü (kurulum/a02_cenevre.py: 360 + 15)
TOL = 0.10                        # şartname genel toleransı; pay bundan küçükse sonuç SINIRDA
ESIK = 0.1                        # etkin başlangıç/bitiş eşiği (mm veya derece)
MS = T / 360 * 1000               # 1 derecenin süresi, ms
IND = (FAZ, FAZ + 120.0)

tr = lambda x, n=1: f"{x:.{n}f}".replace("-0." + "0" * n, "0." + "0" * n).replace(".", ",") if n else f"{x:.0f}"


def turet(th):
    d = durum(th)
    d["tabla"] = d["tabla"] + 0.0
    x = np.mod(d["th"], 360)
    d["kilit"] = np.where((x > IND[0]) & (x < IND[1]), 0, 1)
    d["parca_alti"] = ZW + d["z_robot"]
    d["pilot"], d["zimba"], d["prob"] = Z_PILOT + d["platen"], Z_ZIMBA + d["platen"], Z_PROB + d["platen"]
    d["kald_z"] = Z_KALD + d["kaldirici"]
    d["itici_y"] = Y_ITICI + S_bu + d["burc_itici"]
    f = np.radians(270 + d["robot_aci"])                       # alma 270 derece, bırakma 180 derece
    d["rx"], d["ry"] = AX + RR * np.cos(f), RR * np.sin(f)
    return d


# 0,01° ızgara + bütün olay sınırları: en küçük değerler sınırın kendisinde de alınır
olaylar = [x for v in OLAY.values() for t0, b, *_ in v for x in (t0, t0 + b)] + list(IND)
th = np.unique(np.concatenate([np.arange(36001) / 100.0, olaylar]))
d = turet(th)
don = (th >= IND[0]) & (th <= IND[1])

# yön kontrolü: öteleme takipçili iki kamda makaranın dünya Y hareketi, kol oranıyla üst uca taşınır
YON = {}
for ad, key, kol, strok in (("magazin", "magazin_itici", H_mg, S_mg), ("itici", "tahliye_itici", H_ep, S_ep)):
    c = kam(ad)["c"]
    ym = c[0] + YC
    i0, i1 = 0, int(np.argmax(np.abs(ym - ym[0])))
    uc = (ym[i1] - ym[i0]) * kol / (c[1][0] + 150.0 - ZL)      # makara Z'si ile üst uç aynı pivotun üstünde: işaret korunur
    uc_d = float(d[key][np.argmax(np.abs(d[key]))])
    assert np.sign(uc) == np.sign(uc_d) and abs(uc - uc_d) < 0.1 and abs(abs(uc) - strok) < 0.1, (ad, uc, uc_d)
    YON[ad] = (float(ym[i0]), float(ym[i1]), float(uc))


def enaz(deger, maske):
    i = np.flatnonzero(maske)
    if not len(i):
        return np.nan, np.nan
    j = i[np.argmin(deger[i])]
    return float(deger[j]), float(th[j])


def gecis(y, sinir, a, b):
    """a..b aralığında y'nin sınırı ilk geçtiği teta (doğrusal ara değer)"""
    i = np.flatnonzero((th >= a) & (th <= b))
    s = y[i] - sinir
    k = np.flatnonzero(s[:-1] * s[1:] <= 0)
    k = k[np.abs(s[k] - s[k + 1]) > 1e-12][0]
    return float(th[i[k]] + (th[i[k + 1]] - th[i[k]]) * s[k] / (s[k] - s[k + 1]))


def hareketli(ad):
    m = np.zeros_like(th, bool)
    for t0, b, *_ in OLAY[ad]:
        m |= (th >= t0) & (th <= t0 + b)
    return m


# ---- hareketlerin tablosu ---------------------------------------------------------------------------
KANUN = {"345": "3-4-5 polinom", "sik": "sikloidal", "ms": "modifiye sinüs"}
MEK = [  # ad, kam, olay sıraları, durum anahtarı, birim, hareket adları
    ("Robot dikey", "kaldirma", (0, 1, 2, 3), "z_robot", "mm", ("parçayla kalkış", "yuvaya iniş", "boş kalkış", "alma noktasına iniş")),
    ("Robot dönüş", "salinim", (0, 1), "robot_aci", "°", ("alma → bırakma", "bırakma → alma")),
    ("Kavrayıcı (çene başına)", "kavrayici", (2, 5), "cene", "mm", ("açılma", "kapanma")),
    ("Magazin ayırıcı sürgü", "magazin", (0, 1), "magazin_itici", "mm", ("parça sürme (ileri, +Y)", "geri çekilme (−Y)")),
    ("Burç itici", "burc", (0, 1), "burc_itici", "mm", ("ileri (−Y)", "geri (+Y)")),
    ("Üst platform (S2, S3, S5)", "platen", (0, 1), "platen", "mm", ("iniş", "kalkış")),
    ("Pres koçu", "pres", (0, 1), "koc_ucu", "mm", ("iniş", "kalkış")),
    ("Tahliye kaldırıcı", "kaldirici", (0, 1), "kaldirici", "mm", ("kalkış", "iniş")),
    ("Tahliye itici", "itici", (0, 1), "tahliye_itici", "mm", ("ileri (−Y)", "geri (+Y)")),
]
HAR = []
for ad, kam, ids, key, br, adlar in MEK:
    for i, h in zip(ids, adlar):
        t0, b, _, k = OLAY[kam][i]
        s0, s1 = np.interp([t0, t0 + b], th, d[key])
        ic = (th >= t0) & (th <= t0 + b)
        q = d[key][ic]
        HAR.append(dict(mek=ad, har=h, t0=t0, t1=t0 + b, b=b, strok=abs(s1 - s0), br=br, k=KANUN[k],
                        e0=th[ic][np.abs(q - s0) > ESIK][0], e1=th[ic][np.abs(q - s1) > ESIK][-1]))
H = {(h["mek"], h["har"]): h for h in HAR}

# ---- engelleme denetimi -------------------------------------------------------------------------------
DEN = []


def ekle(no, konu, bosluk, teta, olcut, br="mm", aciklama="", sinif="analitik hesap"):
    pay = bosluk - olcut
    sonuc = "YETERSİZ" if pay < -1e-9 else "SINIRDA" if br == "mm" and pay < TOL else "UYGUN"
    DEN.append(dict(no=no, konu=konu, b=bosluk, t=teta, o=olcut, br=br, a=aciklama, s=sonuc, sinif=sinif))


# (a) robotun taşıdığı parça ile yuva
r = np.hypot(d["rx"], d["ry"])
ustte = don & (r < R_TABLA + R_PARCA)                         # parça planda tabla diskinin üstünde
a1 = d["parca_alti"] - Z_YUVA
v, t = enaz(a1, ustte)
ekle("a1", "Taşınan parça altı ile yuva üstü (Z=390), parça tabla üstündeyken", v, t, 20.0, aciklama="ölçüt D21: en az 20 mm")
t_ust = float(th[ustte][0])
acilar = np.radians(60 * np.arange(6)[:, None] + d["tabla"])   # yuva merkezleri; 0: S1'den ayrılan ... 5: S6'dan gelen (boş)
m = np.hypot(d["rx"] - RT * np.cos(acilar), d["ry"] - RT * np.sin(acilar))
a2, t2 = enaz(m[:5].min(0) - 2 * R_PARCA, don)               # planda hiç örtüşme yoksa artı çıkar
a2z = float(np.interp(t2, th, d["parca_alti"])) - ZT
ekle("a2", "Taşınan parça ile dolu yuvalardaki parçalar, planda en yakın kenar boşluğu", a2, t2, 2.0, aciklama=f"o anda düşeyde de {tr(a2z)} mm yukarıda")

# (b) platform takımları
for no, ad, key, z, z_ad in (("b1", "S3 zımba altı", "zimba", Z_BURC_ON, "S3'ten ayrılan ön geçmiş burç üstü (415)"),
                             ("b2", "S2 pilot altı", "pilot", ZT, "parça üstü (400)"),
                             ("b3", "S2 pilot altı", "pilot", Z_BURC_ON, "burç üstü (415), en kötü durum: burçlu parça S2'den geçerse"),
                             ("b4", "S5 prob ucu (varsayım 430)", "prob", ZT, "preslenmiş parça üstü (400)"),
                             ("b5", "S5 prob ucu (varsayım 430)", "prob", Z_BURC_ON, "burç üstü (415), en kötü durum: pres basmamışsa")):
    v, t = enaz(d[key] - z, don)
    ekle(no, f"{ad} ile {z_ad}", v, t, 2.0, sinif="mühendislik tahmini" if key == "prob" else "analitik hesap")
# (c) koç
v, t = enaz(d["koc_ucu"] - Z_BURC_ON, don)
ekle("c", "Pres koç ucu ile S4'e gelen burç üstü (415)", v, t, 2.0)
# (d) kaldırıcı
v, t = enaz(Z_YUVA_ALT - d["kald_z"], don)
ekle("d", "Kaldırıcı üstü ile yuva altı (Z=357)", v, t, 2.0)
# (e) burç itici ile zımba
yb = d["itici_y"] - (Y_S3 + R_ZIMBA)
zb = d["zimba"] - ITICI_Z[1]
v, t = enaz(yb, zb < 0)
t_e0, t_e1 = float(th[zb < 0][0]), float(th[zb < 0][-1])
ekle("e1", "Burç itici ön yüzü ile zımba yanı (y), yükseklikler örtüşürken", v, t, 0.5)
v, t = enaz(np.hypot(np.maximum(yb, 0), np.maximum(zb, 0)), np.ones_like(th, bool))
ekle("e2", "Burç itici ile zımba arası en kısa mesafe (y-z düzlemi), bütün tur", v, t, 0.5)
y_min, t_y = enaz(yb, np.ones_like(th, bool))
z_y = float(zb[yb < y_min + 1e-6].min())
# (n) yeni burcun üst konumdaki zımbanın altına sürülmesi
bi = H["Burç itici", "ileri (−Y)"]
pi_ = H["Üst platform (S2, S3, S5)", "iniş"]
burc_on = d["itici_y"] - D_BURC                                # itilen burcun ön kenarı (itici ön yüzüne dayalı)
m_n = (th >= bi["t0"]) & (th <= pi_["t0"]) & (burc_on <= Y_S3 + R_ZIMBA)
v, t = enaz(d["zimba"] - Z_BURC_IT[1], m_n)
t_n0, t_n1 = float(th[m_n][0]), float(th[m_n][-1])
ekle("n", "Üst konumdaki S3 zımba altı (447) ile altına sürülen yeni burcun üstü (445, varsayım), düşey", v, t, 2.0,
     aciklama=f"ölçüte göre pay {tr(v - 2.0, 2)} mm", sinif="mühendislik tahmini")
# (f) tahliye itici
ileri = H["Tahliye itici", "ileri (−Y)"]
geri = H["Tahliye itici", "geri (+Y)"]
m_il = (th >= ileri["t0"]) & (th <= ileri["t1"])
v, t = enaz(d["kald_z"] - Z_YUVA, m_il)
ekle("f1", "İtici ileri giderken parça altı ile yuva üstü (Z=390)", v, t, 2.0)
m_ge = (th >= geri["t0"]) & (th <= geri["t1"])
kz_ge = d["kald_z"][m_ge]
f_ind = 360 + FAZ - geri["t1"]
# (g) robot dönüşü
sw = hareketli("salinim")
v, t = enaz(d["z_robot"], sw)
ekle("g", "Dönüş kamı çalışırken en düşük robot yüksekliği (strok)", v, t, 30.0, aciklama="ölçüt varsayım: 20 mm parça boyu + 10 mm pay")
sw_e = np.zeros_like(th, bool)
for h in ("alma → bırakma", "bırakma → alma"):
    x = H["Robot dönüş", h]
    sw_e |= (th >= x["e0"]) & (th <= x["e1"])
g_e, tg_e = enaz(d["z_robot"], sw_e)
# (h) ayırıcı sürgü: ileri (+Y) parçayı magazinden alma noktasına sürer, geride (0) durur
sur, cek = H["Magazin ayırıcı sürgü", "parça sürme (ileri, +Y)"], H["Magazin ayırıcı sürgü", "geri çekilme (−Y)"]
rin, rka = H["Robot dikey", "alma noktasına iniş"], H["Robot dikey", "parçayla kalkış"]
alma_w = (th >= rin["t0"]) | (th <= rka["t1"])                 # robot alma noktasında aşağıda ya da düşey hareketli
h_surgu = float(np.abs(d["magazin_itici"][alma_w]).max())
u_alma = 2 * RR * np.sin(np.radians(np.abs(d["robot_aci"])) / 2)
m_h = (th >= sur["t0"]) & (th <= cek["t1"])
v, t = enaz(u_alma, m_h)
ekle("h1", "Sürgü geri konumdan ayrıkken (sürme, bekleme, geri çekilme) robotun alma noktasına yatay uzaklığı (merkezden)", v, t, 45.0,
     aciklama="ölçüt: iki parça yarıçapı 40 mm + çene açılması 5 mm")
z_h = float(np.interp(t, th, d["z_robot"]))
rd = H["Robot dönüş", "bırakma → alma"]
v, t = enaz(d["parca_alti"] - ZT, (th >= rd["t0"]) & (th <= rd["t1"]) & (u_alma < 45.0))
ekle("h2", "Boş dönen çene altı ile alma noktasında bekleyen parçanın üstü (400)", v, t, 2.0,
     aciklama="varsayım: çene altı, tuttuğu parçanın altından aşağı inmez", sinif="mühendislik tahmini")

# ek denetimler
v, t = enaz(ITICI_Z[0] - Z_BURC_ON * np.ones_like(th), don)
ekle("i", "Burç itici altı (Z=425) ile S3'ten ayrılan burç üstü (415)", v, t, 2.0)
s6 = np.array([RT * np.cos(np.pi / 3) + 0 * th, -RT * np.sin(np.pi / 3) + d["tahliye_itici"]])
v, t = enaz(np.hypot(d["rx"] - s6[0], d["ry"] - s6[1]) - 2 * R_PARCA, hareketli("itici"))
ekle("j", "Tahliye edilen parça ile robotun kavrama bölgesi (iki Ø40 daire arası, plan)", v, t, 10.0, aciklama="çene ve kol genişliği dahil değil")
r_cik = np.hypot(s6[0], s6[1]).max()                           # itilen parçanın son merkez yarıçapı
ekle("m", "Çıkışa itilmiş parça ile tablada dönen parçalar (dış yarıçap 120), plan", r_cik - R_PARCA - (RT + R_PARCA), ileri["t1"], 5.0,
     aciklama=f"tabla diski kenarına (R135) planda yalnız {tr(r_cik - R_PARCA - R_TABLA, 2)} mm; kaldırıcı üstteyken parça altı disk üstünden {tr(Z_KALD + S_ej - Z_DISK)} mm yukarıda")
ac = H["Kavrayıcı (çene başına)", "açılma"]
m_ck = (th >= ac["t1"]) & (d["z_robot"] < 20) & (th < 230)
v, t = enaz(d["cene"], m_ck)
ekle("k", "Robot parçadan sıyrılırken çene başına açıklık", v, t, 2.0)
dusme = np.sqrt(2 * 0.020 / 9.81) * 1000                       # 20 mm serbest düşme, ms
bek = (sur["t0"] + 360 - cek["t1"]) * MS                       # sürgü geride: geri çekilme sonu -> sonraki turda sürme başı
ekle("l", "Sürgünün geride bekleme süresi eksi 20 mm serbest düşme süresi", bek - dusme, cek["t1"],
     20.0, br="ms", aciklama=f"bekleme {tr(sur['t0'] + 360 - cek['t1'], 0)}° = {tr(bek)} ms, düşme {tr(dusme)} ms, sürtünmesiz", sinif="mühendislik tahmini")

# kritik geçişler
tc = dict(
    yuva_giris=gecis(d["parca_alti"], Z_YUVA, 100, 151),
    zimba_burc=gecis(d["zimba"], 445.0, 190, 260),
    zimba_ust=gecis(d["zimba"], 445.0, 275, 336),
    pilot_gir=gecis(d["pilot"], ZT, 190, 260), pilot_cik=gecis(d["pilot"], ZT, 275, 336),
    prob_gir=gecis(d["prob"], ZT, 190, 260), prob_cik=gecis(d["prob"], ZT, 275, 336),
    koc_gir=gecis(d["koc_ucu"], Z_BURC_ON, 140, 250), koc_cik=gecis(d["koc_ucu"], Z_BURC_ON, 262, 348),
    kald_357=gecis(d["kald_z"], Z_YUVA_ALT, 126, 181), kald_380=gecis(d["kald_z"], ZW, 126, 181),
    kald_390=gecis(d["kald_z"], Z_YUVA, 126, 181), kald_iner=gecis(d["kald_z"], Z_YUVA_ALT, 250, 306))
itici_geri = float(np.interp(tc["zimba_burc"], th, d["itici_y"]) - Y_ITICI)

# sıra payları: önceki hareketin bitişi -> sonraki hareketin başlangıcı
h_ = lambda a, b: H[(a, b)]
SIR = [("Tabla durur", "burç itici ileri başlar", IND[1], IND[1], h_("Burç itici", "ileri (−Y)")),
       ("Tabla durur", "tahliye kaldırıcı kalkar", IND[1], IND[1], h_("Tahliye kaldırıcı", "kalkış")),
       ("Tabla durur", "pres koçu inmeye başlar", IND[1], IND[1], h_("Pres koçu", "iniş")),
       ("Tabla durur", "platform inmeye başlar", IND[1], IND[1], h_("Üst platform (S2, S3, S5)", "iniş"))]
for a, b in ((("Robot dikey", "yuvaya iniş"), ("Kavrayıcı (çene başına)", "açılma")), (("Kavrayıcı (çene başına)", "açılma"), ("Robot dikey", "boş kalkış")),
             (("Tahliye kaldırıcı", "kalkış"), ("Tahliye itici", "ileri (−Y)")), (("Tahliye itici", "ileri (−Y)"), ("Tahliye kaldırıcı", "iniş")),
             (("Burç itici", "ileri (−Y)"), ("Üst platform (S2, S3, S5)", "iniş")), (("Magazin ayırıcı sürgü", "geri çekilme (−Y)"), ("Robot dikey", "alma noktasına iniş")),
             (("Robot dikey", "alma noktasına iniş"), ("Kavrayıcı (çene başına)", "kapanma"))):
    SIR.append((f"{a[0]}: {a[1]} biter", f"{b[0]}: {b[1]} başlar", H[a]["t1"], H[a]["e1"], H[b]))
kp = H["Kavrayıcı (çene başına)", "kapanma"]
rk = H["Robot dikey", "parçayla kalkış"]
SIR = [(a, b, t1, x["t0"], x["t0"] - t1, x["e0"] - e1) for a, b, t1, e1, x in SIR]
SIR.append(("Kavrayıcı (çene başına): kapanma biter", "Robot dikey: parçayla kalkış başlar (sonraki tur)", kp["t1"], rk["t0"] + 360, rk["t0"] + 360 - kp["t1"], rk["e0"] + 360 - kp["e1"]))
ms_ = sur
SIR.append(("Robot dikey: parçayla kalkış biter", "Magazin ayırıcı sürgü: parça sürme (ileri, +Y) başlar", rk["t1"], ms_["t0"], ms_["t0"] - rk["t1"], ms_["e0"] - rk["e1"]))
for a in (("Pres koçu", "kalkış"), ("Üst platform (S2, S3, S5)", "kalkış"), ("Tahliye itici", "geri (+Y)"), ("Tahliye kaldırıcı", "iniş")):
    SIR.append((f"{a[0]}: {a[1]} biter", "Tabla dönmeye başlar (sonraki tur)", H[a]["t1"], 360 + FAZ, 360 + FAZ - H[a]["t1"], 360 + FAZ - H[a]["e1"]))

# ---- durum tablosu -------------------------------------------------------------------------------------
KOL = [("teta_derece", "th", 0), ("tabla_derece", "tabla", 4), ("tabla_kilitli_1_0", "kilit", 0), ("cenevre_mili_derece", "cenevre_mil", 0),
       ("robot_strok_mm", "z_robot", 4), ("tasinan_parca_alti_Z_mm", "parca_alti", 4), ("robot_aci_derece", "robot_aci", 4), ("kremayer_mm", "kremayer", 4),
       ("cene_acikligi_mm", "cene", 4), ("magazin_surgu_dY_mm", "magazin_itici", 4), ("burc_itici_dY_mm", "burc_itici", 4), ("burc_itici_on_yuz_y_mm", "itici_y", 4),
       ("koc_ucu_Z_mm", "koc_ucu", 4), ("toggle_acisi_derece", "alfa", 4), ("platform_mm", "platen", 4), ("S2_pilot_alti_Z_mm", "pilot", 4),
       ("S3_zimba_alti_Z_mm", "zimba", 4), ("S5_prob_ucu_Z_mm_varsayim", "prob", 4), ("kaldirici_ustu_Z_mm", "kald_z", 4), ("tahliye_itici_dY_mm", "tahliye_itici", 4)]
g = turet(np.arange(361.0))
with open(RAPOR / "durum_tablosu.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["teta_derece", "zaman_s"] + [k[0] for k in KOL[1:]])
    for i in range(361):
        sat = [f"{g[k][i]:.{n}f}" for _, k, n in KOL]
        sat = [("0" + s[2:] if s.startswith("-0") and float(s) == 0 else s) for s in sat]
        w.writerow([sat[0], f"{i / 360 * T:.4f}"] + sat[1:])

# ---- zaman diyagramı -----------------------------------------------------------------------------------
MAVI, TURUNCU, INK, INK2, IZG, TABAN, GOLGE = "#257de0", "#f47230", "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#ededed"
plt.rcParams.update({"font.family": ["Segoe UI", "DejaVu Sans"], "font.size": 10, "axes.edgecolor": TABAN, "text.color": INK,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "axes.unicode_minus": True})
PAN = [("Cenevre indeksi", "tabla açısı, °", [("tabla", MAVI, "")], (0, 60), (0, 30, 60), None, [IND]),
       ("Tabla kilidi", "durum", [("kilit", MAVI, "")], (0, 1), (0, 1), None, [IND]),
       ("Robot yüksekliği", "parça altı Z, mm", [("parca_alti", MAVI, "")], (380, 430), (380, 405, 430), (Z_YUVA, "yuva üstü 390"), "kaldirma"),
       ("Robot açısı", "kol açısı, °", [("robot_aci", MAVI, "")], (-90, 0), (-90, -45, 0), None, "salinim"),
       ("Kavrayıcı açıklığı", "çene başına, mm", [("cene", MAVI, "")], (0, 5), (0, 2.5, 5), None, "kavrayici"),
       ("Magazin ayırıcı\nsürgü", "ΔY, mm", [("magazin_itici", MAVI, "")], (0, 65), (0, 30, 60), None, "magazin"),
       ("Burç itici", "ΔY, mm", [("burc_itici", MAVI, "")], (-45, 0), (-45, -30, -15, 0), None, "burc"),
       ("Pres koç ucu", "Z, mm", [("koc_ucu", MAVI, "")], (400, 435), (400, 415, 435), (Z_BURC_ON, "ön geçmiş burç üstü 415"), "pres"),
       ("Kontrol probu ve\nüst platform", "ΔZ, mm", [("platen", MAVI, "")], (-32, 0), (-32, -16, 0), None, "platen"),
       ("Tahliye kaldırıcı\nve itici", "ΔZ ve ΔY, mm", [("kaldirici", MAVI, "kaldırıcı ΔZ"), ("tahliye_itici", TURUNCU, "itici ΔY (−Y = ileri, oluğa iter)")], (-62, 40), (-60, -30, 0, 30), None, "kaldirici+itici")]
fig, ax = plt.subplots(len(PAN), 1, figsize=(13, 18), sharex=True, gridspec_kw=dict(hspace=0.42, left=0.165, right=0.975, top=0.925, bottom=0.045))
for A, (ad, bir, seri, lim, tik, ref, olay) in zip(ax, PAN):
    A.set_axisbelow(True)
    A.axvspan(*IND, color=GOLGE, lw=0, zorder=0)
    A.grid(True, color=IZG, lw=0.8)
    pay = (lim[1] - lim[0]) * 0.10
    A.set_ylim(lim[0] - pay, lim[1] + pay)
    A.set_yticks(tik)
    A.set_xlim(0, 360)
    for s in ("top", "right"):
        A.spines[s].set_visible(False)
    A.tick_params(length=0)
    A.set_ylabel(bir, fontsize=9)
    A.yaxis.set_label_coords(-0.042, 0.5)
    A.text(-0.192, 0.5, ad, transform=A.transAxes, ha="left", va="center", fontsize=11.5, fontweight="semibold", linespacing=1.3)
    if ref:
        A.axhline(ref[0], color=INK2, lw=1.5, dashes=(6, 4), zorder=2)
        A.annotate(ref[1], (62, ref[0]), xytext=(0, 3), textcoords="offset points", ha="left", va="bottom", fontsize=9, color=INK2, zorder=2.5)
    for key, renk, et in seri:
        A.plot(th, d[key], color=renk, lw=2, solid_joinstyle="round", solid_capstyle="round", zorder=3, label=et or None,
               drawstyle="steps-post" if key == "kilit" else "default")
    if isinstance(olay, list):
        sin = [x for ar in olay for x in ar]
    elif olay == "kavrayici":
        sin = [x for i in (2, 5) for x in (OLAY[olay][i][0], sum(OLAY[olay][i][:2]))]
    else:
        sin = [] if "+" in olay else [x for t0, b, *_ in OLAY[olay] for x in (t0, t0 + b)]
    for x in sin:
        A.annotate(tr(x), (x, 1.0), xycoords=("data", "axes fraction"), xytext=(0, 2), textcoords="offset points", ha="center", va="bottom", fontsize=8, color=INK2)
        A.plot([x, x], [0.95, 1.0], transform=A.get_xaxis_transform(), color=INK2, lw=1, clip_on=False)
ax[1].set_yticks((0, 1), ("çözük", "kilitli"))
ax[4].set_yticks((0, 2.5, 5), ("0", "2,5", "5"))
ax[1].set_ylabel("")
ax[8].text(30, -16, "Üst konumdan alt konuma uç altı Z (mm)\nS2 pilot 425 → 393,  S3 zımba 447 → 415\nS5 prob 430 → 398 (varsayım)", fontsize=8.5, color=INK2, va="center", linespacing=1.4)
ax[5].text(250, 33, f"+Y = ileri, parçayı alma noktasına sürer\nrobot alma noktasında {tr(rin['t0'])}–{tr(rka['t1'])}: sürgü geride", fontsize=8.5, color=INK2, va="center", linespacing=1.4)
ax[6].text(275, -25, "−Y = ileri, burcu zımba altına sürer", fontsize=8.5, color=INK2, va="center")
son = ax[-1]
ek = "kaldırıcı {}–{} ve {}–{},  itici {}–{} ve {}–{}".format(*[tr(x) for k in ("kaldirici", "itici") for t0, b, *_ in OLAY[k] for x in (t0, t0 + b)])
son.text(0.0, 1.0, ek, transform=son.transAxes, fontsize=8, color=INK2, va="bottom", ha="left")
son.legend(loc="center left", bbox_to_anchor=(0.0, 0.3), frameon=False, fontsize=9.5, handlelength=1.6)
son.set_xticks(range(0, 361, 30))
son.set_xlabel(f"Ana mil açısı θ, °   (30 dev/dk, 1° = {tr(MS, 2)} ms, 360° = {tr(T)} s)", fontsize=11, color=INK)
for A in ax[:-1]:
    A.tick_params(labelbottom=False)
ax[0].text(sum(IND) / 2 + 24, 8, "tabla dönüyor", ha="center", fontsize=9.5, color=INK2)
ax[0].text(245, 30, "tabla duruyor (240°)", ha="center", va="center", fontsize=9.5, color=INK2)
fig.text(0.012, 0.975, "Ana mil zaman diyagramı, bir üretim çevrimi", fontsize=17, fontweight="semibold", ha="left", va="center")
fig.text(0.012, 0.953, "Gri bölge: tablanın döndüğü aralık (θ = 0,1° ile 120,1°). Panel üstündeki sayılar hareketin başlangıç ve bitiş açısı. ΔY, ΔZ: dünya ekseninde yer değiştirme. Analitik hesap, CAD ölçümü değil.",
         fontsize=10, color=INK2, ha="left", va="center")
fig.savefig(RAPOR / "zaman_diyagrami.png", dpi=130, facecolor="white")
plt.close(fig)

# ---- rapor ---------------------------------------------------------------------------------------------
L = []
y = L.append
B = {x["no"]: x for x in DEN}
kotu = [x for x in DEN if x["s"] == "YETERSİZ"]
sinirda = [x for x in DEN if x["s"] == "SINIRDA"]
DAR = {"e2": "burç itici ile zımba (y-z düzlemi)", "n": "zımba altı ile sürülen yeni burç üstü", "e1": "burç itici ile zımba yanı (e2 ile aynı çift, yalnız y)",
       "d": "kaldırıcı ile yuva altı", "f1": "tahliyede parça altı ile yuva üstü"}
dar = sorted((x for x in DEN if x["br"] == "mm" and x["no"] != "k" and x["b"] < 5), key=lambda x: x["b"])   # k boşluk değil, çene açıklığı
y("# ZAMANLAMA · opus56-mechanical-automation\n")
y("Kaynak: `hesap/zamanlama.py` (girdi yalnız ana mil açısı θ, kinematik kaynağı `hesap/kinematik.py`). Örnekleme 0,01° ve bütün olay sınırları; en küçük değerler iki ondalığa yuvarlanmıştır.\n")
y("Etiketsiz bütün sayılar **analitik hesap** sınıfındadır. Tahmin ve varsayımlar ayrıca işaretlidir. Bu raporda **CAD ölçümü yoktur**; CAD taraması ayrıca yapılmalıdır.\n")
y("## 1 · Sonuç\n")
y(f"{len(DEN)} denetim: {sum(x['s'] == 'UYGUN' for x in DEN)} UYGUN, {len(sinirda)} SINIRDA{' (' + ', '.join(x['no'] for x in sinirda) + ')' if sinirda else ''}, "
  f"{len(kotu)} YETERSİZ{' (' + ', '.join(x['no'] for x in kotu) + ')' if kotu else ''}. Tek tek denetlenen çiftlerde zaman çakışması bulunmadı.\n")
y("5 mm altındaki bütün boşluklar, dardan genişe:\n")
for x in dar:
    y(f"- {x['no']}: {DAR.get(x['no'], x['konu'])}, {tr(x['b'], 2)} mm [{x['sinif']}]")
y(f"\nPlanda ayrıca itilmiş parça ile tabla diskinin kenarı arasında {tr(r_cik - R_PARCA - R_TABLA, 2)} mm vardır (m); kaldırıcı üstteyken parça diskten {tr(Z_KALD + S_ej - Z_DISK)} mm yüksektedir.\n")
y(f"**Tasarım koşulu:** alma noktasında parçayı tutan ayrı bir yuva ya da sabit dayama şarttır. Sürgü parçayı bırakıp geri döner; parça θ = {tr(cek['t0'])}° ile {tr(H['Kavrayıcı (çene başına)', 'kapanma']['t1'])}° arasında "
  f"({tr((H['Kavrayıcı (çene başına)', 'kapanma']['t1'] - cek['t0']) * MS, 0)} ms) sürgüsüz bekler.\n")
y("![Zaman diyagramı](zaman_diyagrami.png)\n")
y("## 2 · Karşılıklı engelleme denetimi\n")
y("| no | denetim | en küçük boşluk | θ | ölçüt (en az) | sonuç | sınıf |\n|---|---|---|---|---|---|---|")
for x in DEN:
    y(f"| {x['no']} | {x['konu']}{' (' + x['a'] + ')' if x['a'] else ''} | {tr(x['b'],2)} {x['br']} | {tr(x['t'])}° | {tr(x['o'],1)} {x['br']} | {x['s']} | {x['sinif']} |")
y("\nÖlçütler D21 dışında şartnameden gelmez, bu raporun kabulüdür (mühendislik tahmini). SINIRDA: ölçüt sağlanıyor ama pay 0,10 mm genel toleranstan küçük.\n")
y("İşaret kuralı (tablo, diyagram, CSV): ΔY ve ΔZ dünya eksenindedir. Magazin sürgüsü +Y yönünde, burç itici ve tahliye itici −Y yönünde ileri gider.\n")
y("Notlar:\n")
y(f"- **a:** Parça tabla diskinin üstüne θ = {tr(t_ust)}° açısında girer, o anda strok 50 mm. İniş indeks bitmeden {tr(IND[1]-H['Robot dikey','yuvaya iniş']['t0'],0)}° önce başlar; indeks bittiğinde strok {tr(np.interp(IND[1], th, d['z_robot']),2)} mm. "
  f"Parça altı yuva ağzına (Z=390) θ = {tr(tc['yuva_giris'])}° açısında iner, tabla {tr(tc['yuva_giris']-IND[1])}° ({tr((tc['yuva_giris']-IND[1])*MS,0)} ms) önce durmuştur.")
y(f"- **e:** İtici en ilerideyken zımbaya yan boşluk yalnız {tr(y_min,2)} mm, fakat o anda zımba ucu iticinin en az {tr(z_y,2)} mm üstünde. Yükseklikler θ = {tr(t_e0)}° ile {tr(t_e1)}° arasında örtüşür. "
  f"Zımba burca (üst yüz 445, varsayım) θ = {tr(tc['zimba_burc'])}° açısında değer; itici o ana kadar {tr(itici_geri,2)} mm çekilmiştir.")
y(f"- **f:** İtici ileri hareketinin tamamında kaldırıcı üst konumdadır (Z=393,5), kaldırıcı {tr(ileri['t0']-H['Tahliye kaldırıcı','kalkış']['t1'],0)}° önce durmuştur. "
  f"İticinin dönüşü ise parça kalkmışken değil, kaldırıcı inerken olur (kaldırıcı Z {tr(kz_ge.max(),1)} → {tr(kz_ge.min(),1)}). O sırada istasyonda parça olmadığı için bu engelleme değildir; itici tabanının Z=393,5 üstünde kalması koşuldur. İtici tabla dönmeden {tr(f_ind,0)}° önce geridedir.")
y(f"- **n:** Yeni burcun ön kenarı zımbanın altına θ = {tr(t_n0)}° açısında girer; platform {tr(t_n1)}° açısına kadar üst konumda durur. Boşluk bu sürede sabit {tr(B['n']['b'], 2)} mm, ölçüte göre pay sıfırdır: 0,1 mm yükseklik hatası ölçütü bozar. "
  f"Öneri (uygulanmadı): burç magazini tabanını ve iticiyi 1 mm indirmek. O zaman bu boşluk {tr(B['n']['b'] + 1, 2)} mm, i maddesindeki boşluk {tr(B['i']['b'] - 1, 2)} mm olur.")
y(f"- **g:** Dönüş kamı en erken strok {tr(B['g']['b'], 2)} mm iken başlar. Dönüş 0,1° değerini aştığında yükseklik en az {tr(g_e, 2)} mm (θ = {tr(tg_e)}°).")
y(f"- **h:** Sürgü θ = {tr(sur['t0'])}° ile {tr(sur['t1'])}° arasında +Y yönünde {tr(sur['strok'], 2)} mm gidip parçayı alma noktasına sürer, {tr(cek['t0'])}° açısına kadar ileride bekler, {tr(cek['t1'])}° açısında tam geri döner. "
  f"Robot alma noktasında aşağıda ya da düşey hareketliyken ({tr(rin['t0'])}° ile sonraki turda {tr(rka['t1'])}°) sürgü tam geridedir (ΔY en çok {tr(h_surgu, 2)} mm), parçayı tutmaz. "
  f"Aradaki pay {tr(sur['t0'] - rka['t1'])}° ({tr(rka['t1'])} → {tr(sur['t0'])}) ve {tr(rin['t0'] - cek['t1'])}° ({tr(cek['t1'])} → {tr(rin['t0'])}). Sürgü geri konumdan ayrıkken robot en yakın {tr(B['h1']['b'], 2)} mm uzakta, strok {tr(z_h, 1)} mm.")
y(f"- **Yön kontrolü:** kam sentezinde magazin makarası dünya y = {tr(YON['magazin'][0], 2)} → {tr(YON['magazin'][1], 2)} mm, tahliye makarası {tr(YON['itici'][0], 2)} → {tr(YON['itici'][1], 2)} mm gider. Makara ve üst uç pivotun (z=95) aynı tarafında olduğu için üst uçlar {tr(YON['magazin'][2], 1)} ve {tr(YON['itici'][2], 1)} mm gider. "
  f"Alma noktası y = {tr(-RR, 2)}; magazin ekseni y = {tr(-RR - S_mg, 2)} olur. Betik bu işareti her çalışmada sınar.")
y(f"- **l:** Sürgü ön yüzü parçaya arkadan değerek iter kabul edilirse ve magazin ekseni alma noktasına tam {tr(S_mg, 2)} mm ise, sürgü tam gerideyken ön yüzü düşen parçanın arka kenarıyla aynı hizadadır (boşluk 0). Magazin ekseni biraz yakın konmalıdır; örneğin 63 mm için boşluk 2 mm (mühendislik tahmini).")
y(f"- **k:** Kavrayıcı açıkken iki kamın farkı tam sabit değildir; çene açıklığı {tr(d['cene'][(th > 175.2) & (th < 327.1)].min(),2)} ile {tr(d['cene'].max(),2)} mm arasında oynar (tolerans ±0,10 mm içinde). Kapalıyken fark sıfırdır.")
y("- Tabla dönerken hareket eden mekanizmalar: robot dikey, robot dönüş, magazin sürgüsü. Pres, platform, burç itici, kaldırıcı ve tahliye itici bu aralıkta tam durur.\n")
y("## 3 · Başlangıç fazı ve çalışma aralığı\n")
y(f"Bütün açılara ortak {tr(FAZ,3)}° faz dahildir. Etkin aralık: hareketin uç konumdan 0,1 mm (dönüşte 0,1°) ayrıldığı ve son 0,1 değerine girdiği açılar.\n")
y("| mekanizma | hareket | başlangıç | bitiş | açı | süre | strok | hareket kanunu | etkin aralık |\n|---|---|---|---|---|---|---|---|---|")
y(f"| Cenevre tablası | indeks | {tr(IND[0])}° | {tr(IND[1])}° | 120° | {tr(120*MS,0)} ms | 60,00 ° | Cenevre (6 yarık) | |")
y(f"| Tabla kilidi | kilitli | {tr(IND[1])}° | {tr(360+IND[0])}° | 240° | {tr(240*MS,0)} ms | | | |")
for h in HAR:
    y(f"| {h['mek']} | {h['har']} | {tr(h['t0'])}° | {tr(h['t1'])}° | {tr(h['b'],0)}° | {tr(h['b']*MS,0)} ms | {tr(h['strok'],2)} {h['br']} | {h['k']} | {tr(h['e0'])}° – {tr(h['e1'])}° |")
y("\nİşlem anları (konum eğrisinin ilgili Z değerini geçtiği θ):\n")
y("| olay | giriş | çıkış |\n|---|---|---|")
y(f"| S2 pilot parça üstünün (400) altında | {tr(tc['pilot_gir'])}° | {tr(tc['pilot_cik'])}° |")
y(f"| S3 zımba burç üstünün (445, varsayım) altında | {tr(tc['zimba_burc'])}° | {tr(tc['zimba_ust'])}° |")
y(f"| S4 koç ucu ön geçmiş burç üstünün (415) altında | {tr(tc['koc_gir'])}° | {tr(tc['koc_cik'])}° |")
y(f"| S5 prob ucu parça üstünün (400) altında (varsayım) | {tr(tc['prob_gir'])}° | {tr(tc['prob_cik'])}° |")
y(f"| S6 kaldırıcı yuva altının (357) üstünde | {tr(tc['kald_357'])}° | {tr(tc['kald_iner'])}° |")
y(f"| S6 kaldırıcı parçaya değer (380) / parça yuvadan çıkar (390) | {tr(tc['kald_380'])}° / {tr(tc['kald_390'])}° | |\n")
y("## 4 · Sıra payları\n")
y("| önce | sonra | nominal pay | süre | 0,1 eşiğiyle etkin pay |\n|---|---|---|---|---|")
for a, b, t1, t2_, p_, e_ in SIR:
    y(f"| {a} | {b} | {tr(p_)}° | {tr(p_*MS)} ms | {tr(e_)}° |")
y("\nEn dar üç pay kavrayıcıdadır: iniş sonu ile çene hareketi ve açılma sonu ile kalkış arasında nominal yalnız 1,0° (5,6 ms) var. Hareket kanunları uçlarda çok yavaş olduğu için etkin pay daha büyüktür; "
  "yine de mafsal ve kremayer boşluğu bu payı yer. Boşluk ölçülürse bu üç geçiş ilk bakılacak yerdir.\n")
y("## 5 · Varsayımlar\n")
for s in ("Yükseklikler görev verisinden: yuva üstü 390, parça 380..400, ön geçmiş burç üstü 415, yuva altı 357, zımba 447, pilot 425, koç ucu 435, kaldırıcı 354. Bilezik Ø54, tabla Ø270 `kurulum/a02_cenevre.py` dosyasından okundu.",
          "S5 prob ucu için ölçü verilmedi: üst konum 430, alt konumda serbest uç 398 (2 mm yay sıkışması) kabul edildi (mühendislik tahmini). Pres basmamışsa burç üstü 415 olur, prob yayı en az 17 mm sıkışabilmelidir.",
          "Burç itici ön yüzü düz kabul edildi. Burç itilirken Z=425..445 arasında varsayıldı. Burcun 425'ten parça deliğine (400) kadar kılavuzlanması gerekir, bu hesapta kılavuz yok.",
          "Çene, robot kolu, platform kolları ve tahliye oluğu hacimleri bu hesaba girmez; yalnız verilen uç yükseklikleri ve Ø40 parça dairesi denetlendi.",
          "Cenevre kilidi ideal: indeks dışında tabla sapması sıfır. Boşluk, esneme, kayış ve dişli boşluğu yok; ana mil hızı sabit 30 dev/dk.",
          "Magazin düşme süresi sürtünmesiz serbest düşme ile hesaplandı (mühendislik tahmini).",
          "Magazin ekseni için konum verilmedi; alma noktasından bir sürgü stroku (65 mm) geride kabul edildi."):
    y("- " + s)
y("\n## 6 · Doğrulanmayanlar\n")
y("- Katılar arası gerçek boşluk (en çok 2° adımlı çakışma taraması, R13) yapılmadı.\n- Çene ucu ile yuva bileziği (Z=390), robot kolu ile platform kolları, itici tabanı ile kaldırıcı arası denetlenmedi: ölçüleri henüz yok.\n- Alma noktasındaki yuva ya da dayama henüz tasarlanmadı; bu rapor yalnız gerekli olduğunu gösterir. Serbest parçanın kurs aşımı tahmini `KAM_RAPORU.md` B7 maddesindedir.\n"
  "- Parça tahliye sırasında kaldırıcıdan oluğa geçerken desteksiz kalma ihtimali hesaplanmadı.\n")
y("`durum_tablosu.csv`: 0..360° için 1° adımla bütün durumlar (virgül ayraçlı, ondalık nokta, UTF-8). `_dY_mm` sütunları dünya Y yer değiştirmesidir.")
y("\n## 7 · Bağımsız denetim\n")
y("| no | bulgu | karar | sonuç |\n|---|---|---|---|")
y(f"| 1 | Magazin sürgüsünün yönü ters yorumlanmış (kritik) | Doğru | {tr(sur['t0'])}–{tr(sur['t1'])}° parça sürme (+Y), {tr(cek['t0'])}–{tr(cek['t1'])}° geri çekilme olarak düzeltildi: h, l, bölüm 3 ve 4, diyagram, CSV sütunu (`magazin_surgu_dY_mm`). Alma noktasında yuva ya da dayama tasarım koşulu yazıldı. Çakışma yok sonucu değişmedi. |")
y(f"| 2 | Düşme süresi yanlış bekleme penceresiyle hesaplanmış (orta) | Doğru | Pencere {tr(sur['t0'] + 360 - cek['t1'], 0)}° = {tr(bek)} ms, pay {tr(B['l']['b'])} ms (eski 47,3 ms geçersiz). |")
y(f"| 3 | Yeni burcun zımba altına sürülmesi denetlenmemiş (orta) | Doğru | n maddesi eklendi: {tr(B['n']['b'], 2)} mm, {B['n']['s']}, ölçüte göre pay sıfır. En dar boşluk listesi artık denetim tablosundan üretiliyor. |")
y(f"| 4 | En küçük değerler 0,1° örnek noktasında alınmış (küçük) | Doğru | 0,01° adım ve olay sınırları: a1 {tr(B['a1']['b'], 2)}, g {tr(B['g']['b'], 2)}, h1 {tr(B['h1']['b'], 2)}, e1 {tr(B['e1']['b'], 2)}, e2 {tr(B['e2']['b'], 2)} mm. Kararlar değişmedi. |")
y("| 5 | Tahliye iticinin işareti diyagram ile CSV'de farklı (küçük) | Doğru | Her yerde dünya ΔY kullanılıyor (ileri = −Y); işaret kuralı bölüm 2'de, sütun adları `_dY_mm`. |")
y("\nBu tablo düzeltmeyi yapanın kaydıdır, yeni bir onay değildir; düzeltilmiş rapor yeniden denetlenmelidir.")
(RAPOR / "ZAMANLAMA.md").write_text("\n".join(L) + "\n", encoding="utf-8")

for x in DEN:
    print(f"{x['no']:3s} {x['b']:8.2f} {x['br']:2s} teta {x['t']:6.1f} olcut {x['o']:5.1f} {x['s']:9s} {x['konu']}")
print({k: round(v, 1) for k, v in tc.items()})
print("indeks bitince strok", round(float(np.interp(IND[1], th, d["z_robot"])), 2), "itici en ileri y-bosluk", round(y_min, 3), "z", round(z_y, 2), "t_ust", t_ust, "g etkin", g_e)
