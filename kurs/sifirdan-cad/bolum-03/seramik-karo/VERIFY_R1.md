# Geometri doğrulaması · seramik-karo · r1

- Program: build123d 0.14.0 (program kartı durumu: draft)
- Model: [seramik-karo-r1.py](seramik-karo-r1.py)
- Şartname: [DESIGN_SPEC.md](DESIGN_SPEC.md) · r1
- Tarih: 2026-12-15
- Hazırlayan: verifier

[Ölçüm betiği](kontrol/dogrula.py) sabit kaynağı ayrı Python sürecinde çalıştırdı. Ölçülerin tamamı elde edilen katının geometrisinden alındı. Ölçüm öncesi ve sonrası kaynak SHA-256 özeti `f2e2e10df55c1da01f17bf429e4e18576ec30af2f6fd55b309514fa7ca8aa8c0` idi. [Ham veriler](measured-r1.json) karşılaştırmadan önce yuvarlanmadı. Aşağıdaki tabloyu `verify_table.py` üretti.

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | Dış genişlik X | 150 | ±0.05 | 150.00 | 0.00 | mm | GEÇTİ | X doğrultusunda en dış yan düzlemler arası |
| D2 | Dış boy Y | 150 | ±0.05 | 150.00 | 0.00 | mm | GEÇTİ | Y doğrultusunda en dış yan düzlemler arası |
| D3 | Üstte G genişliği | 31 | ±0.05 | 31.00 | 0.00 | mm | GEÇTİ | G üst sınır uçları ΔX |
| D4 | E genişliği | 119 | ±0.05 | 119.00 | 0.00 | mm | GEÇTİ | E üst sınır uçları ΔX |
| D5 | Altta G genişliği | 31 | ±0.05 | 31.00 | 0.00 | mm | GEÇTİ | G alt sınır uçları ΔX |
| D6 | Altta H genişliği | 69 | ±0.05 | 69.00 | 0.00 | mm | GEÇTİ | H alt sınır uçları ΔX |
| D7 | Altta C genişliği | 50 | ±0.05 | 50.00 | 0.00 | mm | GEÇTİ | C alt sınır uçları ΔX |
| D8 | Sağda C yüksekliği | 47 | ±0.05 | 47.00 | 0.00 | mm | GEÇTİ | C sağ sınır uçları ΔY |
| D9 | Sağda H yüksekliği | 37 | ±0.05 | 37.00 | 0.00 | mm | GEÇTİ | H sağ sınır uçları ΔY |
| D10 | Sağda D yüksekliği | 39 | ±0.05 | 39.00 | 0.00 | mm | GEÇTİ | D sağ sınır uçları ΔY |
| D11 | Sağda E yüksekliği | 27 | ±0.05 | 27.00 | 0.00 | mm | GEÇTİ | E sağ sınır uçları ΔY |
| D12 | Alttan F tabanına | 55 | ±0.05 | 55.00 | 0.00 | mm | GEÇTİ | F alt sınırı ile arka yüzün en küçük Y değeri arası |
| D13 | F yüksekliği | 50 | ±0.05 | 50.00 | 0.00 | mm | GEÇTİ | F sol sınır uçları ΔY |
| D14 | A yüksekliği | 18 | ±0.05 | 18.00 | 0.00 | mm | GEÇTİ | E alt sınırı ile F üst sınırı arası ΔY |
| D15 | A genişliği | 21 | ±0.05 | 21.00 | 0.00 | mm | GEÇTİ | A üst sınır uçları ΔX |
| D16 | F genişliği | 48 | ±0.05 | 48.00 | 0.00 | mm | GEÇTİ | F alt sınır uçları ΔX |
| D17 | F sağından H üst sol ucuna | 43 | ±0.05 | 43.00 | 0.00 | mm | GEÇTİ | B üst sınır uçları ΔX |
| D18 | A küçük girinti kalınlığı | 7 | ±0.05 | 7.00 | 0.00 | mm | GEÇTİ | A içinde (40, 114) noktasındaki düşey doğru ile katının tek kesişim parçası ΔZ |
| D19 | B orta alt girinti kalınlığı | 7 | ±0.05 | 7.00 | 0.00 | mm | GEÇTİ | B içinde (45, 35) noktasındaki düşey doğru ile katının tek kesişim parçası ΔZ |
| D20 | C sağ alt üçgen kalınlığı | 7 | ±0.05 | 7.00 | 0.00 | mm | GEÇTİ | C içinde (140, 15) noktasındaki düşey doğru ile katının tek kesişim parçası ΔZ |
| D21 | D basamaklı bölge kalınlığı | 9 | ±0.05 | 9.00 | 0.00 | mm | GEÇTİ | D içinde (110, 100) noktasındaki düşey doğru ile katının tek kesişim parçası ΔZ |
| D22 | E üst kuşak kalınlığı | 11 | ±0.05 | 11.00 | 0.00 | mm | GEÇTİ | E içinde (90, 135) noktasındaki düşey doğru ile katının tek kesişim parçası ΔZ |
| D23 | F orta dikdörtgen kalınlığı | 11 | ±0.05 | 11.00 | 0.00 | mm | GEÇTİ | F içinde (50, 75) noktasındaki düşey doğru ile katının tek kesişim parçası ΔZ |
| D24 | G sol şerit kalınlığı | 12 | ±0.05 | 12.00 | 0.00 | mm | GEÇTİ | G içinde (15, 75) noktasındaki düşey doğru ile katının tek kesişim parçası ΔZ |
| D25 | H eğik bant kalınlığı | 12 | ±0.05 | 12.00 | 0.00 | mm | GEÇTİ | H içinde (100, 40) noktasındaki düşey doğru ile katının tek kesişim parçası ΔZ |
| D26 | H üst kenar genişliği | 28 | ±0.05 | 28.00 | 0.00 | mm | GEÇTİ | H üst sınır uçları ΔX |
| D27 | A sağ kenarı X | 52 | ±0.05 | 52.00 | 0.00 | mm | GEÇTİ | A sağ sınır köşelerinin X değeri |
| D28 | F sağ kenarı X | 79 | ±0.05 | 79.00 | 0.00 | mm | GEÇTİ | F sağ sınır köşelerinin X değeri |
| D29 | H üst sol X | 122 | ±0.05 | 122.00 | 0.00 | mm | GEÇTİ | H sol eğik kenar üst ucu X |
| D30 | H alt sağ X | 100 | ±0.05 | 100.00 | 0.00 | mm | GEÇTİ | H sağ eğik kenar alt ucu X |
| D31 | H üst sol Y | 84 | ±0.05 | 84.00 | 0.00 | mm | GEÇTİ | H sol eğik kenar üst ucu Y |
| D32 | F üst kenarı Y | 105 | ±0.05 | 105.00 | 0.00 | mm | GEÇTİ | F üst sınır köşelerinin Y değeri |
| D33 | E alt kenarı Y | 123 | ±0.05 | 123.00 | 0.00 | mm | GEÇTİ | E alt sınır köşelerinin Y değeri |
| D34 | H alt sol X | 31 | ±0.05 | 31.00 | 0.00 | mm | GEÇTİ | H sol eğik kenar alt ucu X |
| D35 | H alt sol Y | 0 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | H sol eğik kenar alt ucu Y |
| D36 | C'nin A'ya göre kotu | 0 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | C ve A yatay yüz köşelerinden düzlem Z farkı |
| D37 | D'nin A'ya göre kotu | 2 | ±0.05 | 2.00 | 0.00 | mm | GEÇTİ | D ve A yatay yüz köşelerinden düzlem Z farkı |
| D38 | F'nin A'ya göre kotu | 4 | ±0.05 | 4.00 | 0.00 | mm | GEÇTİ | F ve A yatay yüz köşelerinden düzlem Z farkı |
| D39 | H'nin A'ya göre kotu | 5 | ±0.05 | 5.00 | 0.00 | mm | GEÇTİ | H ve A yatay yüz köşelerinden düzlem Z farkı |
| V0 | katı sayısı | 1 | 0 | 1 | 0 | adet | GEÇTİ | part.solids() ile gövde sayımı |
| V1 | hacim | 234707 | ±0.1% | 234707.0 | 0.0 | mm³ | GEÇTİ | part.volume ile BRep katı hacmi |
| V2 | sınır kutusu X | 0..150 | ±0.05 | 0.00..150.00 | 0.00 / 0.00 | mm | GEÇTİ | bounding_box(optimal=True) X alt ve üst uçları |
| V3 | sınır kutusu Y | 0..150 | ±0.05 | 0.00..150.00 | 0.00 / 0.00 | mm | GEÇTİ | bounding_box(optimal=True) Y alt ve üst uçları |
| V4 | sınır kutusu Z | 0..12 | ±0.05 | 0.00..12.00 | 0.00 / 0.00 | mm | GEÇTİ | bounding_box(optimal=True) Z alt ve üst uçları |
| V5 | katı geçerliliği | 1 | 0 | 1 | 0 | adet | GEÇTİ | is_valid, is_manifold, kapalı kabuk ve her kenarda iki ayrı komşu yüz |

Sonuç: 45 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.

## Alt kenar ve kapalı katı

Bir kapalı kabukta 24 düzlem yüz, 65 doğrusal kenar ve 43 köşe ölçüldü. Kenarları yüzlerdeki topolojik kimlikleriyle saydım. Her birinin iki farklı komşu yüzü var. Tek arka yüz Z=0.00 mm düzleminde, alanı 22500.0 mm². Sekiz yatay ön yüzün normali +Z yönünde. Diğer 15 yüzün normalinde Z bileşeni sıfır. Yüzlerde iç sınır bulunmadı.

D6, D34 ve D35 değerlerinin küçük farkları tabloda yuvarlanır. H alt kenarı X=31.001 mm noktasından X=100.00 mm noktasına uzanıyor. Uzunluğu 68.999 mm. Sol eğik kenarın alt ucu (31.001, 0.0009230769230769232) mm. G ve H'nin alt sınırdaki düşey kenarları Y=0.00 mm üzerinde X=31.000 ve X=31.001 mm konumlarında ayrı ayrı Z=7.00–12.00 mm aralığında. Bu iki düşey kenarın ve aradaki kısa yatay kenarın her birini iki yüz paylaşıyor. Arada kalan B yüzünde ek düşey kesit de Z=0.00–7.00 mm boyunca dolu.

| Zincir | Ölçülen toplam (mm) | Karşılık gelen dış boy (mm) |
|---|---:|---:|
| Alt, D5 + D6 + D7 | 149.999 | 150.00 |
| Alt, G + B + H + C | 31.000 + 0.001 + 68.999 + 50.000 = 150.000 | 150.00 |
| Sağ, D8 + D9 + D10 + D11 | 47.00 + 37.00 + 39.00 + 27.00 = 150.00 | 150.00 |
| Üst, D3 + D4 | 150.00 | 150.00 |
| Ara yatay, D3 + D16 + D17 + D26 | 150.00 | 150.00 |
| Sol iç, D12 + D13 + D14 + D11 | 150.00 | 150.00 |

## İzdüşümler ve dolu yükseklikler

A–H yüzlerini D18–D25 düşey kesişimlerinin üst uçlarından seçtim. Her kesişim tek bir kesintisiz doğru parçası verdi. Yatay yüzün CAD alanı doğrudan XY izdüşümüdür. Her hacim katkısını bu alan ile ölçülen dolu Z aralığının uzunluğunu çarparak buldum. Nominal alanı ayrıca [parametre tablosu](PARAM_TABLE.md) köşelerinin ardışık çapraz çarpımları toplamının mutlak değerini ikiye bölerek hesapladım.

| Bölge | Dolu Z (mm) | Nominal alan (mm²) | CAD alanı (mm²) | Hacim katkısı (mm³) |
|---|---:|---:|---:|---:|
| A | 0.00–7.00 | 378.0 | 378.0 | 2646.0 |
| B | 0.00–7.00 | 2430.0 | 2430.0 | 17010.0 |
| C | 0.00–7.00 | 1175.0 | 1175.0 | 8225.0 |
| D | 0.00–9.00 | 3255.0 | 3255.0 | 29295.0 |
| E | 0.00–11.00 | 3213.0 | 3213.0 | 35343.0 |
| F | 0.00–11.00 | 2400.0 | 2400.0 | 26400.0 |
| G | 0.00–12.00 | 4650.0 | 4650.0 | 55800.0 |
| H | 0.00–12.00 | 4999.0 | 4999.0 | 59988.0 |
| **Toplam** | | **22500.0** | **22500.0** | **234707.0** |

| A yüzüne göre kot (mm) | Bölgeler | CAD alanı (mm²) | Hacim katkısı (mm³) |
|---:|---|---:|---:|
| 0.00 | A, B, C | 3983.0 | 27881.0 |
| +2.00 | D | 3255.0 | 29295.0 |
| +4.00 | E, F | 5613.0 | 61743.0 |
| +5.00 | G, H | 9649.0 | 115788.0 |

A, C, E, F ve G yüzlerindeki köşeler nominal koordinatlarla aynı. D yüzünün alt sınırında (122.00, 84.00) mm konumundaki ek köşe aynı doğru üzerinde ve alanı değiştirmiyor. B ve H sınırında H'nin nominal (31.00, 0.00) mm köşesinin yerini iki yeni köşe almış. H'den B'ye geçen küçük üçgenin alanı, ölçülen B alt genişliği × D35 / 2 ile yaklaşık 4.615385 × 10⁻⁷ mm². Dolu kalınlıkların farkı −5.00 mm olduğu için hacim etkisi yaklaşık −2.307692 × 10⁻⁶ mm³.

Yuvarlamadan önce B ve H için sırasıyla 2430.0000004615385 ve 4998.999999538462 mm² ölçüldü. İzdüşümlerin toplamı arka yüz alanına eşit. Bölge hacimlerinin toplamı 234706.9999976923 mm³, çekirdeğin doğrudan ölçtüğü hacim 234706.99999769227 mm³. Aradaki 2.91 × 10⁻¹¹ mm³ fark sayısal hassasiyet düzeyinde.

## Kapsam

Bu doğrulama R1 kaynağını kapsıyor. Başka bir geometri sorunu gözlenmedi. İki eğik boyun paftayla karşılaştırılması bağımsız tasarım incelemesine ayrıldı. STEP ve görseller ayrıca denetlenecek. Ders eşikleri üretim toleransı veya kalıp onayı sağlamaz.
