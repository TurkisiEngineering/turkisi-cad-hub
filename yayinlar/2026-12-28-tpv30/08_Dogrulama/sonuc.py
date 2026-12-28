from pathlib import Path
import csv, math, re
D=Path(__file__).resolve().parent
def load(name):
 with (D/name).open(encoding='utf-8-sig',newline='') as h:
  return list(csv.reader(h,delimiter=';'))[1:]
first=load('Carpisma.csv')
screw={n:float(v) for n,_,v in load('Vida_zarflari.csv')}
rev={}
for line in (D/'Revizyon.md').read_text(encoding='utf8').splitlines():
 if line.startswith('| ') and 'Parça A' not in line:
  a,b,v,dist,*_=map(str.strip,line.strip('|').split('|'))
  rev[(a,b)]=float(v)
assert len(rev)==11 and len(screw)==37
raw=[r for r in first if r[5] and float(r[5])>.001]
with (D/'Carpisma_sonuc.csv').open('w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out,delimiter=';')
 w.writerow(['A','B','Grup 1','Grup 2','Yöntem','Hacim mm³','Değerlendirme'])
 problems=[]; threads=[]
 for a,b,g,h,method,v in first:
  if 'S01' in (a,b):
   v=screw[b if a=='S01' else a];method='Eş eksenli zarf / AF24'
  elif (a,b) in rev:
   v=rev[(a,b)];method='Revize kaynak katıları'
  else:v=float(v)
  if v<=.001:status='Eşik altında'
  elif a=='B01' and b in ['HB1','HB2','HB3','HB4'] and abs(v-math.pi*(6**2-5.1**2)*16)<.001:
   status='M12 diş örtüşmesi';threads.append((a,b))
  else:
   status='Açık bulgu';problems.append((a,b))
  w.writerow([a,b,g,h,method,f'{v:.7f}'.replace('.',','),status])
print(len(first),len(threads),problems)
assert not problems and len(threads)==4
report=(D/'Carpisma.md').read_text(encoding='utf8')
if '## Revizyon sonrası sonuç' in report:
 report='# E11 · Statik montaj incelemesi\n\n'+report.split('## İlk tarama\n\n')[-1]
report=report.replace('47,278','47.278').replace('0.0400 mm','0,0400 mm')
report=re.sub(r'Yalnız \[.*?\] çiftleri uzun helis nedeniyle hacim taramasından ayrılmıştır.', 'Vida içeren 37 çift, [dönme zarfı denetiminde](Vida_zarflari.md) ayrıca sınandı.',report)
report=report.replace('## Çakışma listesi','## İlk taramada eşik üstü ortak hacimler')
report=report.replace('03_CAD içindeki',f'''## Revizyon sonrası sonuç

{len(first)} aday çiftin {len(first)-len(threads)} adedinde, en son kontrol edilen geometrilerde 0,001 mm³ üzerinde örtüşme saptanmadı. Dört bağlantıda M12 diş temsili kaynaklı örtüşme duruyor. Her birinde 16 mm kavrama boyunca Ø12 dış zarf ile Ø10,2 ön delik kesişimi π × (6² − 5,1²) × 16 = 502,1522 mm³. Bu eşleşme dişin varlığını, gerçek kavrama boyunu veya sıcak dayanımı doğrulamaz. Diş ve alın ölçüleri mastar ile kontrol edilmeli.

İlk taramadaki {len(raw)} kaydın 11'i yeniden incelendi. B02 kızak ayağı ve H06 tahliye kabı arasında 4 mm açıklık elde edildi. MP02 ile MP03 yüzeyleri temas ediyor. Dokuz rezistansın güç çıkış zarfları dairesel gövdeye uyarlandı. Bu 11 çiftte güncel kaynak katılarından ortak hacim hesaplandı. [Değişiklik kontrolü](Revizyon.md) ile [nihai çift cetveli](Carpisma_sonuc.csv) birlikte okunmalıdır. Önceki taramaya göre sadece malzeme çıkaran bu değişiklikler ilk taramadaki diğer çiftlerde yeni çakışma oluşturmaz.

Bu çalışma sabit modelin geometrik incelemesidir. Sapmalar, sıcaklık ve hareket kaynaklı risklerle birlikte SolidCraft’a aktarımın geometrik doğruluğu ayrıca doğrulanmalıdır. 455 doğrudan katı karşılaştırması ve 37 vida zarfı karşılaştırması yapıldı. Yeniden üretmek için aynı klasörde carpisma.py, vida_zarf.py, revizyon.py ve sonuc.py sırasını izleyin. Yeni geometriyle ilk tarama sonuçları değişebilir.

## İlk tarama

03_CAD içindeki''')
(D/'Carpisma.md').write_text(report,encoding='utf8')
