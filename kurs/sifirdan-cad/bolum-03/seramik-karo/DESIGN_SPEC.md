# DESIGN_SPEC · seramik-karo · r1

- Program: build123d (program kartı draft)
- Model: `seramik-karo-r1.py`
- Tarih: 2026-12-15
- Hazırlayan: spec-writer
- İstek: [REQUEST.md](REQUEST.md)

## 1 · Amaç ve bağlam

Rev C'nin bitmiş yüz planını düzenlenebilir tek katı olarak kurmak ve kabartma yüksekliklerini STEP'te göstermek. Eşleşen bir parça tanımlanmadı. [Kaynak incelemesi](RE_INTAKE.md) ve [P01–P10 parametreleri ile A–H bölge köşeleri](PARAM_TABLE.md) bu şartnamenin parçasıdır.

| İlanın kesin bilgileri | Paftanın tahmini yerleşimi | R1 ders kabulü |
|---|---|---|
| Dış sınır 150 × 150 mm, kalınlık 7–12 mm, kabartmalı 3B STEP. | İç düz ölçüler fotoğraftan tam mm'ye yuvarlanmıştır. Sınırlar nominal yüz kesişimleridir. | Yazılı ölçüler esas alınır. Düz arka yüz Z=0, en ince yer 7 mm, en kalın yer 12 mm. Yan yüzler düşey ve kenarlar keskindir. |

Paftanın **0 kotu** görünen en alçak ön yüzü tanımlar. Bu yüzün altında 7 mm dolu malzeme vardır. Yazılı 0, +2, +4, +5 mm bağıl kotları arkadan sırasıyla 7, 9, 11, 12 mm kalınlık gerektirir. Fotoğraf yalnızca görsel referanstır.

## 2 · Gereksinimler

| id | gereksinim | nasıl kontrol edilir | kaynak |
|---|---|---|---|
| R1 | Düzenlenebilir build123d kaynağı, düz arka yüzlü tek geçerli katı ve doğru dış ölçü | Kaynağı yeniden çalıştır. D1–D2 ve V0–V5 ölç. Alt yüzün bütünlüğünü ve (31,0) yakınında kenarların iki yüzle paylaşımını denetle. | REQUEST, ilan, P01–P02 |
| R2 | Rev C yerleşimi, bağımsız uçlarla kurulan eğik bant ve yazılı ölçü zincirleri | D3–D17, D26–D35 ve A–H köşelerini denetle. Alt ve sağ zincirleri ayrı ayrı dış boyla karşılaştır. | Rev C, P04–P10 |
| R3 | Sekiz dolu bölge, dört kot, düz teraslar ve keskin düşey geçişler | D18–D25 ile her bölgedeki dolu Z aralığını, D36–D39 ile bağıl kotları ölç. Kesitlerde delik veya eğim, yüzlerde yuvarlatma ara. | P02–P03, ders kapsamı |
| R4 | CAD öncesi ayrı alanlar, kot başına alan ve hacim, tek sayım | §5 hesabını bölge köşeleriyle karşılaştır. Yatay üst yüzlerin izdüşümlerini kotlara göre topla. Farkları açıkla ve V1 ile hacmi sınamaya al. | REQUEST, PARAM_TABLE |
| R5 | İki eğik boy yalnız bağımsız kaynak kontrolünde kullanılacak | İnceleyen, Rev C'yi yeniden açıp K1 ve K2'nin karşılık gelen gerçek üst kenarlarını ayrı ayrı ölçer. Her fark ±0.10 mm içinde olmalı. DEVIATION_R1.md içinde uçları, boyları ve farkları kaydeder. | RE_INTAKE, ders kapsamı |
| R6 | Tek geçerli katı içeren STEP ve eğitim görünüşleri | Teslimde §6 koşullarını ve bağımsız çıktı incelemesini ara. Tasarım incelemesinde kaynak ile istenen teslim koşullarının tutarlılığını denetle. | REQUEST, ders kapsamı |
| R7 | Türkçe kayıt, teyit listesi ve kapsam sınırları | Kaynakların ayrımı, yollar ve §8 konuları bildirilsin. Yerel reverse akışı, step ve views kayıtları READY ile tamamlansın. Harici gönderim, kalıp ve seri üretim onayı kapsam dışı. | REQUEST, RE_INTAKE |

## 3 · Orijin ve eksenler

Uzunluklar mm, alanlar mm², hacimler mm³. Sağ el sisteminde orijin planın sol alt köşesinin düz arka yüze izdüşümüdür. X sağa, Y yukarı, Z ön yüze doğrudur. Üstten bakış +Z'den −Z'ye. Arka düzlem Z=0. Pafta etiketi 1:1, ölçüler yazılı değerlerden alınır.

## 4 · Boyut tablosu

P kodları [parametre tablosundaki](PARAM_TABLE.md) kaynaklara karşılık gelir. Toleransların tamamı [dersin sayısal kabul kurallarından](girdi/04-ders/kapsam.md) gelir. Türetilmiş ölçüler bağımsız sürücü yapılmaz. A–H harfleri ön yüz bölgeleridir. D18–D25'te verilen (X,Y) noktaları bölge içi örneklerdir. Düşey doğrunun katıyla kesişimini alt ve üst uçlardan ölçün. Aynı kontrolü karşılık gelen yüzlerden de yapabilirsiniz.

| id | özellik | nominal | tolerans | birim | nasıl ölçülür | parametre | kaynak |
|---|---|---|---|---|---|---|---|
| D1 | Dış genişlik X | 150 | ±0.05 | mm | X dış düzlemleri arası | width | P01 |
| D2 | Dış boy Y | 150 | ±0.05 | mm | Y dış düzlemleri arası | depth | P01 |
| D3 | Üstte G genişliği | 31 | ±0.05 | mm | Üst sınırda soldan G/E ayrımına ΔX | strip_w | P04 |
| D4 | E genişliği | 119 | ±0.05 | mm | E üst kenarı ΔX | width − strip_w | P04 |
| D5 | Altta G genişliği | 31 | ±0.05 | mm | Sol sınırdan G iç kenarının alt ucuna ΔX | strip_w | P05 |
| D6 | Altta H genişliği | 69 | ±0.05 | mm | Bandın iki alt başlangıcı arasında ΔX | band_base | P05 |
| D7 | Altta C genişliği | 50 | ±0.05 | mm | C alt kenarı ΔX | width − strip_w − band_base | P05 |
| D8 | Sağda C yüksekliği | 47 | ±0.05 | mm | C sağ kenarı ΔY | triangle_h | P06 |
| D9 | Sağda H yüksekliği | 37 | ±0.05 | mm | H sağ kenarı ΔY | band_h | P06 |
| D10 | Sağda D yüksekliği | 39 | ±0.05 | mm | D sağ kenarı ΔY | top_y − band_y | P06 |
| D11 | Sağda E yüksekliği | 27 | ±0.05 | mm | E sağ kenarı ΔY | top_h | P06 |
| D12 | Alttan F tabanına | 55 | ±0.05 | mm | Dış alt kenardan F alt kenarına ΔY | block_y | P07 |
| D13 | F yüksekliği | 50 | ±0.05 | mm | F sol kenarı ΔY | block_h | P07 |
| D14 | A yüksekliği | 18 | ±0.05 | mm | E altı ile F üstü arasında ΔY | top_y − block_top | P07 |
| D15 | A genişliği | 21 | ±0.05 | mm | A üst kenarı ΔX | recess_w | P08 |
| D16 | F genişliği | 48 | ±0.05 | mm | F alt kenarı ΔX | block_w | P09 |
| D17 | F sağından H üst sol ucuna | 43 | ±0.05 | mm | B üst kenarı ΔX | band_x − block_right | P10 |
| D18 | A küçük girinti kalınlığı | 7 | ±0.05 | mm | (40,114) dolu ΔZ | base | P02–P03 |
| D19 | B orta alt girinti kalınlığı | 7 | ±0.05 | mm | (45,35) dolu ΔZ | base | P02–P03 |
| D20 | C sağ alt üçgen kalınlığı | 7 | ±0.05 | mm | (140,15) dolu ΔZ | base | P02–P03 |
| D21 | D basamaklı bölge kalınlığı | 9 | ±0.05 | mm | (110,100) dolu ΔZ | base + low | P02–P03 |
| D22 | E üst kuşak kalınlığı | 11 | ±0.05 | mm | (90,135) dolu ΔZ | base + mid | P02–P03 |
| D23 | F orta dikdörtgen kalınlığı | 11 | ±0.05 | mm | (50,75) dolu ΔZ | base + mid | P02–P03 |
| D24 | G sol şerit kalınlığı | 12 | ±0.05 | mm | (15,75) dolu ΔZ | base + high | P02–P03 |
| D25 | H eğik bant kalınlığı | 12 | ±0.05 | mm | (100,40) dolu ΔZ | base + high | P02–P03 |
| D26 | H üst kenar genişliği | 28 | ±0.05 | mm | H üst kenarı ΔX | band_top_w | P10 |
| D27 | A sağ kenarı X | 52 | ±0.05 | mm | A/D ayrımının X konumu | strip_w + recess_w | P04, P08 |
| D28 | F sağ kenarı X | 79 | ±0.05 | mm | F sağ sınırının X konumu | block_right | P04, P09 |
| D29 | H üst sol X | 122 | ±0.05 | mm | H eğik sol kenarının üst uç X değeri | band_x | P01, P10 |
| D30 | H alt sağ X | 100 | ±0.05 | mm | H eğik sağ kenarının alt uç X değeri | strip_w + band_base | P05 |
| D31 | H üst sol Y | 84 | ±0.05 | mm | H eğik sol kenarının üst uç Y değeri | band_y | P06 |
| D32 | F üst kenarı Y | 105 | ±0.05 | mm | F üst yatay kenarının Y konumu | block_top | P07 |
| D33 | E alt kenarı Y | 123 | ±0.05 | mm | E alt yatay kenarının Y konumu | top_y | P01, P06 |
| D34 | H alt sol X | 31 | ±0.05 | mm | H eğik sol kenarının alt uç X değeri | strip_w | P05 |
| D35 | H alt sol Y | 0 | ±0.05 | mm | H eğik sol kenarının alt uç Y değeri | origin_y | P05 |
| D36 | C'nin A'ya göre kotu | 0 | ±0.05 | mm | C ve A üst düzlemleri Z farkı | base − base | P03 |
| D37 | D'nin A'ya göre kotu | 2 | ±0.05 | mm | D ve A üst düzlemleri Z farkı | low | P03 |
| D38 | F'nin A'ya göre kotu | 4 | ±0.05 | mm | F ve A üst düzlemleri Z farkı | mid | P03 |
| D39 | H'nin A'ya göre kotu | 5 | ±0.05 | mm | H ve A üst düzlemleri Z farkı | high | P03 |

Alt sıra D5 + D6 + D7 = 31 + 69 + 50 = 150 mm. Sağ sıra D8 + D9 + D10 + D11 = 47 + 37 + 39 + 27 = 150 mm. Üst sıra D3 + D4 = 150 mm. Ara yatay sıra D3 + D16 + D17 + D26 = 150 mm. Sol iç sıra D12 + D13 + D14 + D11 = 150 mm.

H'nin eğik kenarları (31,0) → (122,84) ve (100,0) → (150,47) uç çiftleriyle tanımlanır. Paralellik ve 45° koşulu yoktur. K1 ve K2 değerleri model parametresi olarak kullanılamaz. Önce tam nominal birleşimi dene. G ve H'nin (31,0) konumunda tek dik kenar boyunca teması geçerliliği bozarsa yalnız bu teması, ders eşiklerini koruyan mümkün olan en küçük yerel düzeltmeyle çöz. İlk sınamayı, gerçek uçları ve değişimin alan ile hacme etkisini MODEL_LOG.md içinde bildir. Nominal karşılaştırma değerlerini değiştirme.

## 5 · Beklenen değerler (CAD öncesi hesap)

| id | büyüklük | beklenen | tolerans | birim | nasıl ölçülür |
|---|---|---|---|---|---|
| V0 | katı sayısı | 1 | 0 | adet | Katıları say |
| V1 | hacim | 234707 | ±0.1% | mm³ | CAD çekirdeğinin katı hacmi |
| V2 | sınır kutusu X | 0..150 | ±0.05 | mm | xmin ve xmax |
| V3 | sınır kutusu Y | 0..150 | ±0.05 | mm | ymin ve ymax |
| V4 | sınır kutusu Z | 0..12 | ±0.05 | mm | zmin ve zmax |
| V5 | katı geçerliliği | 1 | 0 | adet | Tüm katılar geçerliyse 1, aksi halde 0. Kapalılığı ve kenar komşuluklarını denetle. |

| Bölge | İzdüşüm hesabı (mm²) | Alan (mm²) | Kalınlık (mm) | Hacim (mm³) |
|---|---|---:|---:|---:|
| A | 21 × 18 | 378 | 7 | 2646 |
| B | 91 × 84 / 2 − 48 × (84 − 55) | 2430 | 7 | 17010 |
| C | 50 × 47 / 2 | 1175 | 7 | 8225 |
| D | 98 × 18 + 71 × 21 | 3255 | 9 | 29295 |
| E | 119 × 27 | 3213 | 11 | 35343 |
| F | 48 × 50 | 2400 | 11 | 26400 |
| G | 31 × 150 | 4650 | 12 | 55800 |
| H | 119 × 84 − 91 × 84 / 2 − 50 × 47 / 2 | 4999 | 12 | 59988 |
| **Toplam** | **150 × 150** | **22500** | | **234707** |

B'nin üçgeninden F ile örtüşen dikdörtgen bir kez çıkarıldı. 0, +2, +4, +5 kotlarının alanları sırasıyla 3983, 3255, 5613, 9649 mm², taban dahil hacimleri 27881, 29295, 61743, 115788 mm³. İkinci hesap tam taban ve kabartmaları toplar.

**V1 = 22500 × 7 + 3255 × 2 + 5613 × 4 + 9649 × 5 = 234707 mm³.** X ve Y, orijinden dış boylara uzanır. Z'nin uçları 0 ve 7 + 5 = 12 mm'dir.

## 6 · Malzeme, teslim ve kapsam

Seramik bitmiş yüz geometrisi esas alınır. Sır, pişme payı, radyüs, kalıp açısı ve arka kanal modellenmez. İmalat toleransı belirtilmemiştir. Sayısal kontroller yalnız nominal Rev C rekonstrüksiyonuna uygulanır.

- Kaynak `seramik-karo-r1.py` ve çıktı `seramik-karo-r1.step`. Başlıktan AP214 veya AP242 ve dosyadan mm birimini doğrula. PMI gerekmez.
- STEP'i yeni build123d oturumunda aç. Geçerliliği, katı sayısını (fark 0), hacmi (kaynağa göre ±0.1%), eksenlerin iki ucunu ve dört kalınlık dahil kontrol ölçülerini (kaynağa göre ±0.01 mm) karşılaştır. Çıktı inceleyicisi kendi ölçümlerini alsın.
- Ön, üst, sağ ve izometrik PNG'ler, inceleme için X/Y/Z kesitleri ve dört kotu gösteren kesit hazırla. Örneğin X=110 mm düzlemindeki kesit C, H, B, D ve E bölgelerinden geçer. Görselleri VIEWS.md içinde listele.

## 7 · İlgili bilgi kartları

Bilgi dizininde bu nominal yüz planına uygulanacak ek standart ölçü yok. Tüm hedefler proje girdilerinden ve gösterilen hesaplardan gelir.

## 8 · Açık sorular

| id | soru | cevap gelmezse varsayım | kritik mi |
|---|---|---|---|
| Q1 | İlan sahibi nihai iç yerleşimi ve köşe birleşimini nasıl tanımlıyor? | R1 için yazılı nominal zincirler, varsa belgelenmiş yerel sapma | hayır |
| Q2 | Arka yüz, gövde kalınlığı ve 7–12 mm aralığının referansı nedir? | R1 için düz arka yüz ve bitmiş minimum ile maksimum | hayır |
| Q3 | Kenar profilleri, radyüsler ve çekme açısı nedir? | R1 için keskin geçiş ve düşey yanlar | hayır |
| Q4 | İmalat toleransları, sır ve pişme payları nelerdir? | Üretim teyidine bırakılır | hayır |

## 9 · Değişiklik geçmişi

| tarih | revizyon | değişiklik |
|---|---|---|
| 2026-12-15 | r1 | Rev C ve ders kapsamıyla ilk şartname. İki eğik ölçü bağımsız incelemeye ayrıldı. |
