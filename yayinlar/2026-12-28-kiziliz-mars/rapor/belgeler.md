# R2.1 · Bağımsız SolidCraft montajları

[Montaj kütüphanesi](../MONTAJ.html) her sistemin sürülebilir belgesine, nötr STEP dosyasına, hareket ve patlatma videolarına, kesite ve ölçü kaydına erişim sağlar.

| Sistem | Dosyalar | Katı | Mafsal | Oran bağı | Ölçüler |
|---|---|---:|---:|---:|---|
| [Görev gövdesi](../MONTAJ.html#body) | [SC](../cad/systems/body.sc) · [STEP](../cad/systems/body.step) | 215 | 2 | 0 | [Kayıt](../kontrol/sc_body.json) |
| [Rocker-bogie](../MONTAJ.html#mobility) | [SC](../cad/systems/mobility.sc) · [STEP](../cad/systems/mobility.step) | 205 | 16 | 2 | [Kayıt](../kontrol/sc_mobility.json) |
| [Petek tekerler](../MONTAJ.html#wheels) | [SC](../cad/systems/wheels.sc) · [STEP](../cad/systems/wheels.step) | 276 | 6 | 0 | [Kayıt](../kontrol/sc_wheels.json) |
| [Keşif direği](../MONTAJ.html#mast) | [SC](../cad/systems/mast.sc) · [STEP](../cad/systems/mast.step) | 100 | 3 | 0 | [Kayıt](../kontrol/sc_mast.json) |
| [Numune kolu](../MONTAJ.html#arm) | [SC](../cad/systems/arm.sc) · [STEP](../cad/systems/arm.step) | 139 | 5 | 0 | [Kayıt](../kontrol/sc_arm.json) |
| [Öncü hava aracı](../MONTAJ.html#drone) | [SC](../cad/systems/drone.sc) · [STEP](../cad/systems/drone.step) | 211 | 18 | 14 | [Kayıt](../kontrol/sc_drone.json) |
| [Sky Crane](../MONTAJ.html#sky) | [SC](../cad/systems/sky.sc) · [STEP](../cad/systems/sky.step) | 196 | 4 | 3 | [Kayıt](../kontrol/sc_sky.json) |

## Ana montajla ilişki

Yedi belgede 1.342 katı bulunur. Ana montajdaki aynı rijit grup farklı sistemlerden parça içerebildiğinden, bağımsız belgelerde grup ve mafsal sayıları toplanarak ana montajın mafsal sayısı bulunamaz. Örneğin tahrik çıkışındaki iki katı süspansiyona, kalan 46 katı tekerleğe aittir. Tekerleklerin mil eksenleri bağımsız belgede sabit referansa bağlıdır. İniş kademesi alt askı grubuna göre hareket eder. Ana montajın katlı direği, kendi teknik dosyasında açık konumda başlar.

Her tasarım için ayrı, boş bir SolidCraft belgesi açıldı. Montaj eksenleri ve stroklar ortak sahneden türetildi. Belgeler sayfada gösterilen test değerlerine sürüldü, başlangıca döndürüldü ve kaydedildi. Sağlanan sürüş örnekleri işlev kontrolüdür. Yaptırılabilecek bütün hareketlerin çarpışmasız olduğu anlamına gelmez. Kalkan ve direk kilitleri için [olay deneyi](interlock.md) geçerlidir.

## Denetim

Yerel dosyaya gömülü STEP gruplarının SHA-256 özetleri, teslim edilen grup dosyalarıyla karşılaştırıldı. Her geometri ailesinde kapalı katılar analitik hacim ve altı kutu sınırına göre bire bir eşleştirildi. Aktarım eşikleri 0,001 mm ve 0,01 mm³ olarak belirlendi. Üretim toleransları ayrıca tanımlanmalıdır.

[Denetim sonuçları](../kontrol/native.json) · [Ölçü doğrulaması](../src/check_native.py) · [İçeri aktarma planları](../src/systems.json) · [Alt montaj üretimi](../src/subsystems.py)

