"""Kam ve Cenevre raporu (analitik hesap, CAD ölçümü değil).
Kaynak: mek.py, kinematik.py, kamlar.py (yalnız import). Çıktı: raporlar/KAM_RAPORU.md, kam_*.png, kam_tablosu.csv"""
import sys, csv, time
from pathlib import Path
sys.dont_write_bytecode = True
BURA = Path(__file__).resolve().parent
sys.path.insert(0, str(BURA))
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import brentq, minimize_scalar
import kinematik as K, kamlar
from mek import KAN, OMEGA, T, D2R, yasa, cenevre
from kinematik import OLAY, FAZ, durum, pres
from kamlar import KAM, RF, R0, kam, Qu, Ql

sys.stdout.reconfigure(encoding="utf-8")
RAP = BURA.parent / "raporlar"; RAP.mkdir(exist_ok=True)
W = OMEGA                                   # rad/s, ana mil
DPS = 360 / T                               # derece/s
AD = dict(kaldirma="Kaldırma (robot dikey)", salinim="Salınım (robot 90°)", kavrayici="Kavrayıcı", platen="Üst platform",
          pres="Pres (toggle)", kaldirici="Tahliye kaldırıcı", itici="Tahliye itici", magazin="Parça ayırıcı (magazin)", burc="Burç itici")
YAZ = {"345": "3-4-5 polinom", "sik": "sikloidal", "ms": "modifiye sinüs"}
ALT = {"platen"}; OTE = {"itici", "magazin"}

def tr(x, n=1, isaret=False):
    if x is None or not np.isfinite(x): return "yok"
    s = f"{x:+,.{n}f}" if isaret else f"{x:,.{n}f}"
    s = s.replace(",", " ").replace(".", ",")
    return s if float(f"{x:.{n}f}") != 0 else s.lstrip("-+")

def ust(x):
    """1,2e-5 biçimi, ondalık virgül"""
    return "0" if x == 0 else f"{x:.1e}".replace(".", ",").replace("e-0", "e-")
def ar(t0, b):
    """Aralık, 360'a göre: başlangıç → bitiş (süre)"""
    return f"{tr(t0 % 360, 3)} → {tr((t0 + b) % 360, 3)} ({tr(b, 0)}°)"

# ---- çıkışlar: x = L*sin(p0+psi) + sabit (durum() ile aynı ifadeler) -----------------------------------
SINUS = dict(kaldirma=(K.Lk, np.degrees(np.arcsin(-25 / K.Lk))), salinim=(K.H_sw, -K.G_sw / 2), platen=(-K.Lk, -K.G_pl / 2),
             kaldirici=(K.L_ej, -K.G_ej / 2), burc=(K.H_bu, K.G_bu / 2), magazin=(-K.H_mg, K.G_mg / 2), itici=(-K.H_ep, -K.G_ep / 2))
_x = np.cos(np.pi * (np.arange(60) + .5) / 60)
_psi = (_x + 1) / 2 * K.G_pr
_ch = np.polynomial.Chebyshev.fit(_psi, [pres(q)["tip"] for q in _psi], 32, domain=[0, K.G_pr])
_pt = np.linspace(0, K.G_pr, 401)
CHEB_HATA = np.abs(_ch(_pt) - [pres(q)["tip"] for q in _pt]).max()

def zincir(f, g):
    """f=(f,f',f'',f''') psi derecesine göre; g=(psi, psi', psi'', psi''') ana mil radyanına göre -> x, v, a, j (saniye)"""
    f0, f1, f2, f3 = f; _, a, b, c = g
    return np.array([f0, f1 * a * W, (f2 * a * a + f1 * b) * W**2, (f3 * a**3 + 3 * f2 * a * b + f1 * c) * W**3])
def sinus(L, p0, g):
    u = np.radians(p0 + g[0]); d = D2R
    r = zincir((L * np.sin(u), L * np.cos(u) * d, -L * np.sin(u) * d * d, -L * np.cos(u) * d**3), g); r[0] -= L * np.sin(np.radians(p0)); return r
def cikis(ad, th):
    g = yasa(OLAY[ad], th)
    if ad == "pres": return zincir([_ch(g[0]), _ch.deriv(1)(g[0]), _ch.deriv(2)(g[0]), _ch.deriv(3)(g[0])], g)
    if ad == "kavrayici":
        L, p0 = SINUS["kaldirma"]; return sinus(L, p0, g) - sinus(L, p0, yasa(OLAY["kaldirma"], th))
    return sinus(*SINUS[ad], g)
ANAHTAR = dict(kaldirma="z_robot", salinim="kremayer", kavrayici="kavr_itme", platen="platen", pres="koc_ucu", kaldirici="kaldirici",
               itici="tahliye_itici", magazin="magazin_itici", burc="burc_itici")
# grafik ve tabloda kullanılan çıkışlar: (ad, birim, çarpan)
JAW = K.p["gripper_stroke"] / K.GR
CIK = dict(kaldirma=("robot kolonu Z", "mm", 1), salinim=("robot kolonu dönüşü", "°", -np.degrees(1 / K.RP)), kavrayici=("çene başına açılma", "mm", JAW),
           platen=("üst platform Z", "mm", 1), pres=("koç ucu Z", "mm", 1), kaldirici=("kaldırıcı Z", "mm", 1),
           itici=("tahliye iticisi Y", "mm", 1), magazin=("magazin sürgüsü", "mm", 1), burc=("burç iticisi Y", "mm", 1))
EK = [("salinim", "kremayer", "mm", 1), ("kavrayici", "itme çubuğu (kolona göre)", "mm", 1)]

def izgara(ad, n=36000):
    ol = OLAY[ad] + (OLAY["kaldirma"] if ad == "kavrayici" else [])
    uc = np.array([[t + 1e-7, t + b - 1e-7, t - 1e-7, t + b + 1e-7] for t, b, _, _ in ol]).ravel() % 360
    return np.sort(np.r_[np.arange(n) * 360 / n, uc])

# ---- kam geometrisi, bağımsız formüller ----------------------------------------------------------------
def hatve_analitik(ad, r):
    """Hatve eğrisi eğriliği kapalı formülle (karmaşık düzlem), basınç açısı kapalı formülle."""
    t = r["th"] * D2R; e = np.exp(-1j * t)
    if ad in OTE:
        g, g1, g2 = r["g"], r["g1"], r["g2"]; s0 = abs(r["c"][0][0] + g[0]); s = s0 + g
        C1 = -e * (g1 - 1j * s); C2 = -e * (g2 - 2j * g1 - s)
        phi = np.degrees(np.arctan2(np.abs(g1), s))
    else:
        Q = Ql if ad in ALT else Qu; sg = 1 if ad in ALT else -1
        q = complex(*Q); a = r["a"]; ch = np.radians(r["chi"]); c1 = sg * r["g1"] * D2R; c2 = sg * r["g2"] * D2R
        E = np.exp(1j * ch) * e; w = c1 - 1
        C1 = -1j * q * e + 1j * a * w * E; C2 = -q * e + a * (1j * c2 - w * w) * E
        qe = Q[0] * np.cos(ch) + Q[1] * np.sin(ch); qs = np.abs(Q[0] * np.sin(ch) - Q[1] * np.cos(ch))   # -q cos(psi), q sin(psi)
        phi = np.degrees(np.arctan2(np.abs(qe + a * (1 - c1)), qs))
    k = -(np.conj(C1) * C2).imag / np.abs(C1)**3
    return k, phi
def olay_tablosu(ad):
    """(başlangıç, süre, tür) listesi, duruşlar dahil. Tür: kam yarıçapı büyüyorsa yükselme."""
    ol = sorted(OLAY[ad]); r = []
    for i, (t, b, g, k) in enumerate(ol):
        r.append((t, b, "yükselme" if g > 0 else "dönüş", k, g)); s = ol[(i + 1) % len(ol)][0] + (360 if i == len(ol) - 1 else 0)
        if s - (t + b) > 1e-9: r.append((t + b, s - t - b, "bekleme", "", 0))
    return r
def incele(ad):
    r = kam(ad); k, phi = hatve_analitik(ad, r); kon = k > 1e-6; ick = k < -1e-6
    rd = 1 / k[kon].max(); ri = 1 / np.abs(k[ick]).max() if ick.any() else np.inf
    yuk, don = r["g1"] > 1e-9, r["g1"] < -1e-9
    P, C = r["P"], r["C"]
    # alt kesme: her makara konumundan bütün profile en kısa uzaklık = makara yarıçapı olmalı
    from scipy.spatial import cKDTree
    d = cKDTree(P.T).query(C.T)[0] - RF
    Rp = np.hypot(*P); i = int(np.argmax(np.where(yuk | don, r["phi"], 0)))
    g = yasa(OLAY[ad], izgara(ad))
    if ad in OTE:                                                   # OLAY genliği üst kolun derecesidir; çubuk yolu mm, genliği kam() makara yolundan
        olcek = np.ptp(r["g"]) / np.ptp(g[0]); g = [olcek * x for x in g]
    return dict(r=r, k=k, phi=r["phi"], phimax=r["phimax"], th_phi=r["th"][i], phi_y=r["phi"][yuk].max(), phi_d=r["phi"][don].max(),
                phi_fark=np.abs(phi - r["phi"]).max(), rho_d=rd, rho_i=ri, prof_d=rd - RF, prof_i=ri + RF, th_rho=r["th"][int(np.argmax(k))],
                rho_mek=r["rhoC"][r["rhoC"] > 0].min(), kesme=np.abs(d).max(), Rb=Rp.min(), Rm=Rp.max(), Ra=r["R"].min(), Rc=r["R"].max(),
                kol=[g[0].max() - g[0].min(), np.abs(g[1]).max() * W, np.abs(g[2]).max() * W**2, np.abs(g[3]).max() * W**3])
def cubuk_denetimi(ad, B):
    """Öteleme çubuğu: tablo değerleri ile makara merkezi yolunun sayısal türevi arasındaki en büyük fark (yol mm, hız ve ivme tepe %)"""
    x = B["r"]["c"][0]; h = 2 * np.pi / len(x); v = np.abs(np.roll(x, -1) - np.roll(x, 1)).max() / 2 / h * W; a = np.abs(np.roll(x, -1) - 2 * x + np.roll(x, 1)).max() / h**2 * W**2
    yol = K.H_fl * (K.S_ep / K.H_ep if ad == "itici" else K.S_mg / K.H_mg)      # benzer üçgen: alt kol x strok / üst kol
    f = abs(B["kol"][0] - yol), 100 * abs(B["kol"][1] / v - 1), 100 * abs(B["kol"][2] / a - 1); assert f[0] < 1e-6 and max(f[1:]) < .1, (ad, f)
    return f
def yasa_karsilastir(ad):
    asil = kamlar.OLAY; s = {}
    try:
        for kn in KAN:
            kamlar.OLAY = {**asil, ad: [(t, b, g, kn) for t, b, g, _ in asil[ad]]}; r = kam(ad); q = r["rhoC"]
            s[kn] = (r["phimax"], q[q > 0].min() - RF, np.abs(r["g2"]).max() * W**2)
    finally: kamlar.OLAY = asil
    return s

# ---- Cenevre -------------------------------------------------------------------------------------------
CG = K.p["geneva_center_distance"]; N = K.p["station_count"]; LAM = np.sin(np.pi / N); RPIM = CG * LAM; RCARK = CG * np.cos(np.pi / N)
RM = 8.0; YW = 8.05; RK = RPIM - RM - 4.1; RKY = RK + 0.1; DIP = RPIM - 0.5   # kurulum/a00, a02, a03 (tasarım değeri, ölçüm değil)
def cen_formul(al):
    q = 1 + LAM**2 - 2 * LAM * np.cos(al)
    return LAM * (np.cos(al) - LAM) / q, -LAM * (1 - LAM**2) * np.sin(al) / q**2, -LAM * (1 - LAM**2) * (q * np.cos(al) - 4 * LAM * np.sin(al)**2) / q**3
def cark_siniri(ds=0.04):
    """Çark (sabit, bir yarık +30°'de) sınır noktaları: yarık duvarı ve dibi, dış çember, kilit yayı"""
    x1 = np.sqrt(RCARK**2 - YW**2); x = np.arange(DIP, x1, ds); fi = np.linspace(np.pi / 2, 1.5 * np.pi, 600)
    y = [np.c_[x, x * 0 + YW], np.c_[x, x * 0 - YW], [[x1, YW], [x1, -YW]], np.c_[DIP + YW * np.cos(fi), YW * np.sin(fi)]]
    L = CG * np.array([np.cos(np.pi / N), np.sin(np.pi / N)]); f = np.linspace(0, 2 * np.pi, 6000)
    ya = np.c_[L[0] + RKY * np.cos(f), L[1] + RKY * np.sin(f)]; y.append(ya[np.hypot(*ya.T) <= RCARK])
    o = np.linspace(0, 2 * np.pi / N, 2400); c = np.c_[RCARK * np.cos(o), RCARK * np.sin(o)]
    y.append(c[(np.hypot(*(c - L).T) >= RKY) & (np.abs(c[:, 1]) >= YW) & (o < np.pi / N * 2 - np.arcsin(YW / RCARK))])
    p = np.vstack(y); r = []
    for i in range(N):
        a = np.pi / N * (1 + 2 * i); r.append(p @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]))
    return np.vstack(r)
SINIR = cark_siniri(); DM = np.array([CG, 0.0])
YAKIN = SINIR
def dondur(p, a): c, s = np.cos(a), np.sin(a); return p @ np.array([[c, s], [-s, c]])
def cark_isaret(p):
    """Nokta çark malzemesinin dışındaysa +, içindeyse - (çark dönmemiş, yarık 30+60i)"""
    d = np.hypot(*p.T) - RCARK
    for i in range(N):
        d = np.maximum(d, RKY - np.hypot(p[:, 0] - CG * np.cos(np.pi / 3 * i), p[:, 1] - CG * np.sin(np.pi / 3 * i)))
        q = dondur(p, -np.pi / N * (1 + 2 * i)); d = np.maximum(d, np.where(q[:, 0] >= DIP, YW - np.abs(q[:, 1]), YW - np.hypot(q[:, 0] - DIP, q[:, 1])))
    return d
def bosluk(al, donus, Rh, pim=True, disk=True):
    """al: sürücü açısı (merkez çizgisinden, rad); donus: çarkın başlangıçtan dönüşü (rad). -> (makara boşluğu, kilit diski boşluğu)"""
    u = np.array([-np.cos(al), np.sin(al)]); w = dondur(SINIR, donus); w = w[np.hypot(*(w - DM).T) < 62]
    b1 = np.hypot(*(w - DM - RPIM * u).T).min() - RM if pim else np.inf
    if not disk: return b1, np.inf
    cu = DM + CG * u
    s = np.maximum(np.hypot(*(w - DM).T) - RK, Rh - np.hypot(*(w - cu).T)).min()
    f = np.linspace(0, 2 * np.pi, 1441); D = DM + RK * np.c_[np.cos(f), np.sin(f)]; D = D[np.hypot(*(D - cu).T) >= Rh]
    h = np.arctan2(*(DM - cu)[::-1]); hh = np.arccos((CG**2 + Rh**2 - RK**2) / (2 * CG * Rh)); f = h + np.linspace(-hh, hh, 721); H = cu + Rh * np.c_[np.cos(f), np.sin(f)]
    return b1, min(s, cark_isaret(dondur(np.vstack([D, H]), -donus)).min())
def cark_aci(al):
    """Kuram: giriş -60° -> 0, çıkış +60° -> 60° (rad)"""
    a = np.clip(al, -np.pi / 3, np.pi / 3); return np.arctan2(LAM * np.sin(a), 1 - LAM * np.cos(a)) + np.pi / N
def bosluk_acisi(al, Rh, yon):
    """Sürücü sabitken çarkın yon yönünde dönebildiği açı (rad): makara veya kilit diski temas edene kadar"""
    d0 = cark_aci(al); f = lambda e: min(bosluk(al, d0 + yon * e, Rh))
    a = 0.0
    for b in np.radians([.02, .05, .08, .12, .2, .35, .6, 1, 2]):
        if f(b) < 0: return brentq(f, a, b, xtol=1e-7)
        a = b
    return np.radians(2)

# ---- çizim ------------------------------------------------------------------------------------------------
MAVI, TUR, GRI, KOYU, ORTA, ACIK = "#257de0", "#f47230", "#9c9c9c", "#191919", "#666666", "#eeeeee"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": "#bbbbbb", "axes.linewidth": .8, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": .7, "xtick.color": ORTA, "ytick.color": ORTA,
                     "axes.labelcolor": ORTA, "text.color": KOYU, "figure.facecolor": "white", "savefig.facecolor": "white", "axes.axisbelow": True})
def bant(ax): ax.axvspan(FAZ, FAZ + 120, color="#f3f3f3", lw=0, zorder=0)
SAYI = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.6g}".replace(",", " ").replace(".", ","))
def kam_grafigi(ad, B):
    ad_c, br, m = CIK[ad]; th = izgara(ad, 7200); y = cikis(ad, th); s = y.copy(); s[1:] *= m; s[0] = y[0] * m
    fig, ax = plt.subplots(4, 1, figsize=(9, 11), sharex=True)
    fig.subplots_adjust(left=.13, right=.97, top=.875, bottom=.055, hspace=.30)
    for i, (bas, bb) in enumerate((("Yer değiştirme s", br), ("Hız v", br + "/s"), ("İvme a", br + "/s²"), ("Jerk j", br + "/s³"))):
        ax[i].plot(th, s[i], color=MAVI, lw=1.8); bant(ax[i])
        n = 2 if i == 0 or np.ptp(s[i]) < 40 else 1 if np.ptp(s[i]) < 1000 else 0
        ax[i].set_title(f"{bas} ({bb})", loc="left", fontsize=10.5, fontweight="bold")
        ax[i].set_title(f"en küçük {tr(s[i].min(), n)}   en büyük {tr(s[i].max(), n)}", loc="right", fontsize=9.5, color=ORTA)
        ax[i].set_xlim(0, 360); ax[i].set_xticks(range(0, 361, 30)); ax[i].margins(y=.08)
        ax[i].yaxis.set_major_formatter(SAYI)
    ax[3].set_xlabel("Ana mil açısı θ (°)   ·   1° = 5,56 ms, 30 dev/dk")
    kn = " + ".join(dict.fromkeys(YAZ[o[3]] for o in OLAY[ad]))
    fig.text(.13, .965, f"{AD[ad]} kamı: {ad_c}", fontsize=14, fontweight="bold")
    fig.text(.13, .944, f"Kanun: {kn}.  En büyük basınç açısı {tr(B['phimax'])}°.  Gri bant: tabla dönüyor.  Analitik hesap.", fontsize=9.5, color=ORTA)
    olay = ";  ".join(f"{tr(t, 1)}–{tr(t + b, 1)}° {z}" for t, b, z, _, _ in olay_tablosu(ad) if z != "bekleme").split(";  ")
    fig.text(.13, .927 if len(olay) < 4 else .912, "\n".join(";  ".join(olay[i:i + 3]) for i in range(0, len(olay), 3)), fontsize=8.8, color=ORTA, va="bottom" if len(olay) >= 4 else "baseline")
    fig.savefig(RAP / f"kam_{ad}.png", dpi=125); plt.close(fig)
def profil_grafigi(S):
    fig, ax = plt.subplots(3, 3, figsize=(13, 13.6)); fig.subplots_adjust(left=.05, right=.985, top=.89, bottom=.03, hspace=.25, wspace=.12)
    f = np.linspace(0, 2 * np.pi, 361)
    for a, ad in zip(ax.flat, KAM):
        B = S[ad]; r = B["r"]; P = np.c_[r["P"], r["P"][:, :1]]; C = np.c_[r["C"], r["C"][:, :1]]; c0 = r["c"][:, 0]
        a.fill(*P, color=MAVI, alpha=.12, lw=0); h1, = a.plot(*P, color=MAVI, lw=2)
        h2, = a.plot(*C, color=GRI, lw=1.1, ls=(0, (5, 3))); h3, = a.plot(B["Rb"] * np.cos(f), B["Rb"] * np.sin(f), color=ORTA, lw=1, ls=":")
        h4, = a.plot(c0[0] + RF * np.cos(f), c0[1] + RF * np.sin(f), color=TUR, lw=2); a.plot(15 * np.cos(f), 15 * np.sin(f), color=ORTA, lw=1); a.plot(0, 0, "+", color=ORTA, ms=7)
        if ad in OTE: h5, = a.plot([c0[0], -108], [0, 0], color=TUR, lw=2.2, alpha=.55)
        else:
            Q = Ql if ad in ALT else Qu; h5, = a.plot([c0[0], Q[0]], [c0[1], Q[1]], color=TUR, lw=2.2, alpha=.55); a.plot(*Q, "o", color=ORTA, ms=6)
        a.set_aspect("equal"); a.set_xlim(-110, 110); a.set_ylim(-100, 100); a.set_title(AD[ad], loc="left", fontsize=11.5, fontweight="bold", pad=20)
        a.text(0, 1.02, f"R {tr(B['Rb'])} … {tr(B['Rm'])} mm    φ ≤ {tr(B['phimax'])}°    profil ρ ≥ {tr(B['prof_d'])} mm", transform=a.transAxes, va="bottom", fontsize=9, color=ORTA)
        a.tick_params(labelsize=8.5)
    fig.text(.05, .972, "Dokuz kamın profili, θ = 0 konumunda", fontsize=16, fontweight="bold")
    fig.text(.05, .954, "Yatay eksen y, düşey eksen z (mm), mil merkezine göre. Kam θ ile saat yönünün tersine döner. Analitik hesap, CAD ölçümü değildir.", fontsize=10.5, color=ORTA)
    fig.legend([h1, h2, h3, h4, h5], ["kam profili", "hatve eğrisi (makara merkezi)", "temel daire", "makara Ø24", "takipçi kolu / çubuğu"], loc="upper left", bbox_to_anchor=(.043, .95), ncol=5, frameon=False, fontsize=10)
    fig.savefig(RAP / "kam_profiller.png", dpi=115); plt.close(fig)
def basinc_grafigi(S):
    fig, ax = plt.subplots(3, 3, figsize=(13, 9.2), sharex=True, sharey=True); fig.subplots_adjust(left=.05, right=.985, top=.86, bottom=.06, hspace=.27, wspace=.07)
    for i, (a, ad) in enumerate(zip(ax.flat, KAM)):
        B = S[ad]; r = B["r"]; h = np.abs(r["g1"]) > 1e-9
        l2, = a.plot(r["th"], np.where(~h, B["phi"], np.nan), color=GRI, lw=1.4); l1, = a.plot(r["th"], np.where(h, B["phi"], np.nan), color=MAVI, lw=2)
        l3 = a.axhline(30, color=KOYU, lw=1, ls=(0, (4, 3))); bant(a); a.plot(B["th_phi"], B["phimax"], "o", color=MAVI, ms=6, mec="white", mew=1.2)
        sag = B["th_phi"] > 250; a.annotate(f"{tr(B['phimax'])}° (θ={tr(B['th_phi'], 0)}°)", (B["th_phi"], B["phimax"]), xytext=(-8 if sag else 8, 3), textcoords="offset points", ha="right" if sag else "left", fontsize=9.5)
        a.set_title(AD[ad], loc="left", fontsize=11, fontweight="bold"); a.set_xlim(0, 360); a.set_ylim(0, 35); a.set_xticks(range(0, 361, 60))
        if i > 5: a.set_xlabel("θ (°)")
        if i % 3 == 0: a.set_ylabel("basınç açısı (°)")
    fig.text(.05, .963, "Basınç açısı bütün kamlarda 30° sınırının altında", fontsize=15, fontweight="bold")
    fig.text(.05, .938, "Makara merkezinin hareket yönü ile temas normali arasındaki açı. Gri bant: tabla dönüyor. Analitik hesap.", fontsize=10, color=ORTA)
    fig.legend([l1, l2, l3], ["hareket", "bekleme", "sınır 30° (REQUEST bölüm 05)"], loc="upper left", bbox_to_anchor=(.043, .933), ncol=3, frameon=False, fontsize=9.5)
    fig.savefig(RAP / "kam_basinc_acisi.png", dpi=115); plt.close(fig)
def cenevre_grafigi(G):
    fig, ax = plt.subplots(4, 1, figsize=(9, 11), sharex=True); fig.subplots_adjust(left=.13, right=.97, top=.875, bottom=.055, hspace=.30)
    th = np.r_[np.linspace(0, FAZ, 5)[:-1], FAZ + 1e-9, np.linspace(FAZ, FAZ + 120, 2401)[1:-1], FAZ + 120 - 1e-9, FAZ + 120 + 1e-9, 180, 360]
    ic = (th > FAZ) & (th < FAZ + 120); w, e, j = cen_formul((th - FAZ - 60) * D2R); y = [cenevre(th - FAZ)[0], w * ic * DPS, e * ic * W**2, j * ic * W**3]
    s = slice(20, None, 160)
    for i, (bas, bb, n) in enumerate((("Tabla açısı", "°", 1), ("Açısal hız ω", "°/s", 1), ("Açısal ivme ε", "rad/s²", 2), ("Açısal jerk", "rad/s³", 1))):
        l1, = ax[i].plot(th, y[i], color=MAVI, lw=1.8)
        if i in (1, 2): l2, = ax[i].plot(G["nth"][s], (G["nw"] * DPS if i == 1 else G["ne"] * W**2)[s], "o", color=TUR, ms=5, mec="white", mew=.8)
        ax[i].set_title(f"{bas} ({bb})", loc="left", fontsize=10.5, fontweight="bold"); ax[i].set_title(f"en küçük {tr(np.min(y[i]), n)}   en büyük {tr(np.max(y[i]), n)}", loc="right", fontsize=9.5, color=ORTA)
        ax[i].set_xlim(0, 360); ax[i].set_xticks(range(0, 361, 30)); ax[i].margins(y=.08); ax[i].yaxis.set_major_formatter(SAYI)
    ax[0].text(240, 30, "bekleme: 240° = 1,333 s", ha="center", color=ORTA)
    ax[3].text(240, -95, "Giriş ve çıkışta ivme basamağı var:\nbu iki noktada jerk kuramsal olarak sonsuz.", ha="center", va="center", color=ORTA)
    ax[3].set_xlabel("Ana mil açısı θ (°)   ·   1° = 5,56 ms, 30 dev/dk")
    fig.text(.13, .965, "Cenevre: 6 yarıklı dış, tabla hareketi", fontsize=14, fontweight="bold"); fig.text(.13, .944, "C = 100 mm, pim yarıçapı 50 mm. Analitik hesap, CAD ölçümü değildir.", fontsize=9.5, color=ORTA)
    fig.legend([l1, l2], ["kapalı formül", "sayısal türev (tabla açısından)"], loc="upper left", bbox_to_anchor=(.12, .94), ncol=2, frameon=False, fontsize=9.5)
    fig.savefig(RAP / "kam_cenevre.png", dpi=125); plt.close(fig)
def giris_grafigi(Rh):
    fig, ax = plt.subplots(1, 3, figsize=(14, 6.1)); fig.subplots_adjust(left=.04, right=.99, top=.79, bottom=.07, wspace=.1); f = np.linspace(0, 2 * np.pi, 721)
    gx, gy = np.meshgrid(np.linspace(20, 145, 630), np.linspace(-62, 62, 620)); gp = np.c_[gx.ravel(), gy.ravel()]
    for a, al, ba in zip(ax, np.radians([-60, 0, 60]), ("Giriş, θ = 0,1°", "Orta, θ = 60,1°", "Çıkış, θ = 120,1°")):
        d = cark_aci(al); u = np.array([-np.cos(al), np.sin(al)]); p = DM + RPIM * u; cu = DM + CG * u
        a.contourf(gx, gy, (cark_isaret(dondur(gp, -d)) < 0).reshape(gx.shape), [.5, 1.5], colors=[MAVI], alpha=.22); w = dondur(SINIR, d); a.plot(*w.T, ".", color=MAVI, ms=1.1)
        hr = np.hypot(gx - DM[0], gy - DM[1]); hk = np.hypot(gx - cu[0], gy - cu[1]); a.contourf(gx, gy, ((hr < RK) & (hk > Rh)).astype(float), [.5, 1.5], colors=["#777777"], alpha=.35)
        a.fill(p[0] + RM * np.cos(f), p[1] + RM * np.sin(f), color=TUR, alpha=.85, lw=0); a.plot(DM[0] + RPIM * np.cos(f), DM[1] + RPIM * np.sin(f), color=GRI, lw=1, ls=(0, (5, 3)))
        v = np.array([np.sin(al), np.cos(al)]) * 24; a.annotate("", p + v, p, arrowprops=dict(arrowstyle="-|>", color=KOYU, lw=1.6)); a.plot(*DM, "+", color=KOYU, ms=9)
        a.set_aspect("equal"); a.set_xlim(20, 145); a.set_ylim(-62, 62); a.set_title(ba, loc="left", fontsize=11.5, fontweight="bold", pad=20); a.tick_params(labelsize=8.5)
        vr = v @ (p / np.hypot(*p)) / np.hypot(*v); a.text(0, 1.02, f"pimin tabla eksenine uzaklığı {tr(np.hypot(*p), 1)} mm, hız-yarık açısı {tr(np.degrees(np.arccos(min(1, abs(vr)))), 1)}°", transform=a.transAxes, va="bottom", fontsize=9, color=ORTA)
    fig.text(.04, .935, "Cenevre pimi yarığa teğet girer ve teğet çıkar", fontsize=15, fontweight="bold")
    fig.text(.04, .885, "Mavi: çark. Turuncu: Ø16 makara. Gri: kilit diski. Ok: pim hızının yönü. Kesik çizgi: pim yolu R50. Tabla ekseni (0; 0), sürücü mil (100; 0), mm. Analitik hesap.", fontsize=10, color=ORTA)
    fig.savefig(RAP / "kam_cenevre_giris.png", dpi=115); plt.close(fig)
def oynama_grafigi(ag, ile, ger, tepe):
    """ag: sürücü açısı -60..300; ile/ger: çarkın ileri ve geri dönebildiği açı (derece)"""
    fig, a = plt.subplots(figsize=(10, 5)); fig.subplots_adjust(left=.08, right=.97, top=.75, bottom=.11); th = ag + 60 + FAZ; bant(a)
    l1, = a.plot(th, ile, color=MAVI, lw=2); l2, = a.plot(th, -ger, color=TUR, lw=2); l3 = a.axhline(.1, color=KOYU, lw=1, ls=(0, (4, 3))); a.axhline(-.1, color=KOYU, lw=1, ls=(0, (4, 3)))
    a.set_xlim(0, 360 + FAZ); a.set_xticks(range(0, 361, 30)); a.set_ylim(-.75, .75); a.yaxis.set_major_formatter(SAYI); a.set_xlabel("Ana mil açısı θ (°)"); a.set_ylabel("serbest oynama (°)")
    a.annotate(f"-{tr(tepe[1], 2)}° (θ = {tr(tepe[0], 0)}°)", (tepe[0], -tepe[1]), xytext=(10, -2), textcoords="offset points", fontsize=9.5)
    a.annotate(f"+{tr(tepe[1], 2)}° (θ = {tr(360 + 2 * FAZ + 120 - tepe[0], 0)}°)", (360 + 2 * FAZ + 120 - tepe[0], tepe[1]), xytext=(-10, -2), textcoords="offset points", ha="right", fontsize=9.5)
    fig.text(.08, .93, "Pim yarıktan çıkınca kilit bir süre tek yönlü tutar", fontsize=14, fontweight="bold")
    fig.text(.08, .875, "Sürücü sabitken tablanın dönebildiği açı. Kilit radyal boşluğu 0,1 mm, makara-yarık boşluğu 0,05 mm.\nGri bant: tabla dönüyor. Analitik hesap, CAD ölçümü değildir.", fontsize=9.5, color=ORTA, va="center")
    fig.legend([l1, l2, l3], ["ileri yön", "geri yön", "D6 sınırı ±0,10°"], loc="upper left", bbox_to_anchor=(.07, .845), ncol=3, frameon=False, fontsize=9.5)
    fig.savefig(RAP / "kam_cenevre_oynama.png", dpi=120); plt.close(fig)

# ---- hesap ------------------------------------------------------------------------------------------------
def uc(ad):
    """Çıkış uç değerleri (birim çarpanı uygulanmamış): strok, |v|, |a|, |j| en büyük, a en küçük/en büyük, |a| en büyük olduğu açı"""
    th = izgara(ad); y = cikis(ad, th); return y, th
def dogrula(ad):
    """Zincir kuralı ile durum() çıktısının sayısal türevi arasındaki en büyük fark (tepe değerin yüzdesi) ve yer değiştirme farkı"""
    th = (np.arange(1200) + .37) * .3; h = .01; k = ANAHTAR[ad]; g = lambda t: durum(t)[k]
    m, o, p = g(th - h), g(th), g(th + h); y = cikis(ad, th); hr = h * D2R; hz = lambda t: abs(t).max()
    nv, na = (p - m) / 2 / hr * W, (p - 2 * o + m) / hr**2 * W**2
    ol = OLAY[ad] + (OLAY["kaldirma"] if ad == "kavrayici" else [])        # olay ucuna h'den yakın noktalar türev dışı
    e = np.min([np.abs((th - q + 180) % 360 - 180) for t, b, _, _ in ol for q in (t, t + b)], axis=0) > 2 * h
    y0 = y[0] - (y[0][0] - o[0])
    return hz(o - y0), 100 * hz((nv - y[1])[e]) / hz(y[1]), 100 * hz((na - y[2])[e]) / hz(y[2])
def oteleme_farki(ad):
    """Öteleme kamı doğrusal yolu kanuna bağlar, durum() kol açısını. İki çıkış arasındaki fark (mm, mm/s, mm/s²)"""
    H, G, sg = (K.H_mg, K.G_mg, 1) if ad == "magazin" else (K.H_ep, K.G_ep, -1); th = izgara(ad); g = yasa(OLAY[ad], th)
    lin = -sg * np.array([2 * H * np.sin(np.radians(G / 2)) / G * x * f for x, f in zip(g[:3], (1, W, W * W))]) if ad == "magazin" else -np.array([2 * H * np.sin(np.radians(G / 2)) / G * x * f for x, f in zip(g[:3], (1, W, W * W))])
    return np.abs(cikis(ad, th)[:3] - lin).max(1)
def kacma(ad, mu):
    """İtilen serbest parça: itici yavaşlaması mu*g'yi aşınca parça ayrılır. Dayama yoksa kurs sonunu ne kadar geçer (mm)"""
    t0, b = OLAY[ad][0][:2]; th = np.linspace(t0 + 1e-6, t0 + b - 1e-6, 20001); s, v, a, _ = cikis(ad, th); y = np.sign(s[-1] - s[0]); g = 9810 * mu
    k = (y * v > 0) & (y * a < -g)
    if not k.any(): return 0.0
    i = int(np.argmax(k)); return max(0.0, v[i]**2 / 2 / g - abs(s[-1] - s[i]))

def tablo(bas, sat):
    return "\n".join(["| " + " | ".join(bas) + " |", "|" + "---|" * len(bas)] + ["| " + " | ".join(str(x) for x in s) + " |" for s in sat])

if __name__ == "__main__":
    t_bas = time.time()
    S = {ad: incele(ad) for ad in KAM}; Y = {ad: uc(ad) for ad in KAM}; D = {ad: dogrula(ad) for ad in KAM}; KR = {ad: yasa_karsilastir(ad) for ad in KAM}
    # ---- Cenevre sayıları
    alf = np.radians(np.linspace(-60, 60, 240001)); cw, ce, cj = cen_formul(alf); G = {}
    kk = (1 + LAM**2) / 4 / LAM; al_e = np.arccos(-kk + np.sqrt(kk**2 + 2)); w_max = LAM / (1 - LAM); e_max = abs(cen_formul(al_e)[1]); e_bas = np.tan(np.pi / N)
    G["nth"] = np.linspace(FAZ + .05, FAZ + 119.95, 2399); h = .01; f = lambda t: np.radians(cenevre(t - FAZ)[0]); hr = h * D2R; n = G["nth"]
    G["nw"] = (f(n + h) - f(n - h)) / 2 / hr; G["ne"] = (f(n + h) - 2 * f(n) + f(n - h)) / hr**2; kw, ke, _ = cen_formul((n - FAZ - 60) * D2R)
    G["fw"], G["fe"] = np.abs(G["nw"] - kw).max(), np.abs(G["ne"] - ke).max(); mw, me = cenevre(n - FAZ)[1:]; G["mw"], G["me"] = np.abs(mw - kw).max(), np.abs(me - ke).max()
    top = cenevre(np.array([360.0]) - FAZ)[0][0]
    RH = {"0,4": RCARK + .4, "0,8": RCARK + .8}; AL = np.arange(-60, 300, .75); CL = {}
    for a, Rh in RH.items():
        q = np.array([bosluk(np.radians(x), cark_aci(np.radians(x)), Rh) for x in AL]); CL[a] = (q[:, 0].min(), AL[q[:, 0].argmin()], q[:, 1].min(), AL[q[:, 1].argmin()], q)
    Rh = RH["0,8"]; yari = {a: np.degrees(np.arccos((CG**2 + RK**2 - r * r) / 2 / CG / RK)) for a, r in RH.items()}
    AF = np.r_[np.arange(0, 60, 5), np.arange(60, 76, .5), np.arange(76, 104, 2), 110, 120, 150, 180]
    oy_ = lambda x: [np.degrees(bosluk_acisi(np.radians(x), Rh, y)) for y in (1, -1)]
    OY = np.array([oy_(x) for x in AF])      # sütun: ileri, geri
    i_t = int(OY[:, 1].argmax())             # tepe iki ızgara noktası arasında kalır: aralıkta aranır ve ızgaraya eklenir
    al_t = minimize_scalar(lambda x: -np.degrees(bosluk_acisi(np.radians(x), Rh, -1)), bounds=(AF[i_t - 1], AF[i_t + 1]), method="bounded", options=dict(xatol=1e-4)).x
    i_t = int(np.searchsorted(AF, al_t)); AF = np.insert(AF, i_t, al_t); OY = np.insert(OY, i_t, oy_(al_t), axis=0)
    ag = np.r_[-AF[(AF > 0) & (AF <= 60)][::-1], AF[AF <= 180], 360 - AF[(AF < 180) & (AF >= 60)][::-1]]   # simetri: ileri(-α) = geri(α)
    ile = np.r_[OY[(AF > 0) & (AF <= 60), 1][::-1], OY[:, 0], OY[(AF < 180) & (AF >= 60), 1][::-1]]; ger = np.r_[OY[(AF > 0) & (AF <= 60), 0][::-1], OY[:, 1], OY[(AF < 180) & (AF >= 60), 0][::-1]]
    i_t = int(OY[:, 1].argmax()); assert AF[i_t] == al_t; oy_t, th_t = OY[i_t, 1], AF[i_t] + 60 + FAZ; oy_dur = OY[-1].max(); kenar = np.arccos((CG**2 + RKY**2 - RCARK**2) / 2 / CG / RKY)
    d_oy = brentq(lambda x: np.interp(x, AF, OY[:, 1]) - .1, AF[i_t], 170); d_oy0 = brentq(lambda x: np.interp(x, AF, OY[:, 1]) - .1, 60, AF[i_t])
    th_a, th_b = d_oy0 + 60 + FAZ, d_oy + 60 + FAZ; OYT = lambda th: float(np.interp(th - 60 - FAZ, AF, OY[:, 1]))
    th_yuva = brentq(lambda t: durum(t)["z_robot"][0] - K.p["workpiece_height"] / 2, 110, 149)
    dud = np.hypot(np.sqrt(RCARK**2 - YW**2) - CG * np.cos(np.pi / 6), CG * .5 - YW) - RKY
    # ---- çizimler
    for ad in KAM: kam_grafigi(ad, S[ad])
    profil_grafigi(S); basinc_grafigi(S); cenevre_grafigi(G); giris_grafigi(Rh); oynama_grafigi(ag, ile, ger, (th_t, oy_t))
    # ---- çıkış satırları
    U = {}
    for ad in KAM:
        y, th = Y[ad]; b, br, m = CIK[ad]; U[ad] = [(b, br, y * m)]
        for a2, b2, br2, m2 in EK:
            if a2 == ad: U[ad].append((b2, br2, y * m2))
    # ---- CSV
    al = ["kam", "ad", "kanun", "olaylar_deg", "temel_daire_profil_R_mm", "profil_Rmaks_mm", "makara_cap_mm", "makara_merkez_Rmin_mm", "makara_merkez_Rmaks_mm", "kam_kaldirma_mm", "kol_acisi_deg_veya_strok_mm",
          "yukselme_toplam_deg", "bekleme_toplam_deg", "donus_toplam_deg", "basinc_acisi_maks_deg", "basinc_acisi_teta_deg", "basinc_yukselme_deg", "basinc_donus_deg", "hatve_disbukey_ro_min_mm", "hatve_icbukey_ro_min_mm",
          "profil_disbukey_ro_min_mm", "profil_icbukey_ro_min_mm", "ro_hatve_bolu_makara_yaricap", "ofset_hatasi_maks_mm", "alt_kesme", "cikis", "cikis_birim", "strok", "hiz_maks_1_s", "ivme_maks_1_s2", "jerk_maks_1_s3", "sinif"]
    with open(RAP / "kam_tablosu.csv", "w", newline="", encoding="utf-8") as fo:
        cs = csv.writer(fo); cs.writerow(al)
        for ad in KAM:
            B = S[ad]; o = olay_tablosu(ad); top_ = lambda z: sum(x[1] for x in o if x[2] == z); b, br, y = U[ad][0]; z = lambda v, n=3: "" if not np.isfinite(v) else round(float(v), n)
            cs.writerow([ad, AD[ad], "+".join(dict.fromkeys(YAZ[x[3]] for x in OLAY[ad])), "; ".join(f"{t % 360:.3f}-{(t + w_) % 360:.3f} {q}" for t, w_, q, _, _ in o), z(B["Rb"]), z(B["Rm"]), 2 * RF, z(B["Ra"]), z(B["Rc"]), z(B["Rc"] - B["Ra"]), z(B["kol"][0]),
                         z(top_("yükselme")), z(top_("bekleme")), z(top_("dönüş")), z(B["phimax"]), z(B["th_phi"]), z(B["phi_y"]), z(B["phi_d"]), z(B["rho_d"]), z(B["rho_i"]), z(B["prof_d"]), z(B["prof_i"]), z(B["rho_d"] / RF),
                         f"{B['kesme']:.1e}", "yok" if B["rho_d"] > RF and B["kesme"] < 1e-3 else "VAR", b, br, z(np.ptp(y[0])), z(np.abs(y[1]).max(), 2), z(np.abs(y[2]).max(), 1), z(np.abs(y[3]).max(), 0), "analitik hesap"])
    # ---- rapor
    enb = max(KAM, key=lambda a: S[a]["phimax"]); enr = min(KAM, key=lambda a: S[a]["prof_d"]); cene = U["kavrayici"][0][2][0]; thk = Y["kavrayici"][1]
    acik = (thk > 175.2) & (thk < 327.1); sap = cene[acik]; OF = {a: oteleme_farki(a) for a in ("magazin", "itici")}; MU = (.10, .15, .20)
    rob = U["salinim"][0][2]; R_a = K.RR; ivt = np.radians(np.abs(rob[2]).max()) * R_a / 1000; ivn = np.radians(np.abs(rob[1]).max())**2 * R_a / 1000; ivb = np.hypot(np.radians(rob[2]) * R_a, np.radians(rob[1])**2 * R_a).max() / 1000
    kapali = np.abs(cene[(thk < 151.1) | (thk > 356.2)]).max()
    g1 = tablo(["Kam", "Takipçi", "Temel daire R (profil)", "Profil en büyük R", "Makara Ø", "Makara merkezi R", "Kam kaldırması", "Kol açısı / çubuk yolu"],
        [[AD[a], "öteleme" if a in OTE else "salınımlı, kol 60", tr(S[a]["Rb"], 2), tr(S[a]["Rm"], 2), "24", f"{tr(S[a]['Ra'], 2)} … {tr(S[a]['Rc'], 2)}", tr(S[a]["Rc"] - S[a]["Ra"], 2), tr(S[a]["kol"][0], 3) + (" mm" if a in OTE else "°")] for a in KAM])
    g2 = tablo(["Kam", "Yükselme", "Dönüş", "Bekleme (aralık ve süre açısı)", "Yük. / bek. / dön. toplamı"],
        [[AD[a]] + ["<br>".join(ar(t, b) for t, b, z, _, _ in olay_tablosu(a) if z == q) for q in ("yükselme", "dönüş", "bekleme")]
         + [" / ".join(tr(sum(x[1] for x in olay_tablosu(a) if x[2] == q), 0) + "°" for q in ("yükselme", "bekleme", "dönüş"))] for a in KAM])
    g3 = tablo(["Kam", "φ en büyük", "θ", "φ yükselme", "φ dönüş", "ρ hatve dışbükey", "ρ hatve içbükey", "ρ profil dışbükey", "ρ profil içbükey", "ρ hatve / makara r", "Ofset hatası", "Alt kesme"],
        [[AD[a], tr(B["phimax"], 1) + "°", tr(B["th_phi"], 0) + "°", tr(B["phi_y"], 1) + "°", tr(B["phi_d"], 1) + "°", tr(B["rho_d"]), tr(B["rho_i"]), tr(B["prof_d"]), tr(B["prof_i"]), tr(B["rho_d"] / RF, 2), "< 0,001" if B["kesme"] < 1e-3 else tr(B["kesme"], 3),
          "yok" if B["rho_d"] > RF and B["kesme"] < 1e-3 else "VAR"] for a, B in S.items()])
    NED = dict(kaldirma="50 mm yolu turda dört kez, 52° içinde yapar; basınç açısı kritik kamlardan biri. 3-4-5, sikloidale göre daha düşük tepe ivme ve basınç açısı, modifiye sinüse göre daha düşük jerk verir.",
        salinim="Dönen kütlesi en büyük olan hareket. Modifiye sinüsün hız ve hız x ivme katsayısı üç kanunun en küçüğüdür; atalet torku ve güç tepesi düşer.",
        kavrayici="Kaldırma payı, kaldırma kamıyla aynı kanun ve aynı açıda olmak zorundadır (3-4-5); yoksa çene yükselirken açılır. 8 mm açma ve kapama kısa (24° ve 29°) ve hafiftir, parçaya darbeyi azaltmak için en düşük jerkli sikloidal seçilir.",
        platen="Ağır platform (yaklaşık 2,5 kg, mühendislik tahmini) için tepe ivme sikloidalden düşük, jerk modifiye sinüsten düşük: dengeli seçim.",
        pres="Kuvvet strok sonunda gelir. 3-4-5 uçta hızı ve ivmeyi sıfırlar, tepe ivmesi sikloidalden düşüktür.",
        kaldirici="Parçayı alttan taşır; tepe ivme sikloidalden düşük tutulur, uçlarda ivme sıfırdır.",
        itici="Serbest duran parçayı iter. En düşük jerk (sikloidal) darbeyi azaltır; basınç açısı düşük olduğu için bedeli karşılanır.",
        magazin="Serbest parçayı magazinden iter. En düşük jerk seçilir. İş strokunu yay yapar, kam geri çeker: sıkışmada kuvvet yay kuvvetiyle sınırlı kalır.",
        burc="Hafif burcu iter. En düşük jerk seçilir. İş strokunu yay yapar, kam geri çeker: sıkışmada kuvvet yay kuvvetiyle sınırlı kalır.")
    g4 = tablo(["Kam", "Kanun", "Neden"], [[AD[a], " + ".join(dict.fromkeys(YAZ[x[3]] for x in OLAY[a])), NED[a]] for a in KAM])
    u = np.linspace(0, 1, 200001); kats = {k: [np.abs(x).max() for x in q[1:]] + [np.abs(q[1] * q[2]).max()] for k, q in ((k, f_(u)) for k, f_ in KAN.items())}
    g5 = tablo(["Kanun", "hız Cv", "ivme Ca", "jerk Cj", "hız x ivme"], [[YAZ[k]] + [tr(v[0], 3), tr(v[1], 3), tr(v[2], 1), tr(v[3], 2)] for k, v in kats.items()])
    sec = lambda a, k: len({x[3] for x in OLAY[a]}) == 1 and OLAY[a][0][3] == k
    g6 = tablo(["Kam"] + [f"{YAZ[k]}: φ / ρ profil" for k in ("345", "ms", "sik")], [[AD[a]] + [("**" if sec(a, k) else "") + f"{tr(KR[a][k][0])}° / {tr(KR[a][k][1])}" + ("**" if sec(a, k) else "") for k in ("345", "ms", "sik")] for a in KAM])
    g7 = tablo(["Kam", "Birim", "Kol açısı / çubuk yolu", "Hız (1/s)", "İvme (1/s²)", "Jerk (1/s³)"], [[AD[a], "mm" if a in OTE else "°", tr(S[a]["kol"][0], 2), tr(S[a]["kol"][1], 1), tr(S[a]["kol"][2], 0), tr(S[a]["kol"][3], 0)] for a in KAM])
    g8 = tablo(["Kam", "Çıkış", "Birim", "Strok", "Hız (1/s)", "İvme en küçük … en büyük (1/s²)", "Jerk (1/s³)"],
        [[AD[a], b, br, tr(np.ptp(y[0]), 2), tr(np.abs(y[1]).max(), 1), f"{tr(y[2].min(), 0)} … {tr(y[2].max(), 0)}", tr(np.abs(y[3]).max(), 0)] for a in KAM for b, br, y in U[a]])
    g9 = tablo(["Kam", "Yer değiştirme farkı (mm)", "Hız farkı (tepe %)", "İvme farkı (tepe %)"], [[AD[a], ust(D[a][0]), ust(D[a][1]), ust(D[a][2])] for a in KAM])
    CD = {a: cubuk_denetimi(a, S[a]) for a in ("itici", "magazin")}
    tdeg = lambda x: tr(x, 3)
    g10 = tablo(["Büyüklük", "Değer", "Nasıl"], [
        ["İndeks / bekleme açısı", "120° / 240°", "180° - 360°/6"],
        ["İndeks süresi / bekleme süresi", f"{tdeg(120 / DPS)} s / {tdeg(240 / DPS)} s", "30 dev/dk"],
        ["İndeks aralığı", f"θ = {tr(FAZ, 3)}° … {tr(FAZ + 120, 3)}°", "ortak faz dahil"],
        ["Tur sonu tabla açısı", f"{tr(top, 3)}°", "cenevre()"],
        ["En büyük açısal hız", f"{tr(w_max * W, 4)} rad/s = {tr(w_max * DPS, 1)}°/s (oran {tr(w_max, 3)})", "λ/(1-λ), α = 0"],
        ["En büyük açısal ivme", f"{tr(e_max * W**2, 3)} rad/s² (oran {tr(e_max, 4)})", f"kapalı formül, α = ±{tr(np.degrees(al_e), 2)}°, θ = {tr(60 + FAZ - np.degrees(al_e), 1)}° ve {tr(60 + FAZ + np.degrees(al_e), 1)}°"],
        ["Giriş ve çıkıştaki ivme basamağı", f"{tr(e_bas * W**2, 3)} rad/s² (oran {tr(e_bas, 4)})", "tan(180°/6)"],
        ["İçerideki en büyük açısal jerk", f"{tr(np.abs(cj).max() * W**3, 1)} rad/s³ (oran {tr(np.abs(cj).max(), 2)})", "kapalı formül; giriş ve çıkışta kuramsal olarak sonsuz"],
        ["İstasyonda (R100) en büyük hız / teğetsel ivme", f"{tr(w_max * W * 100, 0)} mm/s / {tr(e_max * W**2 * 100, 0)} mm/s²", "R x ω, R x ε"],
        ["Sayısal türev farkı, hız oranı", ust(G['fw']), "2399 nokta, merkezi fark 0,01°"],
        ["Sayısal türev farkı, ivme oranı", ust(G['fe']), "aynı"],
        ["mek.cenevre() türevleri ile fark", f"{ust(G['mw'])} / {ust(G['me'])}", "hız / ivme oranı"]])
    q8 = CL["0,8"]; q4 = CL["0,4"]
    g11 = tablo(["Büyüklük", "Değer", "Not"], [
        ["Pim yarıçapı / çark R", f"{tr(RPIM, 3)} / {tr(RCARK, 3)} mm", "C sin 30°, C cos 30°"],
        ["Giriş ve çıkışta sürücü açısı", "α = -60° ve +60°", "merkez çizgisinden"],
        ["Girişte pim hızı ile yarık ekseni arası", "0,0°", "sürücü yarıçapı yarığa dik, giriş teğet"],
        ["Pimin yarık boyunca hızı, giriş", f"{tr(RPIM * W, 1)} mm/s", "R x ω, darbe bileşeni yok"],
        ["Pim merkezinin en derin yeri / yarık dibi merkezi", f"{tr(CG - RPIM, 1)} / {tr(DIP, 1)} mm", f"dipte {tr(CG - RPIM - DIP + YW - RM, 2)} mm boşluk"],
        ["Makara-yarık boşluğu, bütün tur, en küçük", f"{tr(q8[0], 3)} mm", f"tek yanda; yarık {tr(2 * YW, 1)}, makara {tr(2 * RM, 0)}"],
        ["Kilit diski yarıçapı / çarktaki yay", f"{tr(RK, 1)} / {tr(RKY, 1)} mm", "radyal boşluk 0,1"],
        ["Kilit hilali yarı açısı (hilal payı 0,4 / 0,8 mm)", f"{tr(yari['0,4'], 2)}° / {tr(yari['0,8'], 2)}°", "60°'nin altında: pim girene kadar kilit yayı merkez çizgisinde"],
        ["Kilit diski-çark boşluğu, bütün tur (hilal payı 0,4 mm)", f"{tr(q4[2], 3)} mm", f"en dar yer α = {tr(q4[3], 0)}°"],
        ["Kilit diski-çark boşluğu, bütün tur (hilal payı 0,8 mm)", f"{tr(q8[2], 3)} mm", f"en dar yer α = {tr(q8[3], 0)}°"],
        ["Aynı boşluk, yalnız tabla dönerken (0,8 mm)", f"{tr(q8[4][np.abs(AL) < 58, 1].min(), 3)} mm", "alt sınır"],
        ["Yarık ile kilit yayı arasında kalan et", f"{tr(dud, 2)} mm", "çark çemberinde"],
        ["Beklemede tablanın serbest oynaması", f"±{tr(oy_dur, 3)}°", f"R100'de ±{tr(np.radians(oy_dur) * 100, 2)} mm; formül 0,1/(C sin {tr(np.degrees(kenar), 1)}°) = {tr(np.degrees(.1 / CG / np.sin(kenar)), 3)}°"],
        ["İndeks ortasında serbest oynama", f"±{tr(OY[0].max(), 3)}°", "makara boşluğundan"],
        ["Pim çıktıktan sonra geri yönde en büyük oynama", f"{tr(oy_t, 2)}° (θ = {tr(th_t, 1)}°)", f"R100'de {tr(np.radians(oy_t) * 100, 2)} mm; kilit yayı merkez çizgisinin tek yanında"],
        ["Oynamanın ±0,10° üstünde olduğu aralık", f"geri yönde θ = {tr(th_a, 0)}° … {tr(th_b, 0)}°, ileri yönde θ = {tr(480 + 2 * FAZ - th_b, 0)}° … {tr(480 + 2 * FAZ - th_a, 0)}°", "giriş ve çıkış simetrik"],
        ["Robot parçayı yuvaya sokarken geri yönde oynama", f"{tr(OYT(th_yuva), 2)}° = {tr(np.radians(OYT(th_yuva)) * 100, 2)} mm", f"θ = {tr(th_yuva, 1)}°, parça altı yuva ağzında (kolon Z = 10 mm)"],
        ["Pres kamı başlarken geri yönde oynama", f"{tr(OYT(140 + FAZ), 2)}° = {tr(np.radians(OYT(140 + FAZ)) * 100, 2)} mm", f"θ = {tr(140 + FAZ, 1)}°"]])
    kc = [[{"magazin": "iş parçası (magazin)", "burc": "burç", "itici": "tahliye edilen parça"}[a], tr(np.abs(U[a][0][2][2]).max() / 9810, 2) + " g"] + [tr(kacma(a, m), 1) for m in MU] for a in ("magazin", "burc", "itici")]
    g12 = tablo(["İtilen parça", "İtici tepe ivmesi (analitik hesap)"] + [f"kurs aşımı, μ = {tr(m, 2)} (mm)" for m in MU], kc)
    ind = [AD[a].lower() for a in KAM if any(t < FAZ + 120 and t + b > FAZ for t, b, _, _ in OLAY[a])]; ilk = min((t, a) for a in KAM for t, b, _, _ in OLAY[a] if t > FAZ + 120); son = max((t + b, a) for a in KAM for t, b, _, _ in OLAY[a])
    dort = lambda a: f"{tr(S[a]['kol'][0], 3)} mm, {tr(S[a]['kol'][1], 1)} mm/s, {tr(S[a]['kol'][2], 0)} mm/s², {tr(S[a]['kol'][3], 0)} mm/s³"
    g13 = tablo(["Bulgu", "Karar", "Sonuç"], [
        ["Tahliye itici ve parça ayırıcı çubuğunda yol, hız, ivme ve jerk, üst kolun derece değeriyle yazılmış (bölüm 2, bölüm 6, CSV)", "DOĞRU, düzeltildi. Üst kol açısı derece, çubuk yolu mm; eski değerler %4,3 ile %4,4 büyüktü.",
         f"İtici: {dort('itici')} (önceki 10,913; 65,5; 617; 11 633). Ayırıcı: {dort('magazin')} (önceki 12,672; 76,0; 717; 13 507). Artık kam kaldırmasıyla aynı."],
        ["Pim çıktıktan sonraki en büyük tabla oynaması 0,5° ızgaradan okunduğu için düşük", "DOĞRU, düzeltildi. Tepe iki ızgara noktası arasında aranıyor, grafik de yenilendi.",
         f"{tr(oy_t, 2)}°, θ = {tr(th_t, 2)}°, R100'de {tr(np.radians(oy_t) * 100, 2)} mm (önceki 0,71°, 124,1°, 1,24 mm). B3 sonucu değişmedi: kilit tek başına YETERSİZ."]])
    M = f"""# KAM RAPORU · opus56-mechanical-automation

> **Not:** Bu rapor ilk tasarım turunda yazıldı. Kam geometrisi ve basınç açıları geçerlidir. Kilit bulgusu (1. bölümdeki YETERSİZ satırı ve B3) mandal eklenmeden önceki durumu anlatır: S1 altına konik yuvaya oturan yaylı mandal sonradan modellendi. Geçerli değerlendirme `GUNCEL_HESAP.md` 7. bölümde, kalan sınır `EKSIKLER.md` E7 maddesindedir.

Durum: analitik hesap. CAD ölçümü yoktur. Bağımsız denetçi önceki sürümde iki hata buldu, ikisi de düzeltildi (son bölüm); düzeltilmiş sürüm yeniden denetlenmedi. Kinematik kaynağı `hesap/kinematik.py`; bu dosyayı `hesap/kam_raporu.py` üretir, elle düzenlenmez.
Etiketler: başlığında **[analitik hesap]** yazan tablodaki bütün sayılar formülden, **[mühendislik tahmini]** yazanlar varsayımdan gelir. Bu raporda **CAD ölçümü** sınıfından sayı yoktur.
Birim mm, derece, saniye. Ana mil 30 dev/dk, 1 tur 2 s, 1° = 5,56 ms.

## 1 · Sonuç [analitik hesap]

- Dokuz kamın hepsinde basınç açısı 30° altında. En büyüğü {AD[enb].lower()} kamında {tr(S[enb]['phimax'])}° (θ = {tr(S[enb]['th_phi'], 0)}°), sınıra {tr(30 - S[enb]['phimax'])}° pay var.
- Hiçbir kamda alt kesme yok. En keskin dışbükey yer {AD[enr].lower()} kamında: hatve ρ {tr(S[enr]['rho_d'])} mm, profil ρ {tr(S[enr]['prof_d'])} mm; makara yarıçapı 12 mm.
- Cenevre: indeks {tr(120 / DPS, 3)} s, bekleme {tr(240 / DPS, 3)} s, en büyük hız {tr(w_max * DPS, 0)}°/s, en büyük ivme {tr(e_max * W**2, 2)} rad/s². Formül ile sayısal türev uyuşuyor.
- YETERSİZ: pim yarıktan çıktıktan sonra (θ = {tr(th_a, 0)}° … {tr(th_b, 0)}°) kilit tablayı yalnız bir yönde tutar; geri yönde {tr(oy_t, 2)}° oynama kalır. Fren ya da mandal gerekir (bölüm 8, B3).\n- Dikkat: magazin ve burç iticisinde itilen parça öne kaçabilir, sabit dayama gerekir (B7, tahmin).

## 2 · Kam geometrisi [analitik hesap]

{g1}

Kam kalınlığı 12 mm ve makara Ø24 tasarım kararıdır. Parça ayırıcı ve burç kamı üst beklemede başlar; temel daireleri bu yüzden 56 değil {tr(S['magazin']['Rb'], 2)} ve {tr(S['burc']['Rb'], 2)} mm çıkar. İşlevsel sakıncası yok, `cam_base_radius` = 56 ile birebir aynı sayı değildir.
En büyük profil yarıçapı {tr(max(b['Rm'] for b in S.values()), 1)} mm; pivot milinin (Ø20) yüzeyine {tr(np.hypot(*Qu) - 10 - max(b['Rm'] for b in S.values()), 1)} mm kalır. Kol göbeği çapı bu hesapta yoktur.

![Profiller](kam_profiller.png)

## 3 · Yükselme, bekleme, dönüş açıları [analitik hesap]

Bütün açılara 0,137° ortak faz dahildir. Yükselme: kam yarıçapı büyür. Dönüş: küçülür. Parça ayırıcı ve burç kamında iş stroku dönüş bölümündedir (yay iter, kam geri çeker).

{g2}

İndeks {tr(FAZ + 120, 3)}° değerinde biter. Bundan sonra başlayan ilk kam hareketi {tr(ilk[0], 3)}° ({AD[ilk[1]].lower()}), turdaki son kam hareketi {tr(son[0], 3)}° değerinde biter ({AD[son[1]].lower()}). İndeks sürerken hareket eden kamlar: {", ".join(ind)}. Açıklık denetimi zamanlama raporunun konusudur.

## 4 · Basınç açısı, eğrilik ve alt kesme [analitik hesap]

{g3}

- ρ değerleri mm. Dışbükeyde profil ρ = hatve ρ - 12, içbükeyde profil ρ = hatve ρ + 12. "yok": o kamda içbükey bölge yok.
- Basınç açısı iki yoldan bulundu: `mek.py` (normal vektörü) ve kapalı formül (kol ve merkez uzaklığından). En büyük fark {ust(max(b['phi_fark'] for b in S.values()))}°.
- Eğrilik burada hatve eğrisinin analitik türevlerinden hesaplandı. `mek.py` sonlu farkla en çok {tr(max(abs(b['rho_mek'] - b['rho_d']) for b in S.values()), 4)} mm farklı verir.
- Alt kesme iki yoldan denetlendi: (1) hatve ρ > 12 mm, (2) 7200 makara konumunun her birinden bütün profile en kısa uzaklık 12 mm kalıyor mu. Kalmıyorsa makara profili keser ve hareket bozulur. En büyük sapma {ust(max(b['kesme'] for b in S.values()))} mm.
- İçbükey bölge yalnız kaldırma ve kavrayıcı kamındadır. Taşlama taşı yarıçapı {tr(min(b['prof_i'] for b in S.values()), 0)} mm'den küçük seçilmelidir.

![Basınç açısı](kam_basinc_acisi.png)

## 5 · Hareket kanunu ve seçilme nedeni [analitik hesap]

{g4}

Boyutsuz tepe katsayıları (strok 1, süre 1):

{g5}

Üç kanun aynı kamda denenirse (kalın: seçilen; kavrayıcı karışık kanun kullanır):

{g6}

Kanun değişimi basınç açısını en çok {tr(max(max(v[0] for v in q.values()) - min(v[0] for v in q.values()) for q in KR.values()), 1)}° oynatır; üçü de 30° altında kalır. Seçimi belirleyen basınç açısı değil, ivme ve jerk dengesidir. Üç kanunda da ivme süreklidir, jerk olay uçlarında sonlu basamak yapar.

## 6 · Yer değiştirme, hız, ivme, jerk [analitik hesap]

Takipçi kolu (salınımlı) ve çubuğu (öteleme), mutlak tepe değerler:

{g7}

Öteleme çubuğunun yolu mm'dir ve `kam()` içindeki makara merkezi yolundan alınır: 55 x strok / üst kol = {tr(S['itici']['kol'][0], 3)} mm (itici) ve {tr(S['magazin']['kol'][0], 3)} mm (ayırıcı). Hız ve ivme tepeleri bu yolun sayısal türevinden en çok %{ust(max(max(f[1:]) for f in CD.values()))} farklıdır.

Makine çıkışları. Hız ve jerk mutlak tepe değerdir:

{g8}

- Salınımda parça merkezi (R {tr(R_a, 1)} mm) için teğetsel ivme en çok {tr(ivt, 2)} m/s², merkezcil ivme en çok {tr(ivn, 2)} m/s². Tepeler aynı anda oluşmaz; yatay bileşke en çok {tr(ivb, 2)} m/s².
- Kavrayıcı çubuğunun mutlak hareketi kaldırma ile açmanın toplamıdır. Tabloda kolona göre bağıl değer vardır.

Denetim: hız ve ivme zincir kuralıyla hesaplandı, `durum()` çıktısının sayısal türeviyle karşılaştırıldı (1200 konum, olay uçları hariç). Pres zinciri Chebyshev açılımıyla türevlendi, açılım hatası {ust(CHEB_HATA)} mm.

{g9}

## 7 · Cenevre [analitik hesap]

{g10}

Pim girişi, çıkışı ve kilit. Yarık, kilit ve hilal ölçüleri `kurulum/a00, a02, a03, a06b` betiklerindeki tasarım değerleridir, modelden ölçülmedi:

{g11}

![Cenevre hareketi](kam_cenevre.png)

![Pim girişi ve çıkışı](kam_cenevre_giris.png)

![Tabla serbest oynaması](kam_cenevre_oynama.png)

## 8 · Bulgular

| No | Bulgu | Sonuç | Sınıf |
|---|---|---|---|
| B1 | Basınç açısı ve alt kesme | UYGUN. En küçük pay {tr(30 - S[enb]['phimax'])}° ve ρ/r = {tr(S[enr]['rho_d'] / RF, 2)}. | analitik hesap |
| B2 | Kilit boşluğu 0,1 mm iken beklemede tabla ±{tr(oy_dur, 3)}° oynayabilir | D6 sınırı ±0,10° içinde, sınırın %{tr(oy_dur / .1 * 100, 0)}'si kullanılmış. Radyal boşluk {tr(np.radians(.1) * CG * np.sin(kenar), 3)} mm'yi geçerse sınır aşılır. Pres ve pilot ucu ±{tr(np.radians(oy_dur) * 100, 2)} mm kaçıklığı pahla karşılamalı. | analitik hesap |
| B3 | Pim çıktıktan sonra kilit tek yönlü tutar: geri yönde {tr(oy_t, 2)}° (R100'de {tr(np.radians(oy_t) * 100, 2)} mm) serbest oynama | ±0,10° ÜSTÜNDE, θ = {tr(th_a, 0)}° … {tr(th_b, 0)}°. Girişten önce simetriği vardır: ileri yönde, θ = {tr(480 + 2 * FAZ - th_b, 0)}° … {tr(480 + 2 * FAZ - th_a, 0)}°. Dış Cenevrenin bilinen davranışı. Kilit tek başına YETERSİZ: tabla miline sürtünmeli fren ya da bilyalı mandal, yarık ağzına ve yuva ağzına pah önerilir. CAD'de tabla eklemle sürüldüğü için bu oynama orada görünmez. | analitik hesap |
| B3a | Kilit hilali payı 0,4 mm olsaydı disk çarka {tr(-q4[2], 2)} mm girerdi | 0,8 mm ile boşluk var (tablo). `kurulum/a03` hâlâ 0,4 yazıyor, düzeltme `a06b` ve `a06c` içinde; baştan kurulumda atlanmamalı. | analitik hesap |
| B4 | Cenevre girişinde ve çıkışında {tr(e_bas * W**2, 2)} rad/s² ivme basamağı | Dış Cenevrenin doğası; giderilmez. Boşluksuz kuramda hız sürekli, giriş teğet, vuruş yok. B2 ve B3'teki boşluklarla küçük bir vuruş beklenir. | analitik hesap |
| B5 | Açık çene, kaldırma sırasında {tr(sap.min(), 3)} … {tr(sap.max(), 3)} mm arasında oynar | İki kol aynı yayı farklı açılarda çizdiği için. ±0,10 mm içinde, çene boşken olur; çene kapalıyken sapma {ust(kapali) if kapali > 1e-9 else '0'} mm. Strok bu yüzden tabloda 5,03 görünür, nominal 5,00. | analitik hesap |
| B6 | Magazin ve tahliye itici: kam doğrusal yolu, `durum()` kol açısını kanuna bağlar | İki tanım arasında en çok {tr(OF['magazin'][0], 3)} ve {tr(OF['itici'][0], 3)} mm, {tr(OF['magazin'][1], 1)} ve {tr(OF['itici'][1], 1)} mm/s fark var. ±0,10 mm içinde. CAD karşılaştırmasında görülebilir, hata sanılmamalı. | analitik hesap |
| B7 | İtilen serbest parça yavaşlamada iticiden ayrılabilir | Aşağıdaki tablo. Sürgüde cep ya da sabit dayama yoksa parça alma noktasını geçer. Tahliyede zararsız, magazin ve burçta dayama GEREKLİ. | mühendislik tahmini |

B7 için kurs aşımı [mühendislik tahmini]. Sürtünme katsayıları katalogdan doğrulanmadı, tipik değer:

{g12}

## 9 · Varsayımlar ve sınırlar

- Ana mil hızı sabit 30 dev/dk; motor kayması ve hız dalgalanması yok.
- Kollar, miller ve kamlar rijit. Mafsal ve rulman boşluğu yalnız Cenevrede, tasarım değeriyle hesaba katıldı.
- Makara kamdan hiç ayrılmaz. Yay kapama kuvveti ve makara-kam Hertz basıncı bu raporda yoktur, ayrı raporun konusudur.
- Öteleme takipçisinde kaçıklık sıfırdır (makara ekseni kam mili hizasında).
- Kanun gerekçeleri (bölüm 5) bu raporda yazıldı; `kinematik.py` yalnız seçimi içerir.
- Depo bilgi kartları kullanılmadı. 30° sınırı REQUEST bölüm 05'ten alındı.
- Kam katılarının CAD'deki yarıçapı ve temas boşluğu burada doğrulanmadı.

## 10 · Kam başına grafikler [analitik hesap]

""" + "\n\n".join(f"### {AD[a]}\n\n![{AD[a]}](kam_{a}.png)" for a in KAM) + """

## 11 · Dosyalar

- `hesap/kam_raporu.py`: bu raporu, grafikleri ve CSV'yi üretir.
- `raporlar/kam_tablosu.csv`: kam başına bir satır, ondalık ayırıcı nokta, UTF-8.

""" + f"""## Bağımsız denetim

"Önceki" sayılar düzeltilmeden önceki rapordan alındı. Yeni sayılar analitik hesaptır.

{g13}

Kam profili, basınç açısı, eğrilik, alt kesme ve makine çıkışları bu düzeltmelerden etkilenmedi.
"""
    (RAP / "KAM_RAPORU.md").write_text(M, encoding="utf-8", newline="\n")
    print(f"süre {time.time() - t_bas:.1f} s"); print(M)
