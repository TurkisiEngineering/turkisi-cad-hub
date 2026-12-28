"""Rev C. EUR. python maliyet.py. Kayıt eşleştirmesi ve senaryo hesabı."""
from pathlib import Path
import json,csv,re
from collections import defaultdict
P=Path(__file__).resolve().parent
C=P.parent/'03_CAD'
mods='frame drive controls feed barrel head vidab revc'.split()
parts=sum((json.loads((C/(m+'.json')).read_text(encoding='utf8')) for m in mods),[])
ids={p['id'] for p in parts}
assert len(parts)==len(ids)==324
assert not ids.intersection(f'F{n}' for n in range(26,35))
assert all(f'{code}{n}' in ids for code,last in [('Y',18),('V',7)] for n in range(1,last+1))
# bölüm / açıklama / miktar / birim / birim EUR / 10'lu seride birim katsayısı / CAD / fiyat türü
rows=[]
def a(d,n,q,p,c,r='',u='tk',s='Varsayım'):
    rows.append((d,n,q,u,p,c,r,s))
a('Sıcak grup','Vida Ø30 L840 AF24, 1.8550 ıslah, helis CNC, nitrür, taşlama ve ölçüm',1,2250,.76,'S01')
a('Sıcak grup','Flanşlı kovan, derin delme, honlama, nitrür ve mastar',1,1820,.78,'B01')
a('Sıcak grup','Kayar destek',1,155,.75,'B02')
a('Sıcak grup','Kafa, elek taşıyıcı ve delikli plaka, diş/oturma kontrolü',1,1350,.72,'H0[123]|HB.|HC.')
a('Sıcak grup','Ø3 mm test lokması, polisaj',1,275,.7,'H04')
a('Sıcak grup','60/40/20 mesh takım',1,18,.85,'HF.')
a('Sıcak grup','Sıçrama siperi ve tahliye kabı',1,245,.8,'H0[67]')
a('Tahrik','SEVA MX3-100L2-4 B5 3 kW',1,276.20,.95,'D0[1234]|D05.','ad','R16')
a('Tahrik','Chiaravalli CHC35 P C i15,3 B5',1,720,.90,'D06|D10|D11')
a('Tahrik','KTR ROTEX SH48 98ShA kamalı iki göbek ve yıldız',1,295,.9,'D1[2345]')
a('Tahrik','Mil, kartuş yarıları, kapaklar, kama ve tolerans kontrolü',1,870,.75,'D16|D2[01]|D22.')
a('Tahrik','SKF 51408',1,92.27,.95,'D18','ad','R28')
a('Tahrik','NTN SNR 6008',2,18,.9,'D17.','ad')
a('Tahrik','CRW1 R 40×62×8',2,13,.9,'D19.','ad')
a('Tahrik','Kaide, sehpa, bağlama ve gres',1,435,.8,'D07.|D08|D09.|D2[346].|D25')
a('Besleme','Su ceketli çeneler, sehpa ve bağlantılar',1,630,.80,'F0.|F1[0-4]|F3[5-8]')
a('Besleme','Boğaz kaseti, ızgara, flanş ve sürgü',1,295,.8,'F1[5-9]|F2[0-5]')
a('Kurutma','motan LUXOR CA S 60, 60 L, kurutma kontrolü ve bağlantı takımı',1,4950,.92,'Y([6-9]|1[0-8])')
a('Kurutma','Taşıyıcı kolonlar, ayaklar, 1.4301 köprü, adaptör ve bağlama seti',1,665,.79,'Y[1-5]')
a('Kurutma','Yağsız kuru hava bağlantısı, hat filtresi, basınç ve çiy noktası izleme',1,890,.88)
a('Besleme','Debi sensörü, hortum, filtre, regülasyon ve rakorlar',1,390,.9)
a('Besleme','Emniyet komutlu besleme kesme için ilave aktüatör ve izleme',1,480,.9)
a('Isı ve ölçüm','Vulcanic 4040.81 300 W, bağlantı uçları',9,65,.90,'Z._[RE].','ad')
a('Isı ve ölçüm','K tipi prob ve yuva',10,59,.9,'Z._TC.|HT.','ad')
a('Hava dağıtımı','Kanatlı ısı yayıcı ve Ø78 branş kanalı',3,190,.84,'Z._(C.|Air)','zon')
a('Hava dağıtımı','Tek ebm-papst R3G190-RG07-01, EC motor ve çark',1,435,.9,'V4','ad')
a('Hava dağıtımı','Emiş nozulu 09576-2-4013, özel fan gövdesi, ızgara, ayaklar',1,325,.8,'V[3567]')
a('Hava dağıtımı','Ortak plenum, dirsek, sızdırmazlık ve kanal basınç vericisi',1,425,.82,'V[12]')
a('Hava dağıtımı','24 V oransal klape, konum geri bildirimi ve dal debi vericisi',3,385,.88,'Z._(Fan|Hub)','zon')
a('Isı ve ölçüm','Kafa kartuşu 150 W',4,50,.9,'HR.','ad')
a('Isı ve ölçüm','Kalıp mika ve bant',1,115,.9,'H05|HK.')
a('Isı ve ölçüm','Gefran IE B35D ve B02C, bağlantılar',2,1190,.9,'HP[12]','ad')
a('Isı ve ölçüm','RD3H disk, olay algılaması ve sertifika',1,350,.9,'HP3')
a('Isı ve ölçüm','TB422J eriyik J',1,230,.9,'HP4')
a('Gövde','Şasi, tabla, ayaklar, kaynak ve freze',1,1720,.77,'M[0-9]+')
a('Gövde','Kaporta, servis kapıları, siperler, kilitler, boya',1,1440,.72,'MP(?!9[0-3]).+|G.*')
a('Gövde','HMI kutusu, ayak ve tutamak',1,380,.78,'K0[1-5]|K06.')
a('Otomasyon','MTP700 6AV2123-3GB32-0AW0',1,694.28,.95,'K07.*','ad','R28')
a('Otomasyon','1214C 6ES7214-1AG40-0XB0',1,467.31,.95,'K40','ad','R28')
a('Otomasyon','G120C PN 6SL3210-1KE18-8AF1',1,743.29,.95,'K12.*','ad','R28')
a('Otomasyon','TC, AI, DI/DO ve genişleme rezervi',1,1030,.9,'K41.')
a('Otomasyon','K414–417 ek analog ve sayısal I/O, kurutucu arayüzü',1,980,.9)
a('Otomasyon','Q4/Q5, kurutucu ısı kesme, fan gücü, ek 24 V, sinyal ve saha kabloları',1,620,.86)
a('Otomasyon','SSR ve soğutucu',7,58,.9,'K5.','ad')
a('Otomasyon','Pano içi, PELV, ayırıcı, sigortalar, kontaktör, röle, EMC',1,1240,.87,'K11|K[23678].|K42|MP9[01]')
a('Otomasyon','Emniyet denetleyicisi ve I/O, kapı izleme, iki E-stop, reset',1,1590,.9,'K43|K0[89].*|K10.*|MP9[23]')
a('Otomasyon','Bağımsız sıcaklık sınırlayıcıları ve ek Z1 koruması',1,1050,.9)
a('Otomasyon','Kablo takımı, PE, konnektörler, kablo işareti ve ilave pano payı',1,780,.85)
a('Otomasyon','Hız algılayıcı, motor sıcaklık ve geri bildirim',1,390,.9)
a('İşçilik','Mekanik montaj, hizalama, kaçak testi',48,32,.78,u='saat')
a('İşçilik','Pano dizimi ve saha kablolama',46,34,.8,u='saat')
a('İşçilik','Yazılım yükleme ve ayar',14,46,.7,u='saat')
a('İşçilik','Kurutucu köprüsü, hava grubu ve kablo montajı',16,34,.78,u='saat')
a('Kabul','FAT ve kayıt, üç ayrı başlatma',24,40,.9,u='saat')
a('Kabul','TPV, devreye alma ve üç koşu için 60 kg',60,6,.95,u='kg')
a('Kabul','Test enerjisi, kurutucu ve su dahil',100,.18,1,u='kWh')
a('Kabul','Kalibrasyon ve güvenlik fonksiyon testi',1,850,.85)
a('Kabul','Branş dengeleme, fan eğrisi ve kurutma yeterliliği',12,46,.85,u='saat')
a('Kabul','Tesis basınçlı hava deneme bütçesi',1,45,1)
a('Lojistik','Tedarik taşıması ve gümrük müşavirliği',1,850,.78)
a('Lojistik','Sandık ve yurt içi kamyon',1,650,.82)
a('Lojistik','Yerel SAT ve eğitim',16,40,.85,u='saat')
a('Yedek','1 disk, 1 mika bant, 2 K probu, 10 elek paketi, 1 yıldız',1,650,.9)
a('Tek sefer','Detay mühendisliği, pano projesi, yazılım, teknik dosya',220,48,1,u='saat')
a('Tek sefer','Reoloji, prototip enstrümantasyonu ve dış laboratuvar',1,3500,1)
a('Tek sefer','Basınç tahliye ve sıcak yapı incelemesi, emniyet validasyon planı',1,3800,1)
a('Tek sefer','Mastar, ölçüm aparatı ve vida çıkarma sehpası',1,1400,1)
a('Tek sefer','Köprü statik inceleme, fan-klape çevrimleri ve kurutucu entegrasyonu',32,48,1,u='saat')
def euro(x):return f'{x:,.2f}'.replace(',',' ').replace('.',',')
def out(name,data):
    with (P/name).open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f,delimiter=';').writerows(data)
link=[['CAD','Parça','Bütçe sıra','Maliyet paketi']]
for i in parts:
    v=[(ix,row[1]) for ix,row in enumerate(rows,1) if re.fullmatch(row[6],i['id'])]
    assert len(v)==1,(i['id'],v)
    link.append([i['id'],i['name'],*v[0]])
out('CAD_maliyet_esleme.csv',link)
sheet=[['No','Bölüm','Satın alma / iş','Miktar','Birim','Birim EUR','Seri katsayısı','Baz 1 EUR','Baz 10 EUR','Ek 10 EUR','Fiyat dayanağı']]
grp=defaultdict(lambda:[0]*3)
for ix,(d,n,q,u,p,c,r,s) in enumerate(rows,1):
    one=q*p; ten=one if d=='Tek sefer' else one*c*10; more=0 if d=='Tek sefer' else ten
    costs=[one,ten,more]
    grp[d]=[x+y for x,y in zip(grp[d],costs)]
    sheet.append([ix,d,n,q,u,euro(p),euro(c),*map(euro,costs),s])
total=[sum(z) for z in zip(*grp.values())]
sheet.append(['','Toplam','Risk payı öncesi','','','','',*map(euro,total),''])
out('Maliyet.csv',sheet)
md=['# MİHENK 30 · Bütçe ve satın alma / C','28 Aralık 2026 · EUR · Türkiye’de yerel imalat ve kısa mesafe teslim kabulü. KDV hariç. Bu hesap iç maliyet planlamasına yöneliktir. Teklif ve satış fiyatı ayrıca alınmalıdır.','| Maliyet paketi | Tek prototip | İlk 10 toplam | Prototipten sonra ek 10 |','|---|---:|---:|---:|']
for d,v in list(grp.items())+[('Baz maliyet',total),('Risk rezervi %20',[t*.2 for t in total]),('Plan bütçesi',[t*1.2 for t in total]),('Plan / makine',[t*1.2/n for t,n in zip(total,[1,10,10])]),('Düşük senaryo',[t*.85 for t in total]),('Yüksek senaryo',[t*1.4 for t in total])]:
    md.append('| '+d+' | '+' | '.join(map(euro,v))+' |')
text='\n\n'.join(md[:2])+'\n\n'+'\n'.join(md[2:])
(P/'Maliyet.md').write_text(text+'\n\n'+(P/'Butce_notlari.md').read_text(encoding='utf8'),encoding='utf8')
print(len(parts),total,grp['Tek sefer'])
