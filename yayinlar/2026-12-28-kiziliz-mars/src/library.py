from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
def read(f):return json.loads((R/f).read_text('utf8'))
d=read("cad/scene.json")
proof=read("kontrol/native.json")
systems=read("src/systems.json")
records=[
('body','Görev gövdesi','01_govde',2,'Şasi yükleri askı kulaklarından yan kirişlere aktarır. Üst panelin altındaki aviyonik kasetler servis için ayrılabilir.','Yüksek kazançlı antenin azimut ve yükseliş eksenlerini ayrı sürün. Gövde kapaklarının ayrılması teknik videoda gösterilir.'),
('mobility','Rocker-bogie','02_rocker',3,'Sol ve sağ rocker, pinyonlu diferansiyelle ters yönde döner. İki bogie arka dört tekerin yük paylaşımına katılır.','Bu belge tahrik çıkışlarını içerir. Petekler ayrı belgededir. Hareket videosunda iki sistem birlikte gösterilir.'),
('wheels','Petek tekerler','03_petek',4,'Altı bağımsız teker. Her birinde iki nikel titanyum ağ levhası ve değiştirilebilir dış kuşak bulunur.','Video, sonlu eleman çözümünde hesaplanan küçük deformasyonu büyüterek gösterir. SolidCraft mafsalları rijit döner.'),
('mast','Keşif direği','04_direk',5,'Katlama mili, yatay tarama ve başlık eğimi. Stereo kameralar ile lazer tarayıcı aynı başlıkta yer alır.','Bağımsız belge görev konumunda açılır. İniş kademesiyle taşınırken katlama açısı −90° olmalıdır.'),
('arm','Numune kolu','05_kol',6,'Beş dönel eklem, iki ana kol ve uç takımı. Ölçülen açılar katlanmış konuma göre tanımlıdır.','Kılavuz köprüsü karot geçişini kapatır. Filmdeki manyetik toz tutunması varsayımsaldır.'),
('drone','Öncü hava aracı','06_drone',7,'Taş kalkanı, iniş ayakları ve iki karşı dönüşlü rotor. Dört pala, iki kumanda tablası ve altı itici birlikte hareket eder.','Göbek hareketi için J_R1A ve J_ROT1 kullanılır. Tam indirme için önce kalkan serbest bırakılmalı ve gezici ilerlemelidir.'),
('sky','Sky Crane','07_sky',8,'Sekiz itki arayüzü ve üç tambur. Düşey ayrım, 75 mm etkin tambur yarıçapıyla sarım açısına bağlanır.','Sabit referans alt askı uçlarıdır. SolidCraft halatlarını başlangıç boyunda gösterir. Video açılan boyu canlandırır.')]
table=[]
lib={}
for k,title,clip,page,info,note in records:
    a=proof[k]
    states=[]
    for name,val in a['exercise'].items():
        if abs(val)<1.e-7:continue
        unit=' mm' if d['joints'][name]['kind']=='slider' else '°'
        number=('%+.4f'%val).rstrip('0').rstrip('.').replace('.',',')
        states.append(f'J_{name} {number}{unit}')
    lib[k]=dict(title=title,num=clip[:2],clip=clip,page=page,info=info,note=note,test='   ·   '.join(states),**{s:a[s] for s in ['joints','closed','links']})
    for suffix in ['hareket','patlatma']:assert (R/'film/bolumler'/(clip+'_'+suffix+'.mp4')).exists()
    table.append(f"| [{title}](../MONTAJ.html#{k}) | [SC](../cad/systems/{k}.sc) · [STEP](../cad/systems/{k}.step) | {a['closed']} | {a['joints']} | {a['links']} | [Kayıt](../kontrol/sc_{k}.json) |")
(R/'montaj.js').write_text('const lib='+json.dumps(lib,ensure_ascii=False,indent=1),'utf8')
(R/'rapor/belgeler.md').write_text("""# R2.1 · Bağımsız SolidCraft montajları

[Montaj kütüphanesi](../MONTAJ.html) her sistemin sürülebilir belgesine, nötr STEP dosyasına, hareket ve patlatma videolarına, kesite ve ölçü kaydına erişim sağlar.

| Sistem | Dosyalar | Katı | Mafsal | Oran bağı | Ölçüler |
|---|---|---:|---:|---:|---|
"""+'\n'.join(table)+"""

## Ana montajla ilişki

Yedi belgede 1.342 katı bulunur. Ana montajdaki aynı rijit grup farklı sistemlerden parça içerebildiğinden, bağımsız belgelerde grup ve mafsal sayıları toplanarak ana montajın mafsal sayısı bulunamaz. Örneğin tahrik çıkışındaki iki katı süspansiyona, kalan 46 katı tekerleğe aittir. Tekerleklerin mil eksenleri bağımsız belgede sabit referansa bağlıdır. İniş kademesi alt askı grubuna göre hareket eder. Ana montajın katlı direği, kendi teknik dosyasında açık konumda başlar.

Her tasarım için ayrı, boş bir SolidCraft belgesi açıldı. Montaj eksenleri ve stroklar ortak sahneden türetildi. Belgeler sayfada gösterilen test değerlerine sürüldü, başlangıca döndürüldü ve kaydedildi. Sağlanan sürüş örnekleri işlev kontrolüdür. Yaptırılabilecek bütün hareketlerin çarpışmasız olduğu anlamına gelmez. Kalkan ve direk kilitleri için [olay deneyi](interlock.md) geçerlidir.

## Denetim

Yerel dosyaya gömülü STEP gruplarının SHA-256 özetleri, teslim edilen grup dosyalarıyla karşılaştırıldı. Her geometri ailesinde kapalı katılar analitik hacim ve altı kutu sınırına göre bire bir eşleştirildi. Aktarım eşikleri 0,001 mm ve 0,01 mm³ olarak belirlendi. Üretim toleransları ayrıca tanımlanmalıdır.

[Denetim sonuçları](../kontrol/native.json) · [Ölçü doğrulaması](../src/check_native.py) · [İçeri aktarma planları](../src/systems.json) · [Alt montaj üretimi](../src/subsystems.py)

""",'utf8')

