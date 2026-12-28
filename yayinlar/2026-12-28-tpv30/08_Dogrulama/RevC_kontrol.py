"""Rev C · kuru hava ve tek fan geometrilerinin statik hacim kontrolü."""
from pathlib import Path
import sys,json,csv,hashlib,itertools
out=Path(__file__).resolve().parent
P=out.parent
C=P/'03_CAD'
sys.path.insert(0,str(C))
from lib import *
import revc
def stamp(n):return hashlib.sha256((C/(n+'.py')).read_bytes()).hexdigest()[:12]
R=[]
G={}
def newpiece(n):return n.startswith(('Y','V')) or n.startswith(('Z1_','Z2_','Z3_')) and n.endswith(('Air','Fan','Hub'))
def gather():
 for a in items:
  n=a['id']; s=a['shape'];b=s.BoundingBox()
  G[n]=dict(s=s,b=[b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax])
def raw(n):
 if 's' not in G[n]:
  G[n]['s']=cq.importers.importStep(str(P/'04_STEP'/'Parca'/(n+'.step'))).val()
 return G[n]['s']
def pair(a,b):
 u=G[a]['b'];v=G[b]['b']
 return min(min(u[k+3],v[k+3])-max(u[k],v[k]) for k in range(3))
def audit(a,b):
 d=pair(a,b)
 if d<=1.e-5:return
 s,t=raw(a),raw(b)
 q=s.intersect(t)
 w=sum(abs(z.Volume()) for z in q.Solids())
 R.append((a,b,round(d,7),round(w,7)))
 if w>1.e-4:print('HIT',a,b,w,flush=True)
gather()
used=set()
for a,b in itertools.combinations(G,2):
 audit(a,b);used.add(tuple(sorted((a,b))))
print('RevC local',len(R),flush=True)
import barrel,feed,frame
gather()
for mod in ['drive','controls','head','vidab']:
 for v in json.loads((C/(mod+'.json')).read_text(encoding='utf-8')):
  G[v['id']]=dict(b=v['bbox'])
N=[n for n in G if newpiece(n)]
bad=[n for n in N if not raw(n).isValid()]
print('items',len(G),'new',len(N),'invalid',bad,flush=True)
count=0
for a,b in itertools.combinations(G,2):
 if not(newpiece(a) or newpiece(b)):continue
 count+=1
 if tuple(sorted((a,b))) in used:continue
 audit(a,b)
print('Ana adaylar',len(R),flush=True)
def clearance(a,b):return raw(a).distance(raw(b))
checks=[('Y13','Y9'),('Y13','Y8'),('Y5','MP70'),('V2','MP94'),('V3','G3'),('V4','V3'),('V3','MP94')]
for i in (1,2,3):
 checks.extend([(f'Z{i}_Hub',f'Z{i}_Air'),(f'Z{i}_Hub','V1'),(f'Z{i}_Fan','V1')])
dist=[(a,b,clearance(a,b)) for a,b in checks]
with (out/'RevC_ciftler.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['Parça A','Parça B','En küçük sınır kutusu örtüşmesi mm','Kesişim mm³']);w.writerows(R)
hits=[row for row in R if row[-1]>1.e-4]
msg='\n'.join(f'- {a} / {b} ortak hacim {w:.4f} mm³' for a,b,d,w in hits) or 'Eşik üzerinde ortak katı hacmi bulunmadı.'
lines='\n'.join(f'| {a} | {b} | {d:.3f} |' for a,b,d in dist)
ref=' · '.join(n+' '+stamp(n) for n in ['revc','barrel','feed','frame'])
(out/'RevC_Kontrol.md').write_text(f"""# Rev C · Kurutma ve ortak fan yerleşimi

## Sonuç

Montajdaki {len(G)} kaydın {len(N)} tanesi bu revizyona özgüdür. Bunlar Y1–18, V1–7 ve üç zonun klape, aktüatör ve kanal grubudur. Hedef kayıtların {len(N)-len(bad)} adedi Open CASCADE geçerlilik sınamasını geçti. Her yeni parça, diğer yeni ve mevcut parçalarla tarandı. Toplam {count} çiftin {count-len(R)} tanesinde ortak hacim olasılığı, eksenlere paralel sınır kutularının bir eksende 0,00001 mm veya daha az örtüşmesiyle elendi. Kalan {len(R)} çift için ortak katı hacmi hesaplandı. 0,0001 mm³ üzerindeki çift sayısı {len(hits)}.

{msg}

## Seçili en yakın yüzeyler

| Birinci parça | İkinci parça | En kısa mesafe mm |
|---|---|---:|
{lines}

Sıfır mesafe ortak yüzey veya çizgi temasını da gösterebilir. Vida ve fan dönme dinamiki, imalat sapmaları, titreşim, termal eğilme, kurutucunun yük taşıması, sıvı ve hava hatları, montaj takımı erişimi, akış ve ısı atımı bu statik incelemeye dahil değildir. Fanın gerçek çalışma noktasını basınç ve debi ölçümüyle, klapelerin tam strok hareketini fiziksel olarak doğrulayın. Kanat ve klape tahrik bağlantıları tedarikçi zarfıdır. Kontrol, modellenen dış hacimlerle sınırlıdır.

## Fan çıkışı ve çark boşluğu

V3 net çıkış aralığı Y132…187, V2 net ağzı ile aynı 104×55 mm kesittedir. İç dönüş bölgesinde Y187…243 ve Z−105…−101 düzeyinde 4 mm taban vardır. V4 çarkının tüm dönüş boyunca en alt seviyesi Z=18−95=−77 mm’dir. İlave taban çarka dikeyde en az 24 mm uzaktır. Çarkın 95 mm süpürme yarıçapı 108 mm iç gövdede nominal 13 mm radyal pay bırakır. Minimum 2 mm arka yüz açıklığı için yatak boşluğu, titreşim ve montaj sapması kontrolü gerekir.

## Yeniden çalıştırma

Proje kökünden `.venv/Scripts/python.exe 08_Dogrulama/RevC_kontrol.py` çalıştırılır. Y, V, Z, boğaz, şasi ve siperler doğrudan kaynak betiklerinden üretilir. Diğer modüllerde CAD kayıtlarından sınır kutuları alınır, pozitif adayların kesin hesaplarında ayrı STEP dosyaları okunur. [Aday çiftler](RevC_ciftler.csv) ve kaynak SHA-256 önekleri aşağıdaki çalıştırmayı tanımlar.

{ref}
""".replace('dönme dinamiki','dönme dinamiği'),encoding='utf-8')
print('Bitti',hits,dist,flush=True)
