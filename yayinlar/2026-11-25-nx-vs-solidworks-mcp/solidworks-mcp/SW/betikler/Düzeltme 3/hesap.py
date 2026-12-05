# -*- coding: utf-8 -*-
"""Düzeltme turu 3: plunger köşelerinde basılma (kesin rijit dönme) ve yeni dur değerleri. python -I hesap.py"""
import math, sys
sys.stdout.reconfigure(encoding="utf-8")
PL_UST = 13.445; GOV_UST = 12.445; STROK = 0.9; PB = 0.2

def rot(px, py, th, x, y):
    c, s = math.cos(th), math.sin(th)
    return px + (x - px) * c - (y - py) * s, py + (x - px) * s + (y - py) * c

def basilma_duz(px, py, th, yt, xc):
    """Dönen düz temas çizgisi (dinlenmede y = yt) sabit çerçevede x = xc'de: plunger üstünden iniş."""
    # nokta (u, yt-py) döner; döndükten sonra x = xc olan u
    c, s = math.cos(th), math.sin(th); yr = yt - py
    u = (xc - px + yr * s) / c
    y = py + u * s + yr * c
    return PL_UST - y

def dur_aci(px, py, xk, yk, hedef=GOV_UST):
    """Köşe (xk,yk) py çevresinde negatif dönerek y = hedef'e iner: açı (negatif)."""
    lo, hi = 0.0, -0.5
    for _ in range(80):
        m = (lo + hi) / 2
        if rot(px, py, m, xk, yk)[1] > hedef: lo = m
        else: hi = m
    return (lo + hi) / 2

def T_yaklasik(E, yn, Lc):
    return (E - yn * (E / Lc) ** 2 / 2) / Lc

print("=== mevcut (tasarım dosyaları) ===")
# yan tuş: pim (-26,14), nub ucu 13.645, durdurucu dış alt köşesi (-20.5, 13.0946)
th = dur_aci(-26, 14, -20.5, 14.145 - 1.050394)
print("yan tuş dur θ %.6f; köşelerde basılma x -18.98: %.4f, x -17.78: %.4f" % (th, basilma_duz(-26, 14, th, 13.645, -18.98), basilma_duz(-26, 14, th, 13.645, -17.78)))
# tekerlek: merkez (-8.49, 14.445), uç altı 13.645, bilezik dış alt köşesi (13.5, 14.445-1.0)
th = dur_aci(-8.49, 14.445, 13.5, 14.445 - 1.0)
print("tekerlek dur θ %.6f; köşelerde basılma x 9.98: %.4f, x 12.88: %.4f" % (th, basilma_duz(-8.49, 14.445, th, 13.645, 9.98), basilma_duz(-8.49, 14.445, th, 13.645, 12.88)))

def ana_tus():
    # menteşe (y 33, z 18), X çevresinde; düzlem (z,y) olarak: nub alt yüzü y 13.645; dur θ ölçülen
    th = -0.022631816864013669
    # Don(1,0,0): y' = py + (y-py)c - (z-pz)s ; z' = pz + (y-py)s + (z-pz)c
    py, pz = 33.0, 18.0; c, s = math.cos(th), math.sin(th); yr = 13.645 - py
    out = []
    for zc in (-22.663, -21.463):
        w = (zc - pz - yr * s) / c
        y = py + yr * c - w * s
        out.append((zc, PL_UST - y))
    return th, out
th, o = ana_tus()
print("ana tuş dur θ %.6f; köşelerde basılma %s" % (th, ", ".join("z %.3f: %.4f" % a for a in o)))

print("\n=== yeni ===")
for ad, px, py, yn, Lmax, Lmin, ub, kenar in (("Yan Tuş", -26.0, 14.0, 14 - 13.645, 8.22, 7.02, 5.5, 0.044),
                                              ("Tekerlek", -8.49, 14.445, 14.445 - 13.645, 21.37, 18.47, 21.99, 0.04)):
    E = STROK + kenar
    T = T_yaklasik(E, yn, Lmax)
    # kesin: Lmax tan + yn (sec-1) = E
    lo, hi = 0.0, 0.3
    for _ in range(80):
        m = (lo + hi) / 2
        if Lmax * m + yn * (math.sqrt(1 + m * m) - 1) < E: lo = m
        else: hi = m
    Tk = (lo + hi) / 2
    h = py - GOV_UST
    yalt = py + ub * T - h * math.sqrt(1 + T * T)     # durdurucu/bilezik alt y (dinlenme)
    th = dur_aci(px, py, px + ub, yalt)
    bmax = basilma_duz(px, py, th, py - yn, px + Lmax); bmin = basilma_duz(px, py, th, py - yn, px + Lmin)
    print("%s: KenarEk %.3f, E %.3f, T yakl. %.8f, kesin %.8f (fark %.2e); dur alt y %.6f; dur θ %.6f; basılma max %.4f min %.4f" % (ad, kenar, E, T, Tk, T - Tk, yalt, th, bmax, bmin))
    if ad == "Yan Tuş":
        print("   DurYukseklik = 14.145 - %.6f = %.6f (önce 1.050394)" % (yalt, 14.145 - yalt))
        # Strok 1.0 testi
        E2 = 1.0 + kenar; T2 = T_yaklasik(E2, yn, Lmax); y2 = py + ub * T2 - h * math.sqrt(1 + T2 * T2)
        print("   Strok 1.0: DurYukseklik %.6f" % (14.145 - y2))
    else:
        print("   DurBilezikCap = 2*(14.445 - %.6f) = %.6f (önce 2.0)" % (yalt, 2 * (py - yalt)))
        E2 = 1.0 + kenar; T2 = T_yaklasik(E2, yn, Lmax); y2 = py + ub * T2 - h * math.sqrt(1 + T2 * T2)
        print("   Strok 1.0: DurBilezikCap %.6f" % (2 * (py - y2)))
