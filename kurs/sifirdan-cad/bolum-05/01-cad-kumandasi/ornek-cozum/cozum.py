"""FreeCAD 26.3 • Örnek çözüm. Tüm ölçüler mm."""
import FreeCAD as A, Part, MeshPart, Import
from pathlib import Path
import json, math
from itertools import combinations

K=Path(__file__).resolve().parent
V=A.Vector
X=(-34.05,-15,4.05)
VIDA=[(-45,21),(-45,-3),(45,21),(45,-21)]
def kutu(x,y,z,a,b,h,r=0):
    p=Part.makeBox(a,b,h,V(x-a/2,y-b/2,z))
    return p.makeFillet(r,[e for e in p.Edges if e.BoundBox.ZLength>h-.001]) if r else p
def sil(x,y,z,r,h):
    return Part.makeCylinder(r,h,V(x,y,z))
def pah(p,z,d):
    return p.makeChamfer(d,[e for e in p.Edges if abs(e.BoundBox.ZMin-z)<.001 and abs(e.BoundBox.ZMax-z)<.001])
def alt():
    p=pah(kutu(0,0,0,100,58,13.5,8),0,1.2).cut(kutu(0,0,2,96,54,14,6))
    p=p.cut(kutu(-15,28,4.165,14,8,8))
    for x in (-23.52,-6.48):
        p=p.fuse(kutu(x,15,2,.74,15,3))
        p=p.fuse(kutu(x+(-1.05 if x<-15 else 1.05),15,2,1,15,5.3))
    for x in (19.84,40.16):
        for y in (-9.16,11.16):
            p=p.fuse(sil(x,y,2,2.05,4.43)).cut(sil(x,y,2.2,1.05,5))
    for x,y in VIDA:
        p=p.fuse(sil(x,y,2,2.55,11.5)).cut(sil(x,y,4,.88,11))
    return p.removeSplitter()
def ust():
    p=pah(kutu(0,0,13.5,100,58,1.5,8),15,.42)
    for x in X:
        p=p.cut(kutu(x,-14,13,14.45,14.45,3,.25))
    for x,y in VIDA:
        p=p.cut(sil(x,y,13,1.17,3)).cut(Part.makeCone(1.17,2.25,1.08,V(x,y,13.92)))
    p=p.cut(sil(30,1,13,9.05,3))
    # Kör freze izleri üst yüzde parmak yönünü işaretler.
    for i in range(5):
        x=-36+i*2.9
        t=kutu(x,13,14.6,1.45,10+i*1.75,1,.67)
        t.rotate(V(x,13,0),V(0,0,1),-24)
        p=p.cut(t)
    return p
def tus(x,n):
    p=pah(kutu(x,-14,21.95,17.45,17.45,8.65,2.45),30.6,1.6)
    p=p.cut(kutu(x,-14,21.0,15.98,15.98,5.7,1.55))
    p=p.fuse(sil(x,-14,22.14,2.72,4.66))
    for a,b in [(4.36,1.54),(1.44,4.36)]:
        p=p.cut(kutu(x,-14,22,a,b,3.65))
    if n==0:
        p=p.cut(sil(x,-14,30,3.3,1).cut(sil(x,-14,29.95,2,1.2)))
    elif n==1:
        for u in (-2,2):
            g=kutu(x+u,-14,30,1.45,7.5,1,.66)
            g.rotate(V(x,-14,0),V(0,0,1),-25)
            p=p.cut(g)
    else:
        p=p.cut(kutu(x,-14,30,7,7,1,1.1).cut(kutu(x,-14,29.9,4.5,4.5,1.4,.4)))
    return p.removeSplitter()
def kadran():
    p=pah(sil(30,1,16,12.6,16),32,1.1)
    p=p.cut(sil(30,1,15,4.6,7.99))
    yuva=sil(30,1,22.7,3.15,7.05)
    duz=kutu(36.65,1,22.6,10,12,8)
    duz.rotate(V(30,1,0),V(0,0,1),-45)
    p=p.cut(yuva.cut(duz))
    for i in range(32):
        a=i*math.pi/16
        p=p.cut(sil(30+12.9*math.cos(a),1+12.9*math.sin(a),15,.76,18))
    p=p.cut(kutu(30,9,31.35,1.4,5.3,1,.68))
    return p


def yaz(parcalar,dosya):
    doc=A.newDocument("Kumanda")
    nesneler=[]
    for ad,p in parcalar.items():
        ob=doc.addObject("Part::Feature",ad)
        ob.Label=ad
        ob.Shape=p
        nesneler.append(ob)
    doc.recompute()
    Import.export(nesneler,str(K/dosya))
    A.closeDocument(doc.Name)


def test(parcalar,ref):
    rapor={}
    for ad,p in parcalar.items():
        if not p.isValid() or len(p.Solids)!=1:
            raise ValueError(ad)
    for (a,p),(b,t) in combinations(parcalar.items(),2):
        rapor[a+" / "+b]=round(p.common(t).Volume,6) if p.BoundBox.intersect(t.BoundBox) else 0
    # Sınır kutusuyla hızlı eleme, adaylarda tam BREP kesişimi.
    for ad,p in parcalar.items():
        v=0
        for t in ref.Solids:
            if not p.BoundBox.intersect(t.BoundBox):
                continue
            v+=abs(p.common(t).Volume)
        rapor[ad+" / elektronik"]=round(v,6)
        print(ad,round(v,6),flush=True)
    return rapor


if __name__=="__main__":
    parcalar={"Alt":alt(),"Plaka":ust(),"Kadran":kadran()}
    for i,x in enumerate(X):
        parcalar["Tus"+str(i+1)]=tus(x,i)
    for ad,p in parcalar.items():
        print(ad,p.isValid(),len(p.Solids),flush=True)
        MeshPart.meshFromShape(Shape=p,LinearDeflection=.025,AngularDeflection=.14,Relative=False).write(str(K/(ad+".stl")))
    yaz(parcalar,"govde.step")
    print("Govde tamam",flush=True)
    ref=Part.read(str(K.parent/"referans.step"))
    print("Referans",len(ref.Solids),flush=True)
    yaz({**parcalar,"Bilesenler":ref},"kumanda.step")
    sonuc=Part.read(str(K/"kumanda.step"))
    b=sonuc.optimalBoundingBox()
    olcu=[round(v,4) for v in (b.XLength,b.YLength,b.ZLength)]
    veri={"gecerli":sonuc.isValid(),"katilar":len(sonuc.Solids),"boyut_mm":olcu}
    print(veri,flush=True)
    (K/"olcu.json").write_text(json.dumps(veri,indent=2),encoding="utf8")
    parcalar_okunan=dict(zip(parcalar,sonuc.childShapes()[:6]))
    veri["ortak_hacimler_mm3"]=test(parcalar_okunan,sonuc.childShapes()[6])
    (K/"kontrol.json").write_text(json.dumps(veri,indent=2),encoding="utf8")
