"""Yeniden açılmış STEP dosyasında montaj doğrulaması, hareket zarfı ve fiş örneği."""
import FreeCAD as A, Part
from cozum import K, V, kutu, sil, test
import json

model=Part.read(str(K/"kumanda.step"))
alt,plaka,kadran,t1,t2,t3,elektronik=model.childShapes()
parcalar=dict(zip(["Alt","Plaka","Kadran","Tus1","Tus2","Tus3"],model.childShapes()[:6]))
rapor={"katilar":len(model.Solids),"kapali":all(x.isClosed() for x in model.Solids),
       "gecerli":model.isValid()}
b=model.optimalBoundingBox()
rapor["boyut_mm"]=[round(v,4) for v in (b.XLength,b.YLength,b.ZLength)]
assert rapor["boyut_mm"]==[100,58,32] and rapor["katilar"]==145
assert rapor["kapali"] and rapor["gecerli"]
rapor["ortak_hacimler_mm3"]=test(parcalar,elektronik)
rapor["fis_12x6_yolu_mm3"]=round(kutu(-15,34,5.165,12,15,6).common(alt).Volume,7)
# Tam silindir tüm açılardaki kadranı kapsar. İçte dönen mil bu karşılaştırmaya girmez.
zarf=sil(30,1,16,12.6,16)
rapor["kadran_360_kasa_ve_tuslar_mm3"]=round(sum(zarf.common(p).Volume for p in (alt,plaka,t1,t2,t3)),7)
rapor["tek_tus_dikey_sinama_mm3"]={}
# Aynı üç MX aynı gövdeyi kullanır. Hareket eden artı gövdeyi ayrı tut.
for mm in (1,2,3,4):
    t=t1.copy()
    t.translate(V(0,0,-mm))
    sabit=[plaka,alt,t2,elektronik.Solids[118],elektronik.Solids[119]]
    hacim=sum(abs(t.common(p).Volume) for p in sabit if p.BoundBox.intersect(t.BoundBox))
    rapor["tek_tus_dikey_sinama_mm3"][str(mm)]=round(hacim,6)
    print("Tuş",mm,hacim,flush=True)
(K/"kontrol.json").write_text(json.dumps(rapor,indent=2),encoding="utf-8")
print("Doğrulama tamam",flush=True)
