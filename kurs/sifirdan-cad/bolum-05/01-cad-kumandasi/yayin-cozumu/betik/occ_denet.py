"""Bağımsız denetim (OpenCascade): STEP yeniden açılır, katılar ve tuş/kadran basması sınanır.
Kullanım: python occ_denet.py ozet <a.step> [b.step ...] | tus <Kumanda.step> <0|1|2> | kadran <Kumanda.step>"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
if len(sys.argv) < 3 or sys.argv[1] not in ('ozet', 'tus', 'kadran') or (sys.argv[1] == 'tus' and sys.argv[3:] not in (['0'], ['1'], ['2'])): raise SystemExit(__doc__)
from OCP.STEPControl import STEPControl_Reader
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID, TopAbs_SHELL
from OCP.TopoDS import TopoDS
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRep import BRep_Tool
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.gp import gp_Trsf, gp_Vec, gp_Pnt
def st(c, n): return getattr(c, n+"_s", None) or getattr(c, n)
def oku(f):
    r = STEPControl_Reader(); assert int(r.ReadFile(f).value if hasattr(r.ReadFile(f),'value') else r.ReadFile(f)) == 1; r.TransferRoots(); e = TopExp_Explorer(r.OneShape(), TopAbs_SOLID); o = []
    while e.More(): o.append(st(TopoDS,"Solid")(e.Current())); e.Next()
    return o
def hac(s): p = GProp_GProps(); st(BRepGProp,"VolumeProperties")(s, p); return p.Mass()
def kutu(s): b = Bnd_Box(); st(BRepBndLib,"AddOptimal")(s, b, False, False); q = b.CornerMin(), b.CornerMax(); return [round(v, 3) for p in q for v in (p.X(), p.Y(), p.Z())]
def kapali(s):
    e = TopExp_Explorer(s, TopAbs_SHELL); ok = True
    while e.More(): ok &= st(BRep_Tool,"IsClosed")(e.Current()); e.Next()
    return ok
def ozet(f):
    S = oku(f); B = [kutu(s) for s in S]; kotu = [(i, kapali(s), BRepCheck_Analyzer(s).IsValid(), B[i], round(hac(s), 3)) for i, s in enumerate(S) if not (kapali(s) and BRepCheck_Analyzer(s).IsValid())]
    M = [min(b[i] for b in B) for i in range(3)] + [max(b[i] for b in B) for i in (3, 4, 5)]
    print(f.split('/')[-1], 'katı', len(S), 'zarf', M, 'ölçü', [round(M[i+3]-M[i], 3) for i in range(3)], 'kapalı/geçerli olmayan', kotu); return S, B
def ot(s, z): t = gp_Trsf(); t.SetTranslation(gp_Vec(0, 0, z)); return BRepBuilderAPI_Transform(s, t, True).Shape()
def ort(a, b): return round(hac(BRepAlgoAPI_Common(a, b).Shape()), 5)
def uz(a, b): return round(BRepExtrema_DistShapeShape(a, b).Value(), 3)
if sys.argv[1] == 'ozet': [ozet(f) for f in sys.argv[2:]]
else:
    S = oku(sys.argv[2]); B = [kutu(s) for s in S]
    bul = lambda *q: [s for s, b in zip(S, B) if all(abs(b[i]-v) < .06 for i, v in q)]
    if sys.argv[1] == 'tus':
        i = int(sys.argv[3]); x = -34.05+19.05*i; bas = bul((0, x-9), (3, x+9), (2, 20.2)); assert len(bas) == 1
        mx = [n for n, b in enumerate(B) if x-7.9 < b[0] and b[3] < x+7.9 and b[1] < -4 and 6 < b[2] < 16 and b[4] < -6 and b[5] < 25.5]; assert len(mx) == 7, mx
        rel = {n: [B[n][0]-x, B[n][1]+14, B[n][3]-x, B[n][4]+14] for n in mx}
        yay = [n for n in mx if max(map(abs, rel[n])) < 1.7]; sap = [n for n in mx if abs(rel[n][0]+4.45) < .02 and abs(rel[n][1]+2.85) < .02]
        assert len(yay) == 1 and len(sap) == 2, (yay, sap)
        bas = bas[0]; ev = [n for n in mx if n not in yay+sap]
        dis = [n for n, b in enumerate(B) if n not in yay+sap and S[n] is not bas and b[3] > x-9.5 and b[0] < x+9.5 and b[1] < -4 and b[5] > 14.9]
        buyuk = [n for n in ev if hac(S[n]) > 100]; assert len(buyuk) == 2
        print(f'tuş {i+1} · yay {yay} · sap+kızak {sap} · sabit {dis} · başlık-sap kesişimi', [ort(bas, S[n]) for n in sap], 'mm³')
        ust = [n for n in sap if B[n][5] > 25][0]; alt = [n for n in sap if n != ust][0]
        print('   kızak kanıtı: sap tek başına 4 mm inerse kızakla kesişim', ort(S[ust], S[alt]), '→', ort(ot(S[ust], -4), S[alt]), 'mm³; ikisi birlikte inince sabit gövdeyle', [round(sum(ort(ot(S[m], -h), S[n]) for m in sap for n in buyuk), 4) for h in (0, 4)])
        for h in (0, 1, 2, 3, 4, 4.4):
            c = ot(bas, -h); print('  ', h, 'mm: kesişim', round(sum(ort(c, S[n]) for n in dis), 5), 'en az boşluk', min((uz(c, S[n]), n) for n in dis))
    if sys.argv[1] == 'kadran':
        kad = bul((0, 16), (3, 44), (5, 32))[0]; pec = bul((0, 21.65), (3, 38.35))[0]
        sabit = BRepAlgoAPI_Common(pec, BRepPrimAPI_MakeBox(gp_Pnt(10, -20, 0), 40., 40., 21.5).Shape()).Shape()   # z<21,5: gövde ve dişli boyun, mil dışarıda
        print('kadran-mil durgun kesişim', ort(kad, pec), 'boşluk', uz(kad, pec))
        for h in (0, .5, .8): c = ot(kad, -h); print('  basma', h, 'sabit boyunla kesişim', ort(c, sabit), 'boşluk', uz(c, sabit))
