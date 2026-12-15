KARAR: APPROVED
# Bağımsız tasarım incelemesi · seramik-karo · r1

- Program: build123d 0.14.0 (program kartı durumu: draft)
- Model: [seramik-karo-r1.py](seramik-karo-r1.py)
- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) · r1
- Tarih: 2026-12-15
- Hazırlayan: design-reviewer
- İnceleme turu: 1 / 3

**R1, Rev C için tanımlanan nominal ders kapsamını karşılıyor.** İki çaprazın da [bağımsız kaynak kontrolü](DEVIATION_R1.md) uygun. Sol alt köşedeki 0.001 mm düzeltme aşağıda ayrıca gösterildi. Bu karar tasarım içindir. STEP aktarımı ve teslim görsellerinin denetimi ayrı aşamalardır.

## R1

[Özgün istek](REQUEST.md) ile [ilanın](girdi/01-ilan/ilan.md) istediği dış boyu ve düzenlenebilirliği sınadım. [Kontrol betiği](kontrol/bagimsiz.py) ayrı bir Python sürecinde kaynak dosyayı çalıştırıp `part` nesnesini ölçtü. Modelin ölçüm öncesi ve sonrası SHA-256 özeti `f2e2e10df55c1da01f17bf429e4e18576ec30af2f6fd55b309514fa7ca8aa8c0`.

Dış düzlemler arası X ve Y uzaklıkları 150.00 mm. Alt yüzün alanı 22500.0 mm², dört köşesi Z=0.00 mm'de. Tek kapalı kabuk ve geçerli tek katı var. 24 yüz ve 43 köşe arasında 65 kenar saydım. Her kenarı tam iki yüz paylaşıyor. V0–V5 sonuçları aşağıda. Parametre değişimlerini yalnız bellekte denedim.

## R2

[Rev C](girdi/02-sartname/karo-rev-c.pdf) sol planındaki oklar ile A–H yüzlerinin XY köşelerini karşılaştırdım. X sağa, Y yukarı yönlü. G solda, E üstte. A, X=31–52 ve Y=105–123 mm aralığında. F, X=31–79 ve Y=55–105 mm aralığında. D'nin alt sınırındaki (122,84) mm köşesi aynı doğru üzerinde iki ayrı kenar oluşturuyor. C'nin sağ kenarı Y=47 mm'de sonlanıyor. B/H ve H/C sınırları kendi uç çiftlerine bağlı.

| Ölçü dizisi | CAD toplamı (mm) | Dış boydan farkı (mm) |
|---|---:|---:|
| Üst, D3 + D4 | 150.00 | 0.00 |
| Alt, D5 + D6 + D7 | 149.999 | −0.001 |
| Alt, G + B + H + C | 150.000 | 0.000 |
| Sağ, D8 + D9 + D10 + D11 | 150.00 | 0.00 |
| Ara yatay, D3 + D16 + D17 + D26 | 150.00 | 0.00 |
| Sol iç, D12 + D13 + D14 + D11 | 150.00 | 0.00 |

D6 gerçekte 68.999 mm. Alt sırada G ile H arasında B'nin 0.001 mm genişliğindeki kısa sınırı var. D34 ve D35 ile ölçülen H eğik kenar başlangıcı (31.001,0.000923077) mm. Düşey yan yüzün alt kenardaki köşesi (31.001,0) mm. Her iki konum da şartnamenin yerel düzeltme kuralına ve [dersin](girdi/04-ders/kapsam.md) ±0.05 mm sınırına uyuyor.

## R3

A–H içinden geçirilen sekiz düşey doğrunun her biri Z=0'dan başlayan tek bir dolu aralık verdi. Paftada 0 yazan A, B ve C bölgeleri arkadan 7.00 mm kalınlıkta. +2 kotundaki D 9.00 mm, +4 kotundaki E ve F 11.00 mm, +5 kotundaki G ve H 12.00 mm kalınlıkta. D36–D39 değerlerini üst düzlemlerin Z farkından da aldım.

Sekiz ön yüzün normalinde Z bileşeni +1, arka yüzde −1, diğer 15 yüzün tamamında 0. Bütün yüzler düzlemsel, bütün kenarlar doğru parçası. Düşey kesitlerin tabanları kesintisiz.

## R4

[Parametre tablosu](PARAM_TABLE.md) ve şartname §5'teki CAD öncesi hesabı, yatay ve düşey ölçülerden kurduğum çokgenlerle yeniden yaptım. Her bölgenin alanı, ardışık köşelerin çapraz çarpımları toplamının mutlak değerinin yarısı. İkinci sütundaki bağımsız hesapta eğik uzunluk veya CAD ölçüsü kullanılmadı.

| Bölge | Çokgen (mm²) | CAD ön yüzü (mm²) | Taban dahil CAD katkısı (mm³) |
|---|---:|---:|---:|
| A | 378.0 | 378.0 | 2646.0 |
| B | 2430.0 | 2430.0 | 17010.0 |
| C | 1175.0 | 1175.0 | 8225.0 |
| D | 3255.0 | 3255.0 | 29295.0 |
| E | 3213.0 | 3213.0 | 35343.0 |
| F | 2400.0 | 2400.0 | 26400.0 |
| G | 4650.0 | 4650.0 | 55800.0 |
| H | 4999.0 | 4999.0 | 59988.0 |
| **Toplam** | **22500.0** | **22500.0** | **234707.0** |

0, +2, +4, +5 kotları için ölçülen alan toplamları sırayla 3983.0, 3255.0, 5613.0 ve 9649.0 mm². Bu alanların tek sayımlı hacim katkıları 27881.0, 29295.0, 61743.0 ve 115788.0 mm³. Nominal toplam, 150 × 150 × 7 + 3255 × 2 + 5613 × 4 + 9649 × 5 = 234707.0 mm³.

Yerel kesmede H'den B'ye geçen üçgenin alanı 0.001 × 0.000923076923 / 2 ≈ 4.615385 × 10⁻⁷ mm². Hacim etkisi −5 katı, yaklaşık −2.307692 × 10⁻⁶ mm³. Bu küçük farkı tabloda tek ondalıkla görmek mümkün değil. Yüz alanı × kalınlık toplamı 234706.9999976923 mm³, CAD hacmi ise 234706.99999769227 mm³. İki yöntem arası 2.91 × 10⁻¹¹ mm³ fark sayısal hassasiyet düzeyinde. V1 ders ölçütü ±%0.1.

## R5

Kaynak dosyada eğik boylar sürücü olarak kullanılmıyor. H üst yüzünde ölçtüğüm iki ayrı eğik kenar, paftada sol uzun ok için 123.8 ve sağ kısa ok için 68.6 mm yazan karşılıklarıyla eşleşti. K1 farkı +0.041281 mm, K2 farkı +0.022154 mm. İkisi de ±0.10 mm aralığında. [Sapma raporu](DEVIATION_R1.md) gerçek uçları ve eşleştirme yöntemini içeriyor.

## R6

Tek katı ve dört kalınlık kaynak üzerinde okunabiliyor. Şartname §6, [ders kapsamındaki](girdi/04-ders/kapsam.md) AP214 veya AP242 başlık doğrulamasını, mm birimini ve yeni oturumdaki STEP ölçümlerini içeriyor. Aktarımda adet farkı 0, hacim ±%0.1, sınır uçları ve kontrol ölçüleri ±0.01 mm olmalı. Bu karar STEP dosyası veya sunum onayı vermiyor. İstenen eğitim kesiti için X=110 mm dört kotu gösteriyor.

## R7

[Kaynak incelemesi](RE_INTAKE.md) ilanı, tahmini iç düzeni ve ders kabullerini ayırıyor. İlan sahibinden nihai yerleşim ve köşe birleşimi, arka yüz ile gövde kalınlığı, kenar profilleri, radyüsler, çekme açısı, sır ve pişme payları, üretim toleransları teyit edilmeli. Türkçe kayıtlar yerel iş klasöründe. Son teslimde dosya yollarını, teyit listesini ve iş akışı sonucunu bildirme görevi koordinatörde. Harici gönderim, kalıp ve seri üretim onayı kapsam dışında.

## Karşı test

**Tek katı sayısının gizleyebileceği hatayı sınadım.** `make_tile(corner_trim=0, trace=True)` ile ayrı bir denemede H'yi tam köşeye getirdim. Hacim 234706.99999999997 mm³, katı sayısı 1 ve `is_valid=True` olmasına karşın `is_manifold=False` çıktı. Model bu denemeyi reddetti. R1'de G ve H arası 0.001 mm. (31,0) ve (31.001,0) mm konumlarındaki dik kenarların her biri yalnızca iki yüze ait. Y=0.00025 mm'de X=30.9995, 31.0005 ve 31.0015 mm için dolu kalınlık sırasıyla 12, 7 ve 12 mm. Böylece aradaki dar bölgede tabanın korunduğu da ölçüldü.

**Parametrelerin komşu yüzlere etkisini denedim.** `block_w=46` ile yeni katıda F genişliği 46.00 mm, sağ kenarı X=77.00 mm ve B üst kenarı 45.00 mm çıktı. B alanı 58, D alanı 42 mm² arttı, F alanı 100 mm² azaldı. Beklenen fark 58 × 7 + 42 × 9 − 100 × 11 = −316.0 mm³. CAD farkı −316.0 mm³.

**Eğik kenarların bağımsızlığını sınadım.** `triangle_h=44, band_h=40` ile sağ ucu aşağı aldım, üst sırayı sabit tuttum. K1 uzunluğu 123.841281 mm olarak kaldı, K2 66.603303 mm oldu. C'den H'ye 75.0 mm² geçti, hacim 375.0 mm³ arttı. İki deneme katısı geçerli. Özgün dosya değişmedi.

## Görünüş ve kesitler

Aşağıdaki dört PNG'yi açtım. Model ve işaretler kadraja sığıyor. Sayısal sonuçları ayrıca CAD kesitlerinden aldım.

- [İzometri](views/seramik-karo-r1-izo.png) (+X,−Y,+Z) köşesinden şeridi, üst kuşağı, kademeyi, girintileri ve bandı gösteriyor. Alt birleşimdeki çizgiyi yukarıdaki yerel kesişimlerle denetledim.
- [X=110](views/seramik-karo-r1-kesit-x110.png) düzleminde −X yönünden C–H–B–D–E sırası okunuyor. Geçişler Y=9.40, 72.92, 84.00 ve 123.00 mm. Yükseklik dizisi 7, 12, 7, 9 ve 11 mm.
- [Y=95](views/seramik-karo-r1-kesit-y95.png) düzleminde +Y yönünden G–F–D geçişleri X=31.00 ve 79.00 mm. Sırasıyla 12, 11 ve 9 mm kalınlık var.
- [Z=10](views/seramik-karo-r1-kesit-z10.png) düzleminde −Z yönünden E, F, G ve H kesiliyor. CAD'de iki kesit yüzünün toplam alanı 15262.0 mm². Z=5.00 mm'de tek yüz ve 22500.0 mm² alan var. Üstte ayrılan bölgeler tabanda birleşiyor.

## Ölçüm farkı

[Bağımsız verileri](rechecked-r1.json) kaydettikten sonra [ilk ham ölçüm](measured-r1.json), [doğrulama](VERIFY_R1.md), [model günlüğü](MODEL_LOG.md) ve kaynak analiziyle karşılaştırdım. 45 kimliğin ham değerleri ve aralık uçları bire bir aynı. D14'ü A'nın sol kenarından, D36–D39'u yatay yüz merkezlerinin Z bileşenlerinden de doğruladım. D6, D34, D35 ve V1'deki küçük nominal sapmaların kaynağı köşedeki kesme. Önceki tur veya açık bulgu yok.

## Yeniden ölçüm tablosu

Tabloyu `skills/cad-verify/scripts/verify_table.py` ile [şartnameden](DESIGN_SPEC.md) ve [bağımsız ham ölçümlerden](rechecked-r1.json) ürettim.

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | Dış genişlik X | 150 | ±0.05 | 150.00 | 0.00 | mm | GEÇTİ | Dış X yüzleri arası |
| D2 | Dış boy Y | 150 | ±0.05 | 150.00 | 0.00 | mm | GEÇTİ | Dış Y yüzleri arası |
| D3 | Üstte G genişliği | 31 | ±0.05 | 31.00 | 0.00 | mm | GEÇTİ | G üst sınırında ΔX |
| D4 | E genişliği | 119 | ±0.05 | 119.00 | 0.00 | mm | GEÇTİ | E üst sınırında ΔX |
| D5 | Altta G genişliği | 31 | ±0.05 | 31.00 | 0.00 | mm | GEÇTİ | G alt sınırında ΔX |
| D6 | Altta H genişliği | 69 | ±0.05 | 69.00 | 0.00 | mm | GEÇTİ | H alt sınırında ΔX |
| D7 | Altta C genişliği | 50 | ±0.05 | 50.00 | 0.00 | mm | GEÇTİ | C alt sınırında ΔX |
| D8 | Sağda C yüksekliği | 47 | ±0.05 | 47.00 | 0.00 | mm | GEÇTİ | C sağ sınırında ΔY |
| D9 | Sağda H yüksekliği | 37 | ±0.05 | 37.00 | 0.00 | mm | GEÇTİ | H sağ sınırında ΔY |
| D10 | Sağda D yüksekliği | 39 | ±0.05 | 39.00 | 0.00 | mm | GEÇTİ | D sağ sınırında ΔY |
| D11 | Sağda E yüksekliği | 27 | ±0.05 | 27.00 | 0.00 | mm | GEÇTİ | E sağ sınırında ΔY |
| D12 | Alttan F tabanına | 55 | ±0.05 | 55.00 | 0.00 | mm | GEÇTİ | Arka yüz altından F altına ΔY |
| D13 | F yüksekliği | 50 | ±0.05 | 50.00 | 0.00 | mm | GEÇTİ | F sol sınırında ΔY |
| D14 | A yüksekliği | 18 | ±0.05 | 18.00 | 0.00 | mm | GEÇTİ | A sol sınırında ΔY |
| D15 | A genişliği | 21 | ±0.05 | 21.00 | 0.00 | mm | GEÇTİ | A üst sınırında ΔX |
| D16 | F genişliği | 48 | ±0.05 | 48.00 | 0.00 | mm | GEÇTİ | F alt sınırında ΔX |
| D17 | F sağından H üst sol ucuna | 43 | ±0.05 | 43.00 | 0.00 | mm | GEÇTİ | B üst sınırında ΔX |
| D18 | A küçük girinti kalınlığı | 7 | ±0.05 | 7.00 | 0.00 | mm | GEÇTİ | A (40,114) düşey doğru ile tek dolu aralık |
| D19 | B orta alt girinti kalınlığı | 7 | ±0.05 | 7.00 | 0.00 | mm | GEÇTİ | B (45,35) düşey doğru ile tek dolu aralık |
| D20 | C sağ alt üçgen kalınlığı | 7 | ±0.05 | 7.00 | 0.00 | mm | GEÇTİ | C (140,15) düşey doğru ile tek dolu aralık |
| D21 | D basamaklı bölge kalınlığı | 9 | ±0.05 | 9.00 | 0.00 | mm | GEÇTİ | D (110,100) düşey doğru ile tek dolu aralık |
| D22 | E üst kuşak kalınlığı | 11 | ±0.05 | 11.00 | 0.00 | mm | GEÇTİ | E (90,135) düşey doğru ile tek dolu aralık |
| D23 | F orta dikdörtgen kalınlığı | 11 | ±0.05 | 11.00 | 0.00 | mm | GEÇTİ | F (50,75) düşey doğru ile tek dolu aralık |
| D24 | G sol şerit kalınlığı | 12 | ±0.05 | 12.00 | 0.00 | mm | GEÇTİ | G (15,75) düşey doğru ile tek dolu aralık |
| D25 | H eğik bant kalınlığı | 12 | ±0.05 | 12.00 | 0.00 | mm | GEÇTİ | H (100,40) düşey doğru ile tek dolu aralık |
| D26 | H üst kenar genişliği | 28 | ±0.05 | 28.00 | 0.00 | mm | GEÇTİ | H üst sınırında ΔX |
| D27 | A sağ kenarı X | 52 | ±0.05 | 52.00 | 0.00 | mm | GEÇTİ | A sağ sınırı |
| D28 | F sağ kenarı X | 79 | ±0.05 | 79.00 | 0.00 | mm | GEÇTİ | F sağ sınırı |
| D29 | H üst sol X | 122 | ±0.05 | 122.00 | 0.00 | mm | GEÇTİ | H sol eğik üst X |
| D30 | H alt sağ X | 100 | ±0.05 | 100.00 | 0.00 | mm | GEÇTİ | H sağ eğik alt X |
| D31 | H üst sol Y | 84 | ±0.05 | 84.00 | 0.00 | mm | GEÇTİ | H sol eğik üst Y |
| D32 | F üst kenarı Y | 105 | ±0.05 | 105.00 | 0.00 | mm | GEÇTİ | F üst sınırı |
| D33 | E alt kenarı Y | 123 | ±0.05 | 123.00 | 0.00 | mm | GEÇTİ | E alt sınırı |
| D34 | H alt sol X | 31 | ±0.05 | 31.00 | 0.00 | mm | GEÇTİ | H sol eğik alt X |
| D35 | H alt sol Y | 0 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | H sol eğik alt Y |
| D36 | C'nin A'ya göre kotu | 0 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | C ve A düzlemlerinin ΔZ değeri |
| D37 | D'nin A'ya göre kotu | 2 | ±0.05 | 2.00 | 0.00 | mm | GEÇTİ | D ve A düzlemlerinin ΔZ değeri |
| D38 | F'nin A'ya göre kotu | 4 | ±0.05 | 4.00 | 0.00 | mm | GEÇTİ | F ve A düzlemlerinin ΔZ değeri |
| D39 | H'nin A'ya göre kotu | 5 | ±0.05 | 5.00 | 0.00 | mm | GEÇTİ | H ve A düzlemlerinin ΔZ değeri |
| V0 | katı sayısı | 1 | 0 | 1 | 0 | adet | GEÇTİ | BRep katı listesi |
| V1 | hacim | 234707 | ±0.1% | 234707.0 | 0.0 | mm³ | GEÇTİ | build123d katı hacmi |
| V2 | sınır kutusu X | 0..150 | ±0.05 | 0.00..150.00 | 0.00 / 0.00 | mm | GEÇTİ | BRep kutusunun X uçları |
| V3 | sınır kutusu Y | 0..150 | ±0.05 | 0.00..150.00 | 0.00 / 0.00 | mm | GEÇTİ | BRep kutusunun Y uçları |
| V4 | sınır kutusu Z | 0..12 | ±0.05 | 0.00..12.00 | 0.00 / 0.00 | mm | GEÇTİ | BRep kutusunun Z uçları |
| V5 | katı geçerliliği | 1 | 0 | 1 | 0 | adet | GEÇTİ | Geçerlilik, kapalı kabuk ve her kenarda iki yüz |

Sonuç: 45 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.
