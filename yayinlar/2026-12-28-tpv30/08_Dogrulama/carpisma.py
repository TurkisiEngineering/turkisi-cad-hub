"""E11 independent review. Running from D:/TPV30 with .venv Python."""
from pathlib import Path
import json, csv, math, itertools, time
P=Path(__file__).resolve().parents[1]
C=P/'03_CAD'
V=P/'08_Dogrulama'
f=C/'manifest.json'
modules='frame drive controls feed barrel head vidab'.split()
rows=json.loads(f.read_text(encoding='utf8')) if f.exists() else sum([json.loads((C/(m+'.json')).read_text(encoding='utf8')) for m in modules],[])
S={r['id']:r for r in rows}
step=P/'04_STEP'/'Parca'
assert len(S)==len(rows)
def overlap(a,b):
 u,v=S[a]['bbox'],S[b]['bbox']
 return [min(u[k+3],v[k+3])-max(u[k],v[k]) for k in range(3)]
def same(a,b):
 return S[a]['group']==S[b]['group']
pairs=[(a,b) for a,b in itertools.combinations(S,2) if min(overlap(a,b))>1e-4]
pairs.sort(key=lambda x:(same(*x),math.prod(overlap(*x))))
print(len(rows),'items',len(pairs),'pairs',sum(not same(*x) for x in pairs),'cross-group',flush=True)
print('Helix pairs',[x for x in pairs if 'S01' in x],flush=True)
import cadquery as cq
from functools import lru_cache
from OCP.BRepAdaptor import BRepAdaptor_Surface
@lru_cache(None)
def shape(a):
 r=cq.importers.importStep(str(step/(a+'.step')))
 return cq.Compound.makeCompound(r.vals()) if len(r.vals())>1 else r.val()
def cylinder_radii(a):
 radii=[]
 for face in shape(a).Faces():
  if face.geomType()!='CYLINDER':continue
  c=BRepAdaptor_Surface(face.wrapped).Cylinder()
  if abs(c.Axis().Direction().X())>.9999999 and math.hypot(c.Location().Y(),c.Location().Z())<.0001:
   radii.append(round(c.Radius(),6))
 return sorted(set(radii))
def run():
 hits=[]; errors=[]; inspected=[]; skip=[]; mc=0
 with (V/'Carpisma.csv').open('w',encoding='utf-8-sig',newline='') as out:
  w=csv.writer(out,delimiter=';')
  w.writerow(['Parça 1','Parça 2','Grup 1','Grup 2','Yöntem','Kesişim mm³'])
  for i,(a,b) in enumerate(pairs):
   if 'S01' in (a,b):
    skip.append((a,b))
    w.writerow([a,b,S[a]['group'],S[b]['group'],'Vida arayüz kontrolüne ayrıldı',''])
    continue
   try:
    v=sum(abs(s.Volume()) for s in shape(a).intersect(shape(b)).Solids())
    inspected.append((a,b))
    if not same(a,b): mc+=1
    if v>.001:
     print('HIT',a,b,round(v,4),flush=True);hits.append((a,b,v))
    w.writerow([a,b,S[a]['group'],S[b]['group'],'OCCT Ortak katı',f'{v:.7f}'])
   except Exception as exc:
    errors.append((a,b));print('ERROR',a,b,repr(exc),flush=True)
    w.writerow([a,b,S[a]['group'],S[b]['group'],'Hata',''])
   if i%40==0:
    out.flush();print(i,len(pairs),flush=True)
 print('radii',flush=True)
 s,b=cylinder_radii('S01'),cylinder_radii('B01')
 print(s,b,flush=True)
 text=f'''# E11 · Statik montaj incelemesi

03_CAD içindeki konumlandırılmış kayıtlar ve 04_STEP/Parca altındaki katılar kullanıldı. Birimler mm. Çizim konumunda ve nominal oda sıcaklığı ölçülerinde hesaplanmıştır.

* {len(rows)} parça ve {math.comb(len(rows),2):,} olası ikili. Her eksende 0,0001 mm üzerinde ortak sınırlayıcı kutusu olan {len(pairs)} aday bulundu.
* CadQuery ve OCCT ile {len(inspected)} çiftte ortak katı hacmi hesaplandı. Bunların {mc} adedi farklı CAD grupları arasındadır. {len(errors)} işlem hatası. {len(hits)} sonuç 0,001 mm³ rapor eşiğini aştı. Eşik yalnız hesap gürültüsü filtresidir.
* [Aday çiftler](Carpisma.csv) ve [denetim betiği](carpisma.py) bağımsız kontrolü tekrarlar. Temas eden yüzeyler hacim çakışması sayılmaz. Montaj sırası, kablolar, toleranslar, basınç, sıcaklık ve kesintisiz hareket bu taramada sınanmadı.

## Vida arayüzü

Yalnız {(str(skip))} çiftleri uzun helis nedeniyle hacim taramasından ayrılmıştır. Eksenle eş merkezli STEP silindir yarıçapları S01 için {s}, B01 için {b}. Ölçülen yarıçap farkı {min(b)-max(s):.4f} mm. Kovan Ø30,000…30,010 ve tepe Ø29,920 ±0,005 için minimum soğuk radyal açıklık 0,0375 mm, en büyük 0,0475 mm. Bu değerden eş eksenlilik hatası, geometrik sapma, yatak salınımı, dönme sırasında eğilme ve farklı genleşme etkileri düşülmelidir. +40 K vida sıcaklık farkı 12,7 µm/(m·K) ile yaklaşık 0,0076 mm kaybettirir. Boşluk, temas olmayacağını kanıtlamaz.

D16 altıgen yuvanın AF24,05, S01 kuyruğunun AF24 ve her iki parçada başlangıcın X−100 olması nominal olarak yanlarda 0,025 mm ve dipte sıfır mesafe verir. Uçta X−45'te vida omzu ve mil yüzü de çakışan düzlemlerdir. İki eş zamanlı eksenel dayanak öngörülmemeli. Tolerans zincirine göre biri serbest bırakılmalı, öncelikli dayanak için yüzey basıncı ve ön yük doğrulanmalıdır. Bu kıyas modellerin üretim betiklerine dayanır. 

## Çakışma listesi

'''
 if hits:
  text+='| A | B | Ortak katı mm³ | Parçalar |\n|---|---|---:|---|\n'
  for a,b,v in sorted(hits,key=lambda x:-x[2]):
   text+=f"| {a} | {b} | {v:.4f} | {S[a]['name']} ve {S[b]['name']} |\n"
 else:text+='Hacim taramasında eşik üzerinde ortak katı bulunmadı.\n'
 if errors:text+=f'\nHesaplanamayan adaylar {errors}\n'
 (V/'Carpisma.md').write_text(text,encoding='utf8')
 print('DONE',len(hits),len(errors),flush=True)
if __name__=='__main__':run()
