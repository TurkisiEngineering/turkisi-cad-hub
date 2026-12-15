SAPMA: UYGUN
# Rev C kaynak sapması · seramik-karo · r1

- Program: build123d 0.14.0 (program kartı durumu: draft)
- Model: [seramik-karo-r1.py](seramik-karo-r1.py)
- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) · r1
- Tarih: 2026-12-15
- Hazırlayan: design-reviewer

## Referans

[Rev C paftasının](girdi/02-sartname/karo-rev-c.pdf) tek A3 sayfasını Poppler ile açtım. Sol yüz planını büyüterek ölçü çizgilerinin uçlarını, iç kotları ve alttaki notları okudum. Bitmiş yüz ölçülerinin birimi mm. Yüz planı %100 baskıda 1:1 olarak etiketli. Üst ve sol dış okların her biri 150 mm. [İlandaki](girdi/01-ilan/ilan.md) boylar ve bağımsız CAD ölçümleri D1–D2 ile her iki doğrultuda oran 150/150 = 1. Uzunluklar yazılı ölçülerden alındı.

Pafta sol alt köşesinin düz arka yüze izdüşümü (0,0,0) mm. X sağa, Y yukarı, Z ön yüze doğru. Ön yüz planına −Z yönünde bakılır. XY dönüşü 0°, öteleme (0,0) mm. Paftanın en alçak görünen ön yüzü h=0. [Ders kabulüne](girdi/04-ders/kapsam.md) göre arka yüz Z=0 ve ön yüz Z=7+h mm.

## Kapsam

R1–R5 için dış sınır, düz zincirler, sekiz bölge ve dört kotu [bağımsız ölçümle](rechecked-r1.json) denetledim. D1–D39 ve V0–V5 sonuçları [tasarım incelemesinde](REVIEW_R1.md) yer alıyor. R5 için ayrılan iki ölçü, [kaynak kaydındaki](RE_INTAKE.md) K1 ve K2 ile aynı. [Model](seramik-karo-r1.py) iki uzunluğu da girdi olarak kullanmıyor.

- K1, B ve H arasındaki uzun eğik kenar. Altta 31 ve 69 oklarının birleşiminden, 43 ve 28 oklarının birleşimine çıkıyor. Nominal XY uçları (31,0) ve (122,84) mm. İlgili ölçüler D5, D6, D17, D26, D29, D31, D34, D35.
- K2, H ile sağ alt C üçgenini ayıran kısa eğik kenar. Alt 69 ve 50 oklarının birleşiminden, sağdaki 47 ve 37 oklarının birleşimine çıkıyor. Nominal XY uçları (100,0) ve (150,47) mm. İlgili ölçüler D6–D9 ve D30.

[Fotoğraf](girdi/03-referans/karo-fotografi.png) paftanın sağındaki görüntünün kopyası. Sol şerit, üst kuşak, orta dikdörtgen ve sağa yükselen bandın yerleşimi tutarlı. Fiziksel ölçü, arka yüz veya kesit sunulmadı. [Okuma notu](girdi/02-sartname/okuma-notu.md) ile pafta aynı kot referansını veriyor. Sonuç nominal Rev C yerleşimini kapsar. Fotoğraftaki fiziksel örneğe uyum, radyüsler, çekme açısı, sır ve pişme payı değerlendirme dışında.

## Sapma

[Kontrol betiğinde](kontrol/bagimsiz.py) katıyı ayrı işlemde açtım. (100,40) mm noktasında düşey doğrunun üst ucu Z=12.00 mm. Bu noktayı içeren H yüzünün hem X hem Y yönünde uzanan iki doğrusal kenarını ayırdım. Sol ve sağ kenarları X konumlarına göre eşleştirip doğrudan CAD kenar uzunluğunu okudum. Fark model eksi yazılı pafta boyudur. Kararları yuvarlamadan önce verdim.

| Kenar | Gerçek XY uçları (mm) | Pafta (mm) | CAD (mm) | Fark (mm) | Ders sınırı (mm) | Sonuç |
|---|---|---:|---:|---:|---:|---|
| K1 | (31.001,0.000923077) → (122,84) | 123.8 | 123.841281 | +0.041281 | ±0.10 | UYGUN |
| K2 | (100,0) → (150,47) | 68.6 | 68.622154 | +0.022154 | ±0.10 | UYGUN |

K1 için alttaki kısa düşey plan parçasını eğik boya eklemedim. G ve H'nin ortak dik kenar oluşturmasını önleyen yerel kırpma, D34 ve D35'te sırasıyla +0.001 ve +0.000923077 mm fark yaratıyor. Bu farklar dersin ±0.05 mm sınırı içinde. İki eğik doğru +X ile sırasıyla 42.71° ve 43.23° yapıyor. Pafta paralellik veya 45° koşulu getirmiyor.
