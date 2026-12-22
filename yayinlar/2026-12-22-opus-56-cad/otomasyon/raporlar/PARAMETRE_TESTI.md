# PARAMETRE TESTİ

Tek komut: `parameters.change workpiece_diameter`. Test r6 modelinde, açık SolidCraft penceresinde yapıldı; bütün montaj (711 gövde) yeniden kuruldu ve ölçüldü.

| ölçülen | 40 mm (önce) | 45 mm | 40 mm (geri) | beklenen (45) |
|---|---|---|---|---|
| iş parçası çapı [mm] | 40,00 | 45,00 | 40,00 | 45,00 |
| iş parçası hacmi [mm³] | 18 849,56 | 25 525,44 | 18 849,56 | 25 525,44 |
| yuva dış çapı [mm] | 60,00 | 65,00 | 60,00 | çap + 20 |
| parça kulesi eni [mm] | 60,00 | 65,00 | 60,00 | çap + 20 |
| gövde sayısı | 711 | 711 | 711 | aynı |
| bütün gövdeler kapalı | evet | evet | evet | evet |
| hatalı özellik | 0 | 0 | 0 | 0 |
| montajın toplam hacmi [mm³] | 37 330 257,5 | 37 551 973,9 | 37 330 257,5 | geri dönüşte aynı |

Geri dönüş farkı: toplam hacimde 0,000000 mm³.

## Çapı izleyen parçalar

CAD'de 40 ve 45 mm'de gövde gövde karşılaştırıldı (`raporlar/son_kontrol.json`). Hacmi değişenler: iş parçası, yuva, yuva segmanı, dalga yay, döner tabla plakası, parça kulesi, magazin yatağı, sürgü, tahliye oluğu ve ağzı, tahliye bıçağı ve üst saydam panel (doldurma ağzı).
Kavrayıcı çenelerinde parmak ve V yüzü çapla birlikte kayar; hacim ve sınır kutusu aynı kalır. Ölçüm aşağıdadır.

| robotun taşıdığı parça ile çene (θ = 120°) | 40 mm | 45 mm |
|---|---|---|
| çene 1 V yüzü ↔ parça uzaklığı [mm] | 0,0005 | 0,0005 |
| çene 2 V yüzü ↔ parça uzaklığı [mm] | 0,0005 | 0,0005 |
| temas noktası, kavrayıcı eksenine göre yanal [mm] | ±17,32 (= 20·cos 30°) | ±19,49 (= 22,5·cos 30°) |

Görüntü: `views/opus56-mechanical-automation-r6-cap40.png` ve `-cap45.png` (aynı kamera, θ = 120°).

## Hareketli taramada 45 mm

2° adımlı 180 konumda 2 mm³ eşiğini aşan 2 kayıt kaldı. İkisi de parçanın oturduğu yüzeydeki temastır: ortak hacim 0,002 mm kalınlıktadır ve bu kalınlık 40 mm parçada da aynıdır (`raporlar/oturma_temasi.json`). Hacim yalnız taban alanı büyüdüğü için eşiği geçer. Eşik değiştirilmedi. Bunların dışında 45 mm parçayla çarpışma yok.


| gövde çifti | en büyük hacim [mm³] | θ | neden |
|---|---|---|---|
| Magazin_yatagi:1 ↔ robot_p | 2,6 | 2° | parça kızak yatağında duruyor; derinlik 0,0023 mm, 40 mm'de de aynı (2,0 mm³) |
| Yuva:6 ↔ robot_p | 2,1 | 150° | parça yuvaya oturuyor; derinlik 0,0020 mm, 40 mm'de de aynı (1,4 mm³) |

r2'de üç yer hareket sırasında parçaya çarpıyordu. r3'te konumları parça çapına bağlandı:

| gövde | r2'de 45 mm'de ortak hacim [mm³] | r3'te konum ifadesi |
|---|---|---|
| tahliye bıçağı | 338,0 (θ = 180°) | `workpiece_diameter/2 - 86,4 mm` (Y) |
| kule vidaları ve delikleri (dört vida) | 13,4 (θ = 120°) | `robot_x ± (workpiece_diameter/2 + 3,7 mm)` |
| tahliye oluğunun ucu | 2,5 (θ = 70°) | tabla payı, parça yarıçapına bağlı bir kavisle kesilir |

## İlk denemede bulunan hata

- İlk 45 mm denemesinde kule vidaları (4 x M4) deliklerinden kaydı: vida–yatak 58,5 mm³ ve vida–kule 61,9 mm³, toplam 8 kayıt.
- Neden: delik konumu çapa bağlıydı, vidaların yeri sabit sayıydı.
- Düzeltme: sekiz delik özelliğinin X konumu önce sabitlendi, sonra `robot_x ± 23,7 mm` ifadesine bağlandı. Test θ = 0°'da tekrarlandı, kayıt 0'a indi. Hareketli tarama bunun yetmediğini gösterdi; r3'te hem delikler hem vidalar çapa bağlandı.

## Testin kapsamı

- 45 mm'de θ = 0° tam taraması: 711 gövde çift çift denetlendi. O açıda gizli olan gösterim kopyalarının kayıtları elendi; görünen gövdelerde makara–kam teğeti dışında kayıt yok.
- 45 mm'de hareketli tarama: θ = 0–358°, 180 konum (2° adım), kaydedilmeyen kopyada. 2 mm³ üstünde 2 kayıt çıktı (yukarıdaki tablo).
- 2° adımların arasında kalan konumlar taranmadı.
- Burç ölçüsü ve delik Ø20 sabittir, çapa bağlı değildir.
- Yalnız `workpiece_diameter` denendi. Öteki parametreler ifadelere bağlıdır ama değiştirilerek denenmedi.
