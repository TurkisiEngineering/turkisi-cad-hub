"""Supplementary swept-envelope check for S01 using conservative axial cylinders."""
from carpisma import *
def cyl(x,d,L):return cq.Solid.makeCylinder(d/2,L,(x,0,0),(1,0,0))
def report():
 screw=[next(x for x in pair if x!='S01') for pair in pairs if 'S01' in pair]
 envelope=cyl(-100,29.92,950)
 tail=cq.Workplane('YZ',origin=(-100,0,0)).polygon(6,24/math.cos(math.pi/6)).extrude(55).val().fuse(cyl(-45,29.90,45))
 tested=[]
 for n in screw:
  common=shape(n).intersect(tail if n=='D16' else envelope)
  vol=sum(abs(t.Volume()) for t in common.Solids())
  print(n,vol,flush=True)
  tested.append((n,vol))
 with (V/'Vida_zarflari.csv').open('w',encoding='utf-8-sig',newline='') as out:
  w=csv.writer(out,delimiter=';')
  w.writerow(['Parça','Vida temsili','Ortak hacim mm³'])
  for n,v in tested:w.writerow([n,'AF24 + Ø29,90' if n=='D16' else 'Ø29,92',f'{v:.8f}'])
 issues=[f'{n} {v:.6f} mm³' for n,v in tested if v>.001]
 (V/'Vida_zarflari.md').write_text(f"""# S01 · Dönme zarfı denetimi

E11 incelemesinde vidanın sınır kutusuyla aday olan {len(tested)} çifti ayrıca kontrol eden [hesap](vida_zarf.py) ve [sonuç tablosu](Vida_zarflari.csv). Hatve kanalı dahil tüm eş eksenli mil, X=−100…850 boyunca Ø29,920 tam silindir içinde kalır. Kanatlar bu silindirden çıkarma yoluyla üretilir. AF24 altıgenin köşegen çapı 27,713 mm'dir. Montaj konumunda tüm açılara karşı korunumlu bu zarfın diğer parçalarla kesişim hacmi sınanır. Sadece birlikte dönen D16 soketi için sabit bağıl fazda AF24 × 55 ve Ø29,90 × 45 kuyruk kullanılır. Nominal tasarım boyutları ve STEP karşı parçaları üzerinde 0,001 mm³ eşiği ile yapılan incelemedir.

Eşiği aşan {len(issues)} çift. {' / '.join(issues)}

Zarf, eğilmeyen bir mil ve kusursuz ortak eksen varsayar. Dinamik kararlılık, sıcak boşluk ve aşınma için yeterli kanıt oluşturmaz. Mantarlaşmış veya hasarlı uç, tolerans sınırı dışı eğrilik ve sıcakta sökme halleri ayrıca incelenmelidir.
""",encoding='utf8')
if __name__=='__main__':report()
