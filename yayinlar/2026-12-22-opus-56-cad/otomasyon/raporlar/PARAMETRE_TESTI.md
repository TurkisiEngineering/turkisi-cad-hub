# PARAMETRE TESTİ

Tek komut: `parameters.change workpiece_diameter`. Test açık SolidCraft penceresinde yapıldı, bütün montaj (511 gövde) yeniden kuruldu ve ölçüldü.

| ölçülen | 40 mm (önce) | 45 mm | 40 mm (geri) | beklenen (45) |
|---|---|---|---|---|
| iş parçası çapı [mm] | 40,00 | 45,00 | 40,00 | 45,00 |
| iş parçası hacmi [mm³] | 18 849,56 | 25 525,44 | 18 849,56 | 25 525,44 |
| yuva dış çapı [mm] | 60,00 | 65,00 | 60,00 | çap + 20 |
| parça kulesi eni [mm] | 60,00 | 65,00 | 60,00 | çap + 20 |
| gövde sayısı | 511 | 511 | 511 | aynı |
| bütün gövdeler kapalı | evet | evet | evet | evet |
| hatalı özellik | 0 | 0 | 0 | 0 |
| montajın toplam hacmi [mm³] | 37 094 433,6 | 37 309 205,9 | 37 094 433,6 | geri dönüşte aynı |

Geri dönüş farkı: toplam hacimde 0,000000 mm³.

## Çapı izleyen parçalar

CAD'de 40 ve 45 mm'de gövde gövde karşılaştırıldı (`raporlar/son_kontrol.json`). Hacmi değişenler: iş parçası, yuva, yuva segmanı, dalga yay, döner tabla plakası, parça kulesi, magazin yatağı, sürgü, tahliye oluğu.
Kavrayıcı çenelerinde parmak ve V yüzü çapla birlikte kayar; hacim ve sınır kutusu aynı kalır, 45 mm'de çene–parça çakışması yoktur.

## Testin bulduğu hata ve düzeltmesi

- İlk 45 mm denemesinde kule vidaları (4 x M4) deliklerinden kaydı: vida–yatak 58,5 mm³ ve vida–kule 61,9 mm³, toplam 8 kayıt.
- Neden: delik konumu çapa bağlıydı, vidaların yeri sabit sayıydı.
- Düzeltme: sekiz delik özelliğinin X konumu sabitlendi (189,44 ve 236,84 mm). Test tekrarlandı: kule bölgesindeki 11 gövde arasında 45 mm'de 0 kayıt.

## Testin kapsamı

- 45 mm'de θ = 0 konumunda bütün montaj tarandı (511 gövde, salt okunur kopya): makara–kam teğeti dışında kayıt yok.
- 45 mm'de hareketli tarama yapılmadı.
- Burç ölçüsü ve delik Ø20 sabittir, çapa bağlı değildir.
