# VERIFY · opus56-mechanical-automation · r1

- Program: SolidCraft 0.59.0 (program kartı durumu: draft)
- Model: opus56-mechanical-automation-r1.sc (sha256 e56e6114e0df4289…, ölçümden önce ve sonra aynı)
- Şartname: DESIGN_SPEC.md (r1, 2026-12-22)
- Tarih: 2026-12-22
- Hazırlayan: verifier (modeli kuran oturumdan ayrı)
- Araç: `solidcraft-cli run`, salt okunur; dosya kaydedilmedi. Komutlar: `joint.drive`, `joint.list`, `inspect.measure`, `model.faces`, `component.list`, `document.inspect`, `inspect.interference`, `inspect.clearance`.
- Sürüş: yalnız `J_ana`. İlk tur 205 konum (2° adım, θ=96..122 arası 1° adım ve şartnamedeki özel açılar). Ayrıca 0..2160° yürüyüşü, 151 konum. En büyük adım 20°. Hiçbir sürüşte hata, çelişki ya da döngü durması yok.

## Ölçüm tablosu

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | Cenevre merkez mesafesi | 100.00 | ±0.10 | 100.00 | 0.00 | mm | GEÇTİ | model.faces: Tabla_mili ve Dik_mil silindir eksenlerinin XY uzaklığı |
| D2 | pim (makara) merkez yarıçapı | 50.00 | ±0.10 | 50.00 | 0.00 | mm | GEÇTİ | model.faces: Cenevre_makarasi ve Dik_mil silindir eksenlerinin XY uzaklığı (θ=0) |
| D3 | Cenevre makara çapı | 16.00 | ±0.10 | 16.00 | 0.00 | mm | GEÇTİ | model.faces: Cenevre_makarasi dış silindir yarıçapı x 2 |
| D4 | yarık genişliği | 16.10 | ±0.10 | 16.10 | 0.00 | mm | GEÇTİ | model.faces: Cenevre_carki yarık yan düzlemlerinin normal boyunca uzaklığı; 6 yarık 16.100000..16.100000 |
| D5 | tablo indeks açısı | 60.00 | ±0.10 | 60.00 | 0.00 | ° | GEÇTİ | Yuva ağırlık merkezinin tabla ekseni çevresindeki açısı, θ=360 eksi θ=0 (joint.drive ile yürüyerek; sonraki 5 turda da 60.000000) |
| D6 | duruşta tabla sapması | 0.00 | ±0.10 | 0.00 | 0.00 | ° | GEÇTİ | Yuva merkez açısının en büyük eksi en küçük değeri, θ=121..359 arası 128 konum; 60°'den en büyük sapma 0.000505° |
| D7 | istasyon çember çapı | 200.00 | ±0.10 | 200.00 | 0.00 | mm | GEÇTİ | model.faces: karşılıklı yuva deliği (R20.05) eksenleri arası uzaklık; 3 çift 200.000000..200.000000 |
| D8 | istasyon sayısı | 6 | 0 | 6 | 0 | adet | GEÇTİ | inspect.measure: Yuva gövdeleri sayıldı; merkezleri 60° aralıklı ve tabla ile rijit dönüyor |
| D9 | robot dikey strok | 50.00 | ±0.10 | 50.00 | 0.00 | mm | GEÇTİ | inspect.measure: Kolon ağırlık merkezi Z, θ=75 eksi θ=0 |
| D10 | robot dönüşü | 90.00 | ±0.10 | 90.00 | 0.00 | ° | GEÇTİ | Robot_kolu ağırlık merkezinin kolon ekseni çevresindeki açısı, θ=0 ve θ=130 farkının büyüklüğü (yön: saat yönü) |
| D11 | alma ve bırakma arası yatay mesafe | 160.00 | ±0.10 | 160.00 | 0.00 | mm | GEÇTİ | inspect.measure: alma istasyonundaki parça merkezi ile robotun taşıdığı parçanın θ=162 (çene açılmadan önce) merkezi arası XY uzaklığı |
| D12 | çene başına açılma | 5.00 | ±0.10 | 5.00 | 0.00 | mm | GEÇTİ | çene ağırlık merkezinin kol eksen takımındaki yanal yer değişimi, θ=140 ile θ=176; çene 1 5.000351, çene 2 5.000351 |
| D13 | koç toplam strok | 35.00 | ±0.10 | 35.00 | 0.00 | mm | GEÇTİ | inspect.measure: Koc ağırlık merkezi Z, θ=0 eksi θ=255 |
| D14 | koç ucu alt konum Z | 400.00 | ±0.10 | 400.00 | 0.00 | mm | GEÇTİ | inspect.measure: Koc_ucu sınır kutusu zmin (alt yüz düzlem), θ=255 |
| D15 | toggle kol boyu | 55.00 | ±0.10 | 55.00 | 0.00 | mm | GEÇTİ | model.faces: Ust_toggle_kolu delik eksenleri arası; Alt_toggle_kolu 55.000000 |
| D16 | alt konumda toggle açısı | 3.00 | ±0.10 | 3.00 | 0.00 | ° | GEÇTİ | model.faces: θ=255'te Ust_toggle_kolu delik eksenlerini birleştiren doğrunun düşeyle açısı; alt kol 2.999803° |
| D17 | magazindeki parça | 8 | +4/0 | 8 | 0 | adet | GEÇTİ | θ=0'da kule ekseninde (213.137, -177.137) duran ve gorunen(0) içinde olan IP_is_parcasi gövdeleri sayıldı; merkez Z 390..530, adım 20 |
| D18 | ayırıcı kızak stroku | 65.00 | ±0.10 | 65.01 | 0.01 | mm | GEÇTİ | inspect.measure: Parca_surgusu ağırlık merkezi Y, 1 turda 205 konumun en büyük eksi en küçük değeri |
| D19 | tahliye kaldırma stroku | 39.50 | ±0.10 | 39.51 | 0.01 | mm | GEÇTİ | inspect.measure: Kaldirici_mili ağırlık merkezi Z, 1 turda 205 konumun en büyük eksi en küçük değeri |
| D20 | tahliye itme stroku | 62.00 | ±0.10 | 62.01 | 0.01 | mm | GEÇTİ | inspect.measure: Itici_arabasi ağırlık merkezi Y, 1 turda 205 konumun en büyük eksi en küçük değeri |
| D21 | tabla dönerken inen parça altı ile yuva üstü arası | 20.00 | +60/0 | 22.35 | 2.35 | mm | GEÇTİ | taşınan parça zmin eksi Yuva zmax (390); θ=98..120 arası 1° adımla 23 konumun en küçüğü, θ=120 |
| D22 | tabla açısının kurama göre sapması | 0.00 | ±0.10 | 0.00 | 0.00 | ° | GEÇTİ | ölçülen Yuva açısı ile dış Cenevre kuramı (C=100, r=50, faz 0.137°) arasındaki en büyük mutlak fark; 1. turda 205 konum (74'ü indekslemede), 0..2160° yürüyüşünde 151 konum |
| V0 | iş parçası bileşenindeki katı sayısı | 1 | 0 | 1 | 0 | adet | GEÇTİ | component.list: IP_is_parcasi bileşeninde 1 gövde; inspect.measure kernel shells=1, closed=true |
| V1 | iş parçası hacmi (Ø40/Ø20 x 20) | 18849.56 | ±0.5% | 18849.6 | 0.0 | mm³ | GEÇTİ | inspect.measure volume_mm3, tek örnek; 19 kopyanın hepsi aynı |
| V2 | zarf X (sınır 800) | -300.00..330.00 | ±1.0 | -300.00..330.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure: 511 gövdenin sınır kutusu, 1 turda 205 konum; uçlar Dikme ve Ust_tabla |
| V3 | zarf Y (sınır 600) | -290.00..290.00 | ±1.0 | -290.00..290.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure: 511 gövdenin sınır kutusu, 1 turda 205 konum; uçlar Acil_stop_butonu ve Ust_tabla |
| V4 | zarf Z (sınır 700) | 0.00..690.00 | ±1.0 | 0.00..690.00 | 0.00 / 0.00 | mm | GEÇTİ | inspect.measure: 511 gövdenin sınır kutusu, 1 turda 205 konum; uçlar Ayak ve PC_ust |
| V5 | montaj geçerliliği (1 = bütün katılar kapalı, hatalı özellik ve eklem yok) | 1 | 0 | 1 | 0 | adet | GEÇTİ | inspect.measure: 511 gövdenin hepsi closed=true (205 konum); document.inspect: 1475 özellikte hata 0 (Dikme_ic özelliğinde 1 uyarı var); joint.list: 54 eklemde errors, conflicts, floating boş |

Sonuç: 28 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.

Ham değerler `measured-r1.json` içindedir; tablo gösterim için yuvarlar, karar ham farkla verilir.

## Satırların kapsamı

- **D5, D6, D22 pim temasını kanıtlamaz.** Modelde tabla, `J_dikey` ile `J_tabla` arasındaki kam eğrisi bağlantısıyla ve `J_tasiyici` oranıyla döner. Üç satır bu bağlantının Cenevre yasasına uyduğunu gösterir. Pim, yarık ve kilit yüzeyi aşağıda ayrıca ölçüldü.
- **D8, D17 ve V0 sayımdır.** Montajda iş parçasının 19 kopyası vardır. D17 sayımı, hangi kopyanın görünür olduğunu `araclar/gorunum.py` hesabından alır; kopyaların kule eksenindeki yerleri ölçüldü.
- **D21:** en küçük değer aralığın son açısında, θ=120'de (22.35). Tabla θ=120.137'de durur; θ=121'de aralık 20.62'dir.
- **V2..V4** gizli kopyaları da içeren 511 gövdeyle ölçüldü. Yalnız görünen gövdelerle sonuç aynıdır.
- **V5** uyarıları hata saymaz. Tek uyarı `Dikme_ic` özelliğindedir: "the cut leaves a closed cavity inside Dikme". Son gövdede bir kabuk ve iki silindir yüzü var; boşluğun sonraki cıvata delikleriyle açıldığı sonucunu bundan çıkardım, kesit almadım.

## Ek ölçümler (şartname satırı değil)

Cenevre açıklıkları, `inspect.clearance`, 15 açı (θ = 0, 5, 20, 35, 50, 60.137, 70, 85, 100, 115, 125, 180, 240, 300, 350), örtüşme yok:

| çift | durum | ölçülen aralık (mm) |
|---|---|---|
| Cenevre_makarasi, Cenevre_carki | pim yarıkta, θ=5..115 | 0.0495..0.0498 |
| Surucu_disk, Cenevre_carki | kilitte, θ=125..350 | 0.0995..0.0999 |

Çakışma örneği, `inspect.interference`, görünen bütün gövdeler, 16 açı (θ = 0, 5, 30, 60.137, 90, 115, 125, 150, 176, 200, 230, 245, 255, 280, 310, 345). Hesaplanamayan çift yok. Bu bir örnektir, R13'ün 2° taramasının yerine geçmez.

| çift | en büyük hacim (mm³) | θ |
|---|---|---|
| robottaki parça, Yuva:6 | 1.4457 | 150 |
| robottaki parça, Magazin_yatagi | 0.6876 | 345 |
| koçtaki burç, yuvadaki parça | 0.2305 | 245 |
| zımbadaki burç, yuvadaki parça | 0.0577 | 255 |
| bıçaktaki parça, Kaldirici_basi | 0.0535 | 200 |
| öteki kayıtların hepsi (makara ile kam teğetleri dahil) | 0.0121 ve altı | |

İlk iki kayıtta taşınan parçanın altı θ=150'de Z 379.9980, θ=344'te 379.9992 ölçüldü; dayama yüzü 380'dir. Örtüşme derinliği 0.002 mm'nin altındadır.

## Görülen başka sorunlar

1. **İlk tur çakışma taraması r1 dosyasında yapılmamış.** `MODEL_LOG.md` taramanın a70 dosyasında yapıldığını, sonra mandal bilyası ve yayının değiştiğini yazıyor. `raporlar/CAKISMA_RAPORU.md` 15.525 mm³ kaydını da eski dosyadan listeliyor. Yukarıdaki 16 açı r1 dosyasındadır ve bu çift çıkmadı. R13 kararı için inceleyici eşdeğerlik kanıtına bakmalı.
2. **`raporlar/KINEMATIK_TABLO.md` modeli yanlış sınıflıyor.** Tablo, kol ile kızak, toggle ve eğik yarıklı çene hareketlerini "bağlantı oranıyla" (`joint.motion_link` / `joint.gear`) sayıyor. Modeldeki 16 bağlantının hiçbiri bunlara ait değil: 9 işlevsel kam, 1 Cenevre eğrisi, 2 dişli, 1 kremayer ve 3 oran var. Bu hareketler `pin_slot` ve `revolute` eklemlerle kapanan zincirlerden geliyor.

## Üretici ölçümleriyle karşılaştırma

`raporlar/olcum_modelleyen.json` ve `raporlar/zarf_olcumu.json`, `measured-r1.json` yazıldıktan sonra açıldı; ölçümlerim değiştirilmedi. 28 satırın kararı aynı. 0.001'i aşan farklar:

| id | bu ölçüm | üretici | fark | olası neden |
|---|---|---|---|---|
| D19 | 39.5070 | 39.5006 | 0.0064 | 205 konuma karşı 37 konum; uçlar farklı açılarda yakalanıyor |
| D20 | 62.0095 | 62.0001 | 0.0094 | aynı |

D11 farkı 0.0005 mm'dir (159.9999 ve 160.0004); üretici bırakma noktasını θ=130'da, bu ölçüm θ=162'de aldı. D6'yı üretici işaretli yazmış (-0.0003), büyüklük aynıdır.

## Ölçülmeyenler

Bu rapor yalnız D ve V satırlarını kapsar. Kam basınç açısı, kuvvet, tork, dayanım, parametre testi (R10), 2° çakışma taraması (R13), STEP ve görseller ölçülmedi.
