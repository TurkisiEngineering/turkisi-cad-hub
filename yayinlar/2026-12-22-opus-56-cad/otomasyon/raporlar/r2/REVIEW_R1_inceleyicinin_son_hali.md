KARAR: REVISE (tur 1 / 3)

# REVIEW · opus56-mechanical-automation · r2

- Program: SolidCraft (program kartı durumu: draft), `solidcraft-cli` 0.59.0
- Model: opus56-mechanical-automation-r2.sc (sha256 ilk 16: c7b38a5aab43c5de, inceleme sonunda aynı)
- Şartname: DESIGN_SPEC.md (r1, 2026-12-22)
- Tarih: 2026-12-22
- Hazırlayan: design-reviewer

Özet: 28 D ve V satırının hepsi bağımsız ölçümde geçti. Model sağlam, tek girdiyle altı çevrim dönüyor ve 40 mm parçayla izinsiz çakışma yok.
Karar yine de REVISE, çünkü beş istasyon işlevi modelde ya da şartnamede karşılanmıyor (RV1-01 … RV1-05). Bu işlevlerin hiçbiri D ve V satırlarında sınanmıyor.

Yöntem: bütün ölçümler modelin inceleyici kopyasında, salt okunur yapıldı. Tek sürülen eklem `J_ana`, adım en çok 24°. Üretici raporları ve VERIFY_R2.md, `rechecked-r2.json` yazıldıktan sonra açıldı. Sonradan yalnız yuvarlama kaldırıldı, ölçüm değişmedi.

## Yeniden ölçüm tablosu

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | Cenevre merkez mesafesi | 100.00 | ±0.10 | 100.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Tabla_mili ve Dik_mil silindir eksenleri arası XY uzaklığı, θ=0 |
| D2 | pim (makara) merkez yarıçapı | 50.00 | ±0.10 | 50.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Cenevre_makarasi ekseni ile Dik_mil ekseni arası XY uzaklığı, θ=0 |
| D3 | Cenevre makara çapı | 16.00 | ±0.10 | 16.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Cenevre_makarasi dış silindirinin iki katı yarıçapı |
| D4 | yarık genişliği | 16.10 | ±0.10 | 16.10 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Cenevre_carki karşılıklı yarık yüzleri 4 ve 5 arası normal uzaklık; altı yarığın hepsi 16.10 |
| D5 | tablo indeks açısı | 60.00 | ±0.10 | 60.00 | 0.00 | ° | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Doner_tabla_plakasi yuva deliği ekseninin azimutu, θ=0 ve θ=360 farkı |
| D6 | duruşta tabla sapması | 0.00 | ±0.10 | 0.00 | 0.00 | ° | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; component.list dönüşüm matrisinden tabla açısı; θ=122..358 arası 2° adımla 119 konumda en büyük eksi en küçük |
| D7 | istasyon çember çapı | 200.00 | ±0.10 | 200.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Doner_tabla_plakasi karşılıklı yuva delik eksenleri arası uzaklık |
| D8 | istasyon sayısı | 6 | 0 | 6 | 0 | adet | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; inspect.measure gövde listesinde Yuva gövdelerinin sayımı |
| D9 | robot dikey strok | 50.00 | ±0.10 | 50.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Kolon üst yüzü Z farkı, θ=0 ve θ=75 |
| D10 | robot dönüşü | 90.00 | ±0.10 | 90.00 | 0.00 | ° | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Kolon düz yüz normalinin düşey eksen etrafında dönmesi, θ=0 ve θ=130 (yön eksi Z) |
| D11 | alma ve bırakma arası yatay mesafe | 160.00 | ±0.10 | 160.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces robotun taşıdığı parçanın ekseni, θ=0 ile θ=152 arası XY uzaklığı |
| D12 | çene başına açılma | 5.00 | ±0.10 | 5.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces iki çenenin parça tarafı yüzünün yer değişimi, θ=140 ve θ=176; 5.0000 ve 5.0007 ölçüldü, küçüğü yazıldı |
| D13 | koç toplam strok | 35.00 | ±0.10 | 35.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Koc_ucu alt yüzü Z farkı, θ=0 ve θ=255 |
| D14 | koç ucu alt konum Z | 400.00 | ±0.10 | 400.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Koc_ucu alt yüzünün Z konumu, θ=255 |
| D15 | toggle kol boyu | 55.00 | ±0.10 | 55.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Ust_toggle_kolu mafsal delik eksenleri arası uzaklık; Alt_toggle_kolu da 55.0000 |
| D16 | alt konumda toggle açısı | 3.00 | ±0.10 | 3.00 | 0.00 | ° | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Alt_toggle_kolu mafsal eksenlerini birleştiren doğrunun düşeyle açısı, θ=255; üst kolda da aynı |
| D17 | magazindeki parça | 8 | +4/0 | 8 | 0 | adet | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; component.list kule parça kopyalarının sayımı (kule_p0..kule_p7), kesit görüntüsüyle doğrulandı |
| D18 | ayırıcı kızak stroku | 65.00 | ±0.10 | 65.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Parca_surgusu ön yüzünün Y farkı, θ=0 ve θ=162 |
| D19 | tahliye kaldırma stroku | 39.50 | ±0.10 | 39.50 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Kaldirici_basi üst yüzünün Z farkı, θ=0 ve θ=184 |
| D20 | tahliye itme stroku | 62.00 | ±0.10 | 62.00 | 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; model.faces Tahliye_bicagi yüzünün Y farkı, θ=0 ve θ=250 |
| D21 | tabla dönerken inen parça altı ile yuva üstü arası | 20.00 | +60/0 | 22.35 | 2.35 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; inspect.clearance robotun taşıdığı parça ile altı Yuva ve tabla plakası arası, θ=98..120 arası 2° adımla; en küçük değer θ=120 konumunda (θ=98: 40.00) |
| D22 | tabla açısının kurama göre sapması | 0.00 | ±0.10 | 0.00 | 0.00 | ° | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; component.list tabla açısı ile inceleyicinin yeniden yazdığı Cenevre bağıntısı arasındaki en büyük mutlak fark; 325 konum, 0..2160° arası |
| V0 | iş parçası bileşenindeki katı sayısı | 1 | 0 | 1 | 0 | adet | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; inspect.measure, IP_is_parcasi bileşenindeki katı sayısı |
| V1 | iş parçası hacmi (Ø40/Ø20 x 20) | 18849.56 | ±0.5% | 18849.6 | 0.0 | mm³ | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; inspect.measure, IP_is_parcasi tek örnek hacmi |
| V2 | zarf X (sınır 800) | -300.00..330.00 | ±1.0 | -300.00..330.00 | 0.00 / 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; inspect.measure gövde sınır kutularının birleşimi, θ=0..360 arası 15° adımla 25 konum |
| V3 | zarf Y (sınır 600) | -290.00..290.00 | ±1.0 | -290.00..290.00 | 0.00 / 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; inspect.measure gövde sınır kutularının birleşimi, θ=0..360 arası 15° adımla 25 konum |
| V4 | zarf Z (sınır 700) | 0.00..690.00 | ±1.0 | 0.00..690.00 | 0.00 / 0.00 | mm | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; inspect.measure gövde sınır kutularının birleşimi, θ=0..360 arası 15° adımla 25 konum |
| V5 | montaj geçerliliği (1 = bütün katılar kapalı, hatalı özellik ve eklem yok) | 1 | 0 | 1 | 0 | adet | GEÇTİ | solidcraft-cli 0.59.0, modelin inceleyici kopyası; inspect.measure 664 gövdenin 664'ü kapalı; joint.list 0 hata ve 0 çelişki; zaman çizgisinde 1710 özellik, 0 hata, 1 uyarı (Dikme_ic kapalı boşluk) |

Sonuç: 28 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.

Görünümler (hepsi bu incelemede üretildi ve açılıp bakıldı):

- views/opus56-mechanical-automation-r2-izo.png: izometrik, θ=0
- views/opus56-mechanical-automation-r2-kesit-x50.png: S6 kaldırıcı ve oluk, θ=202
- views/opus56-mechanical-automation-r2-kesit-x-50.png: S3 burç kanalı ve zımba, θ=198
- views/opus56-mechanical-automation-r2-kesit-x-50-s5.png: S5 probu alt konumda, θ=255
- views/opus56-mechanical-automation-r2-kesit-x-100.png: S4 koç, yuva ve örs, θ=255

Hazır kesitlere de bakıldı: `-kesit-x0`, `-kesit-y0`, `-kesit-z250`. Değiştirilmediler.

## Bulgular

| id | önem | ilgili | konum | beklenen | ölçülen | yöntem | sorumlu | tekrar testi |
|---|---|---|---|---|---|---|---|---|
| RV1-01 | büyük | R2, R3, D6 | S1 yuvası ve Cenevre kilidi, θ=121..155 | Robot parçayı bırakırken tabla ±0.10° içinde kilitli; yuva kalan hatayı yakalar | Parça yuva ağzına θ≈133'te girer. O anda kilit payı +0.07° / -0.25°, R100'de yaklaşık 0.44 mm. Yuva radyal boşluğu 0.05 mm, yuva ağzında pah yok (Ø40.10 delik Z 380'den 390'a düz silindir). Mandal bilyası geri çekilmiş çizili, tutma torku denenmemiş | Ölçülen yüzlerden iki boyutlu serbest dönme hesabı; `model.faces` | cad-modeler; ölçüt satırı için spec-writer | Yuva giriş açısında kilit payını yeniden hesapla; pay, pah ve boşluğun yakaladığı hatadan küçük olmalı. Mandalı oturmuş konumda ölç |
| RV1-02 | büyük | istek 02 madde 5 | S5, `Olcu_probu` | Prob, sağlam parçada yayını bir miktar ezer; alçak ya da eksik burç göstergede ayrılır | Prob ucu alt konumda Z 400.00, parça üstü Z 400.00: aşma payı 0.00 mm. Eksik ya da alçak burçta gösterge, sağlam parçadakiyle aynı kalır. `ZAMANLAMA.md` ucu 430'dan 398'e iner varsayar; modelde 432'den 400'e iner | `model.faces`, `component.list` θ=256 ve 266; x=-50 kesiti | cad-modeler; ölçüt satırı için spec-writer | Boşta alt konumda uç Z 398.00 ±0.10; burçlu ve burçsuz durumda gösterge farkını ölç |
| RV1-03 | büyük | istek 02 madde 2 | S2, `Merkezleme_pilotu` | Pilot parçayı merkezler ve tam oturtur | Alt konumda pilot omzu Z 425.00, parça üstünün 25.00 mm üstünde: parçaya basmaz. Pilot Ø19.50, delik Ø20.00: radyal boşluk 0.25 mm, yuvanınki 0.05 mm. Oturmuş parçada pilot deliğe değmez. `MAGAZIN_SIKISMA.md` "merkezler ve bastırır" der | `model.faces`, `component.list` | cad-modeler; ölçüt satırı için spec-writer | Alt konumda bastırma yüzü ile parça üstü arasını ve pilot boşluğunu ölç |
| RV1-04 | büyük | R6, istek 02 madde 3 | S3, `Burc_kanali` ve `Burc_parcasi` | Burç, zımba değene kadar tutulur ve deliğe kılavuzlanır | θ≈186'dan sonra burç Ø20.20 açık deliğin üstünde, altında tutucu yok; zımba ucu θ=206..208 arasında değer. Gerçekte burç 23 mm düşer. Burçta, parçada ve kanalda giriş pahı yok (burç ve parça dörder yüz). Rapordaki "burç parçanın pahına oturuyor" modele uymaz | `model.faces`; x=-50 kesiti; parça hacmi pahsız kurama eşit | cad-modeler | Tutucuyu ya da düşme konumunu (Z 400..420) modelle, pahları ekle, θ=186..255 arasını yeniden tara |
| RV1-05 | büyük | R5, Q1, Q2 | S4 geçmesi, şartname bölüm 8 | 1500 N pres, şartnamedeki geçmeyi tamamlar | H7/p6 orta sıkılıkta 2844..4266 N, en çok 5530..8295 N ister. 1500 N yalnız 6.3..9.5 µm sıkılığa yeter. Şartnamenin Q1 ve Q2 varsayımları birbirini tutmuyor | Kalın cidar (Lamé) hesabı, µ 0.08 ve 0.12; ölçülen Ø20, Ø14, Ø40, boy 20. Analitik | spec-writer | Yeni geçmenin en büyük ve en küçük sıkılığında kuvveti hesapla; en büyüğü 1500 N altında, en küçüğü burcu tutmalı |
| RV1-06 | küçük | R10 | 45 mm parça, S6, kule ve oluk | Parametre denemesi raporlanır (karşılandı); hatalar giderilirse makine 45 mm'de de çalışır | Bıçak ile parça 332.5 mm³ (θ=176); iki kule vidası ile parça 13.4 mm³ (θ=120); oluk ile parça 7.2 mm³ (θ=75). Rapor oluk için 2.5 mm³ yazar, 10° adım en kötü açıyı kaçırmış | Kopyada `parameters.change` 45, 23 açıda `inspect.interference` | cad-modeler | Üç konumu çapa bağla, 45 mm'de en çok 2° adımla tara |
| RV1-07 | küçük | R7 | S6, `Kaldirici_basi` ile `Tahliye_olugu` arası | Parça oluğa desteksiz kalmadan geçer | Kaldırıcı kenarı Y -98.60, oluk ucu Y -119.00: açıklık 20.40 mm. Ağırlık merkezi desteği bıraktığında ön kenar oluğa 0.40 mm uzakta. 30 dev/dk'da yaklaşık 1.4 ms sürer ve geçer; elle çevirmede parça devrilip oluk ucuna takılabilir | `model.faces`, ölçülen itici hızı yaklaşık 290 mm/s; x=50 kesiti | cad-modeler | Destek boşluğunu ölç; ağırlık merkezi oluk üstüne geçene kadar destek sürmeli |
| RV1-08 | küçük | R5, D14 | S4 yuva ve örs | Yük altında burç parçayla aynı hizada biter | Yuva altı ile örs arası 0.30 mm; pres sırasında parça 0.30 mm iner, koç ucu Z 400.00'de kalır. Ayar yük altında yapılmazsa burç 0.30 mm çıkık kalır. Dalga yay 0.60 mm dolu halka çizili, esneme payı modelden görülmüyor | `inspect.clearance`, sınır kutusu | spec-writer (D14 yük altında tanımlanmalı), cad-modeler | D14'ü yük altındaki parça üstüne göre tanımla ve yeniden ölç |
| RV1-09 | küçük | R1, E2 | Salınım, platform, kaldırıcı ve burç kolları | Öngörülebilir sıkışmada pimler sınırda kalır | Üreticinin hesabı 364..507 MPa, sınır 300 MPa; ana sınırlayıcı korumuyor. Bu inceleme hesabı yeniden yapmadı | Üretici raporu, analitik | cad-modeler | Kol başına kaçma ya da kesme elemanı ve yeni gerilme hesabı |
| RV1-10 | küçük | R8, şartname bölüm 6 | Muhafaza panelleri | 5 mm polikarbonat | Üst 4.90, kapı, ön sağ ve yanlar 4.00, arka ve alt 3.00 mm | Sınır kutusu | spec-writer ya da cad-modeler | Şartnameyi ya da panelleri düzelt, kalınlığı ölç |
| RV1-11 | küçük | bütün istasyonlar | DESIGN_SPEC.md bölüm 2 ve 4 | İstekteki altı istasyon görevinin her biri ölçülebilir satırla sınanır | S2, S3 ve S5 için D satırı yok. D6 gerçek kilit payını değil bağlantı yasasını ölçer | Belge karşılaştırması | spec-writer | Yeni satırlar eklenir, verifier ölçer |
| RV1-12 | küçük | R15 | MAGAZIN_SIKISMA.md, CAKISMA_RAPORU.md, ZAMANLAMA.md | Raporlar modeli anlatır | Olmayan pahlar, bastırmayan pilot, 398 varsayılan prob ucu, "dayama henüz tasarlanmadı" notu | Belge ile model karşılaştırması | cad-modeler | Düzeltilen cümleler ölçümle eşleşir |

## R1

Karşılandı. `joint.list`: 54 eklem, 16 bağlantı, sürülen tek eklem `J_ana`; çelişki 0, hata 0. Ara mil ana milin -3, motor çıkışı 6 katı döner. Dokuz kam, dik mil ve Cenevre ana milden türer. Bağımsız animasyon anahtarı görülmedi. Tabla temasla değil, Cenevre yasasını taşıyan bağlantıyla döner; şartname Q5 bunu açıkça kabul eder.

## R2

Kısmen. D1..D8 geçti. Pim merkezi yarık ekseninden en çok 0.0005 mm sapar; pim ile yarık arası 0.0495 mm ve üstü, kilit yüzeyi arası 0.0994..0.0999 mm. Gerçek kilit yüzeyi modelde var. Ancak kilit θ=121..155 ve 325..359 arasında yalnız bir yönde tutar. Kendi hesabım: θ=124'te 0.70°, 134'te 0.24°, 140'ta 0.17°, 150'de 0.12°, 156..300'de en çok 0.10°. RV1-01 açık.

## R3

Kısmen. Strok 50.00 mm, dönüş 90.00°, taşıma 160.00 mm, çene başına açılma 5.00 mm. İki çene parçaya 0.0005 mm içinde değer ve θ=163'te eşit açılır (ikisi de 2.11 mm). İstekteki on adımın sırası tarama verisinde doğru. Yuvaya yerleştirme RV1-01 nedeniyle mandalın denenmemiş tutmasına bağlı.

## R4

Karşılandı. Dokuz matematiksel kam var, eksantrik daire yok. Makara merkezlerini ölçülen hareketten kam eksenine taşıyıp basınç açısını kendim hesapladım: en büyük 26.09° (kavrama, θ=204), sonra 25.91° (kaldırma, θ=306). Profilde en küçük dışbükey yarıçap 18.1 mm, makara yarıçapı 12 mm; alt kesme yok. Raporun 26.1° ve 17.5 mm değerleriyle uyumlu (fark benim 2° adımımdan). Kam ile makara arası 24 açıda 0.0000..0.0097 mm: temas kaybı yok.

## R5

Kısmen. D13..D16 geçti: strok 35.00 mm, uç Z 400.00, kol 55.00 mm, açı 3.00°. İdeal mekanik avantaj 1/(2 tan 3°) = 9.54, raporla aynı. Değişir uç, gergi somunu, aşırı yük yayı ve tabla altı örs modelde var; yuva 0.30 mm inince yük örse geçer. Şartnamedeki H7/p6 geçme 1500 N ile preslenemez (RV1-05). Hizalama ayarı için RV1-08.

## R6

Kısmen. Kulede 8 parça var. Sürgü 65.00 mm gider, üst yüzü Z 399.50 ile kule altını kapatır, bu yüzden ikinci parça inemez. Burç magazini ve ayırıcısı ayrı kamla çalışır (strok 45.00 mm). Burcun kanaldan sonraki tutulması ve kılavuzlanması eksik: RV1-04.

## R7

Karşılandı, küçük bulguyla. Kaldırma 39.50 mm, itme 62.00 mm, ikisi de kamla. Oluk tabanı Z 393.00, kaldırılan parçanın altı Z 393.50. Oluk eğimi 20°. Kaldırıcı ile oluk arasındaki destek boşluğu RV1-07.

## R8

Karşılandı. İstenen elemanlar modelde: ana mil ve ara mil, düz ve helis dişliler, iki kasnak ve kayış, rulmanlar, dört yatak levhası, kamalar, segmanlar, burçlar, pimler, kızaklar, dokuz kam makarası, dokuz kapama yayı, yarıklı motor plakası, cıvatalı gövde, kapı, doldurma kapakları ve şeffaf paneller. θ=0'da vida dişleri dahil çakışma yok. Panel kalınlığı RV1-10. Makaralarda iğne burç yok (E8), ömür hesabı onu varsaydığı için katalog seçiminde eklenmeli.

## R9

Karşılandı. 25 açıda (15° adım) zarf X -300.00..330.00, Y -290.00..290.00, Z 0.00..690.00. Yani 630 x 580 x 690 mm, sınır 800 x 600 x 700 mm.

## R10

Karşılandı. 89 kullanıcı parametresi, hata 0. Kendi denememde 40→45→40 hatasız kuruldu, 664 gövde kapalı kaldı. Geri dönüşte hacim farkı 0.0 mm³, sınır kutusu farkı en çok 0.00000003 mm. İstek hataların raporlanmasını istiyor, üretici raporlamış. 45 mm'de makine çalışmaz: RV1-06. `pim_R` ve `cark_R` sabit 30° kullanır, `station_count` değişirse Cenevre doğru güncellenmez.

## R11

Karşılandı. `ZAMANLAMA.md` ve `zaman_diyagrami.png` 0..360° çevrimi gösteriyor. Tarama verisinden: tabla θ=0.14..120.14 arasında döner. Bu sürede koç, platform, kaldırıcı ve itici başlangıç konumundadır: sırasıyla θ=138, 194, 126 ve 182'den sonra harekete başlar, hepsi 348'e kadar geri döner. Dönüş sırasında en küçük parça ile yuva arası 22.35 mm (θ=120).

## R12

Karşılandı. 0..2160° tek girdiyle 15° adımla sürüldü. Tabla açısı kendi yazdığım Cenevre bağıntısından en çok 0.0005° sapar (325 konum). Sekiz hareketli grubun çevrimler arasındaki konum farkı 0.0 mm. Canlı pencerede oynatma bu incelemede görülmedi, yalnız `alti_cevrim.gif` (91 kare) açıldı.

## R13

Karşılandı. İlk çevrimde 2° adımın tamamı ve 110 tek dereceli ara konum, toplam 291 konum tarandı. İzinsiz çakışma 0. En büyük kayıt 1.97 mm³ (θ=2, parça ile magazin yatağı, çakışık yüz teması). Programın hesaplayamadığı 17 çiftin hepsi kam ile makara teğeti. Sonraki beş çevrimde 24 kritik konumda da izinsiz çakışma yok. Yalnız görünen kopyalar sayıldı. Burç θ=200..206 arasında gösterildiği yükseklikte değil (RV1-04).

## R14

Karşılandı. İzometrik görünüm ve kesitlerde koyu gövde, parlak miller, turuncu hareketli kollar, sarı güvenlik parçaları ve şeffaf muhafaza görülüyor. Ağaç 13 numaralı ve adlandırılmış gruptan oluşuyor.

## R15

Karşılandı, belge düzeltmeleriyle. Ana STEP dosyasını kendim açtım: 643 kapalı gövde, 37139340.6 mm³, zarf modelle aynı. 13 alt montaj STEP dosyası da açıldı, gövde toplamı 643. 11 GIF okunuyor. Patlatılmış görünüm, parça listesi, kam, zamanlama, kinematik, güç, çakışma ve parametre raporları yerinde. Rapor cümleleri için RV1-12. Teslim dosyalarının onayı bu incelemenin değil, output-reviewer'ın işidir.

## Karşı test

1. **45 mm parça, hareket halinde.** Kopyada çap 45 yapıldı, makine 23 açıda sürüldü, sonra 40'a dönüldü. Durağan konumda temiz görünen montajda üç gerçek çakışma çıktı (RV1-06).
2. **Gerçek kilit payı.** Bağlantı yasası yerine ölçülen disk, çark ve pim yüzeyleriyle tablanın serbest dönebileceği açı hesaplandı. Yerleştirme anında pay, yuva boşluğunun yaklaşık dokuz katı (RV1-01).
3. **Eksik burç.** Probun alt konumu parça üstüyle aynı yükseklikte olduğundan, burçsuz parçada prob hareketi sağlam parçadakiyle aynı kalır (RV1-02).
4. **Burcun altındaki destek.** Kanal deliği ölçüldü: Ø20.20, burç Ø20.00. Zımba değene kadar burcu tutan bir yüz yok (RV1-04).

## Ölçüm farkı

Bütün farklar toleransın çok altında ve iki ölçümde de sonuç GEÇTİ.

- D6: 0.00027 yerine 0.00015°. Doğrulayıcı 128 konum ve θ=121..359 kullandı, ben 119 konum ve θ=122..358.
- D11: fark 0.0002 mm. Doğrulayıcı θ=162'de, ben θ=152'de ölçtüm.
- D12: 5.00035 yerine 4.99997 mm. Doğrulayıcı çene ağırlık merkezini kol ekseninde, ben çene yüzünü dünya ekseninde ölçtüm.
- D18, D19, D20: farklar 0.0060, 0.0064 ve 0.0098 mm. Doğrulayıcı bütün turun en büyük eksi en küçük değerini, ben iki duruş konumunun farkını aldım. Kam çözücüsünün duruşlardaki küçük dalgalanması aradaki farktır.
- D21: fark 0.00006 mm. Doğrulayıcı sınır kutusu farkını, ben `inspect.clearance` uzaklığını kullandım.
- D22: fark 0.00003°. Konum kümeleri farklı (325 ve 361 konum).
- D7, D9, D10, D13, D14, D15, D16: fark 0.00000001'den küçük; farklı yüzlerden okumanın sayısal yuvarlaması.
- Kalan satırlar (D1..D5, D8, D17, V0..V5) aynı.

## Üretici açık listesi (EKSIKLER.md)

| madde | karar | gerekçe |
|---|---|---|
| E1 geçme | kabul edilmedi | S4'ün asıl işi; RV1-05 |
| E2 tek kol sıkışması | küçük bulgu | istek değerlendirme istiyor, yapılmış; pim sınırı aşıldığı için sonraki revizyonda giderilmeli, RV1-09 |
| E3 durdurma anahtarları, E4 fren | kabul | istekte ve şartnamede ölçüt yok; kullanıcı kararı olarak bildirilmeli |
| E5 panel kalınlığı | küçük bulgu | şartname 5 mm diyor, RV1-10 |
| E6 yağlama ve elektrik, E8 iğne burç, E9 kam değiştirme | kabul | istek dışı ya da ayrıntı tasarımı |
| E7 kilit uçları | kabul edilmedi | parça tam bu aralıkta bırakılıyor, RV1-01 |
| E10 zımba boşluğu 1.70 mm | kabul | şartnamede ölçüt yok, çakışma yok |
| E11 45 mm | küçük bulgu | istek hatanın raporlanmasını istiyor, raporlanmış; RV1-06 |
| G1, G2, G4..G8 | kabul | şartname Q3..Q5 ile bildirilmiş gösterim sınırları |
| G3 burç sıçraması | kabul edilmedi | sorun yalnız görüntü değil, burç gerçekte tutulmuyor; RV1-04 |

Listede olmayan üç eksik bu incelemede bulundu: S5 aşma payı (RV1-02), S2 pilotu (RV1-03) ve olmayan pahlar (RV1-01, RV1-04).

## Ölçülemeyenler

- Canlı penceredeki modelleme ve `motion.play` oynatması.
- Mandalın tutma torku, sürtünme, düşme, sekme ve makara sıçraması: SolidCraft temas dinamiği çözmüyor.
- Yük altında esneme, pres kuvveti, yay ve motor değerleri: analitik hesaptır, burada yalnız geçme kuvveti ve ideal mekanik avantaj yeniden hesaplandı.
- `workpiece_diameter` dışındaki parametrelerin değişimi.
- 45 mm'de 2° adımlı tam tarama.
