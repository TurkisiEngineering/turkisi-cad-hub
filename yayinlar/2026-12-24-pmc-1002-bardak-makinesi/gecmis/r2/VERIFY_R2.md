# VERIFY_R2 · pmc-1002 · r2

- Program: SolidCraft CLI 0.59.0, penceresiz (program kartı durumu: draft)
- Model: pmc-1002-r2.sc, SHA-256 `b484195a316425da08ca26aeff720f6d798a1cf415ff3f84ab95c71a701c20e6`. Ölçüm aynı özetli bir kopyada yapıldı, modele kaydedilmedi.
- Şartname: DESIGN_SPEC.md (2026-12-23, r2)
- Tarih: 2026-12-24
- Hazırlayan: verifier
- Ham değerler: measured-r2.json. Tablo `verify_table.py` çıktısıdır, elle değiştirilmedi.

69 satırın hepsi geçti. D62 kendi ölçütüyle 0 çıktı; ancak aynı 0,002 mm sınırını aşan iki küçük girişim, ağ eşiğinin altında kaldığı için sayıya girmiyor. Ayrıntı "Görülen başka sorunlar" bölümünde.

## Ölçüm tablosu

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | mandren ekseni yüksekliği Z | 266.70 | ±0.05 | 266.70 | 0.00 | mm | GEÇTİ | model.faces, θ=0: MT_burun_1 silindir ekseni Z (MT_mandren_1..7 eksenleri de okundu, aynı) |
| D2 | dip hazırlama zımba ekseni yüksekliği Z | 266.827 | ±0.02 | 266.83 | 0.00 | mm | GEÇTİ | model.faces, θ=0: DH_zimba_gomlek R 44.45 silindirinin ekseni Z |
| D3 | transfer-mandren eksen uzaklığı | 556.60 | ±0.05 | 556.60 | 0.00 | mm | GEÇTİ | model.faces, θ=0: EN_T_mil ve EN_M_mil silindir eksenleri arası XY uzaklığı |
| D4 | mandren-ağız eksen uzaklığı | 620.20 | ±0.05 | 620.20 | 0.00 | mm | GEÇTİ | model.faces, θ=0: EN_A_mil ve EN_M_mil silindir eksenleri arası XY uzaklığı |
| D5 | ana mil çapı | 65.00 | ±0.05 | 65.00 | 0.00 | mm | GEÇTİ | model.faces, θ=0: AnaMil_govde silindir yarıçapı × 2 |
| D6 | ana mil ekseni Z | -334.00 | ±0.05 | -334.00 | 0.00 | mm | GEÇTİ | model.faces, θ=0: AnaMil_govde silindir ekseni Z (eksen yatay) |
| D7 | kaide plakası kalınlığı | 31.75 | ±0.02 | 31.75 | 0.00 | mm | GEÇTİ | eval, SA_kaide sınır kutusu zmax-zmin |
| D8 | kaide plakası boyu X | 2452.00 | ±0.05 | 2452.00 | 0.00 | mm | GEÇTİ | eval, SA_kaide sınır kutusu xmax-xmin |
| D9 | ayar ayakları arası X | 2489.20 | ±0.05 | 2489.20 | 0.00 | mm | GEÇTİ | model.faces, θ=0: SA_taban_10 ve SA_taban_00 silindir eksenlerinin X farkı |
| D10 | mandren adedi | 7 | 0 | 7 | 0 | adet | GEÇTİ | eval gövde adlarında MT_mandren_1..7 sayımı |
| D11 | ağız kalıbı adedi | 7 | 0 | 7 | 0 | adet | GEÇTİ | component.list, AgizTareti bileşeninde AT_kalip ve AT_kalip (2)..(7) sayımı; AT_alt_kalip ve AT_kalip_civata gövdeleri sayılmadı |
| D12 | transfer tutucusu adedi | 5 | 0 | 5 | 0 | adet | GEÇTİ | component.list, TT_cene bileşeninin yerleşim sayısı (TT_cene:1..5) |
| D13 | transfer takipçisi sap çapı | 22.225 | ±0.02 | 22.22 | 0.00 | mm | GEÇTİ | model.faces, θ=0: EN_T_makara1 üzerindeki üç silindirden sap olanın (alan 1598.9 mm²) yarıçapı × 2 |
| D14 | bitmiş bardak boyu | 111.30 | ±0.05 | 111.30 | 0.00 | mm | GEÇTİ | model.edges, IS_A4_govde kenar uçları (köşeler); EN_A_mil ekseninden bardağa giden yatay doğrultudaki izdüşümün en büyüğü - en küçüğü; doğrultu bardağın koni ekseniyle aynı |
| D15 | bitmiş bardak ağız dış çapı | 89.60 | ±0.10 | 89.58 | -0.02 | mm | GEÇTİ | eval, IS_A4_govde sınır kutusu zmax-zmin |
| D16 | itici segman kanalı-omuz uzaklığı | 48.18 | ±0.03 | 48.18 | 0.00 | mm | GEÇTİ | model.faces, θ=0: AT_itici_pimi omuz düzlemi (alan 1270.26 mm²) ile kanalın uzak düzlemi (alan 33.88 mm²) arası, pim ekseni boyunca |
| D17 | mandren tareti endeks adımı | -51.4286 | ±0.01 | -51.43 | 0.00 | ° | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: θ=360 değerinde J_tas_M + J_M (θ=0 toplamı 0) |
| D18 | ağız tareti endeks adımı | 51.4286 | ±0.01 | 51.43 | 0.00 | ° | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: θ=360 değerinde J_tas_A + J_A (θ=0 toplamı 0) |
| D19 | transfer tareti endeks adımı | 72.0000 | ±0.01 | 72.00 | 0.00 | ° | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: θ=360 değerinde J_tas_T + J_T (θ=0 toplamı 0) |
| D20 | mandren tareti durakta dönme | 0.00 | ±0.02 | 0.00 | 0.00 | ° | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: θ=0,40,80,120,160,200 için J_tas_M + J_M, en büyük mutlak değer θ=80 |
| D21 | ağız tareti durakta dönme | 0.00 | ±0.02 | 0.00 | 0.00 | ° | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: θ=0,40,80,120,160,200 için J_tas_A + J_A, en büyük mutlak değer θ=80 |
| D22 | transfer tareti durakta dönme | 0.00 | ±0.02 | 0.00 | 0.00 | ° | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: θ=0,40,80,120,160,200 için J_tas_T + J_T, en büyük mutlak değer θ=80 |
| D23 | istasyon milleri / ana mil oranı | 360.00 | ±0.01 | 360.00 | 0.00 | ° | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: θ=360, J_mil_DH; öteki yedi istasyon mili (DI, DI1, DS, IK, OK, SK, YG) de okundu, hepsi 360.0 |
| D24 | içe kıvırma kafası dönüşü, çevrim başına | 720.00 | ±0.05 | 720.00 | 0.00 | ° | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: θ=360, J_ik_kafa |
| D25 | dip son işlem iği dönüşü, çevrim başına | 1800.00 | ±0.05 | 1800.00 | 0.00 | ° | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: θ=360, J_DS_ig |
| D26 | besleme kafası adımı | 90.00 | ±0.01 | 90.00 | 0.00 | ° | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: θ=360, J_BS_kafa |
| D27 | sarma pabucu stroku | 18.00 | ±0.02 | 18.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_SR_pabuc, θ=100 ile θ=280 farkının mutlak değeri |
| D28 | sarma açma pimi stroku | 12.508 | ±0.02 | 12.51 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_SR_pim, θ=150 ile θ=0 farkının mutlak değeri |
| D29 | dip çekme stroku | 44.50 | ±0.02 | 44.50 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_DH_cekme, θ=110 ile θ=0 farkının mutlak değeri |
| D30 | dip kesme zımbası stroku | 13.60 | ±0.02 | 13.60 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_DH_zimba, θ=0,30,..,330 (30 ve 210 içinde) en büyük - en küçük |
| D31 | 1. dip ısıtıcı stroku | 40.00 | ±0.03 | 40.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_di1, θ=80 ile θ=215 farkının mutlak değeri |
| D32 | 2. dip ısıtıcı stroku | 40.00 | ±0.03 | 40.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_di, θ=80 ile θ=215 farkının mutlak değeri |
| D33 | içe kıvırma arabası stroku | 32.00 | ±0.03 | 32.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_ik, θ=93 ile θ=242 farkının mutlak değeri |
| D34 | ön kıvırma stroku | 32.00 | ±0.03 | 32.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_AI_OK, θ=97 ile θ=232 farkının mutlak değeri |
| D35 | son kıvırma stroku | 32.00 | ±0.03 | 32.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_AI_SK, θ=97 ile θ=232 farkının mutlak değeri |
| D36 | tampon-yağlama stroku | 45.00 | ±0.03 | 45.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_AI_YG_kizak, θ=80 ile θ=0 farkının mutlak değeri |
| D37 | dip son işlem 1. kızak stroku | 21.30 | ±0.02 | 21.30 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_DS_k1, θ=100 ile θ=280 farkının mutlak değeri |
| D38 | dip son işlem 2. kızak göreli stroku | 12.90 | ±0.02 | 12.90 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_DS_k2 - J_DS_k1, θ=100 ile θ=280 farkının mutlak değeri |
| D39 | itici stroku | 10.00 | ±0.02 | 10.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_AT_itici_4, θ=360 ile θ=0 farkının mutlak değeri |
| D40 | mandren mili uzaması | 7.90 | ±0.05 | 7.90 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_MT_mil3, θ=0 ile θ=360 farkının mutlak değeri |
| D41 | dikiş kıskacı kapanma stroku | 15.00 | ±0.05 | 15.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_MT_kiskac2, θ=0 ile θ=180 farkının mutlak değeri |
| D42 | tutucu makarası açma stroku | 12.00 | ±0.05 | 12.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_TT_surgu_3, θ=0 ile θ=60 farkının mutlak değeri |
| D43 | yasa sapması: A sarma kanadı | 0.00 | ±0.05 | 0.00 | 0.00 | ° | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_SR_kanatA, 13 açıda (değer - θ=0 değeri) - Ek A; en büyük mutlak fark θ=120, ölçülen 66.749880, tablo 66.753 |
| D44 | yasa sapması: B sarma kanadı | 0.00 | ±0.05 | 0.00 | 0.00 | ° | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_SR_kanatB, 13 açıda (değer - θ=0 değeri) - Ek A; en büyük mutlak fark θ=120, ölçülen 66.749721, tablo 66.753 |
| D45 | yasa sapması: sarma pabucu | 0.00 | ±0.05 | 0.01 | 0.01 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_SR_pabuc, 13 açıda (değer - θ=0 değeri) - Ek A; en büyük mutlak fark θ=240, ölçülen -8.994226, tablo -9.0 |
| D46 | yasa sapması: dip çekme | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_DH_cekme, 13 açıda (değer - θ=0 değeri) - Ek A; en büyük mutlak fark θ=180, ölçülen 34.524646, tablo 34.524 |
| D47 | yasa sapması: 2. dip ısıtıcı | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_di, 13 açıda (değer - θ=0 değeri) - Ek A; en büyük mutlak fark θ=210, ölçülen -3.012551, tablo -3.013 |
| D48 | yasa sapması: içe kıvırma arabası | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_ik, 13 açıda (değer - θ=0 değeri) - Ek A; en büyük mutlak fark θ=180, ölçülen 20.357385, tablo 20.358 |
| D49 | yasa sapması: dip son 2. kızak | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_DS_k2, 13 açıda (değer - θ=0 değeri) - Ek A; en büyük mutlak fark θ=210, ölçülen -12.155530, tablo -12.156 |
| D50 | yasa sapması: ön kıvırma | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_AI_OK, 13 açıda (değer - θ=0 değeri) - Ek A; en büyük mutlak fark θ=330, ölçülen -2.002548, tablo -2.002 |
| D51 | yasa sapması: tampon | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_AI_YG_kizak, 13 açıda (değer - θ=0 değeri) - Ek A; en büyük mutlak fark θ=150, ölçülen 19.867204, tablo 19.867 |
| D52 | yasa sapması: besleme açma pimi | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_BS_pim, 13 açıda (değer - θ=0 değeri) - Ek A; en büyük mutlak fark θ=240, ölçülen -12.512448, tablo -12.508 |
| D53 | yasa sapması: mandren 4 mil uzaması | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_MT_mil3, 13 açıda (değer - θ=0 değeri) - Ek A; en büyük mutlak fark θ=300, ölçülen 6.976399, tablo 6.974 |
| D54 | yasa sapması: mandren 3 kıskacı | 0.00 | ±0.05 | 0.01 | 0.01 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_MT_kiskac2, 13 açıda (değer - θ=0 değeri) - Ek A; en büyük mutlak fark θ=120, ölçülen -2.783208, tablo -2.791 |
| D55 | yasa sapması: ağız kalıbı 5 iticisi | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | joint.drive J_ana (en çok 10° adım), joint.list: J_AT_itici_4, 13 açıda (değer - θ=0 değeri) - Ek A; en büyük mutlak fark θ=330, ölçülen 9.903274, tablo 9.904 |
| D56 | kıskaç çenesi ile mandreni arasındaki açı, en büyük | 0.00 | ±0.10 | 0.00 | 0.00 | ° | GEÇTİ | eval, 7 MT_kiskac_cenesi ağırlık merkezinin EN_M_mil ekseninden yönü ile en yakın MT_mandren silindir ekseninin yönü (model.faces) farkı, en büyüğü; yedi çene yedi ayrı mandrene düştü |
| D57 | eksantrik pim uzaklığı | 12.00 | ±0.02 | 12.00 | 0.00 | mm | GEÇTİ | model.faces, θ=0: 7 kopyada MT_eks_pim ve MT_eks_plaka silindir eksenleri arası XY uzaklığı; 12'den en çok sapan kopya |
| D58 | eksantrik itme makarasının mil piminden ayrılması, en büyük | 0.00 | ±0.10 | 0.00 | 0.00 | mm | GEÇTİ | J_ana=0,90,180,270 sürülüp model.faces: MT_itme_bilezik ekseninin en yakın MT_mil_pim uç düzlemine dik uzaklığı - 14.00 (bilezik yarıçapı da 14.0 ölçüldü); 7 kopya × 4 açının mutlak değerce en büyüğü |
| D59 | transfer globoid kamı en küçük kaburga-makara açıklığı | 0.018 | ±0.017 | 0.01 | 0.00 | mm | GEÇTİ | inspect.clearance (kesin yüzey), θ=0, EN_T_globoid_kam ile bütün EN_T_makara gövdeleri; en küçüğü EN_T_makara1, ortak hacim yok |
| D60 | mandren globoid kamı en küçük kaburga-makara açıklığı | 0.018 | ±0.017 | 0.02 | 0.00 | mm | GEÇTİ | inspect.clearance (kesin yüzey), θ=0, EN_M_globoid_kam ile bütün EN_M_makara gövdeleri; en küçüğü EN_M_makara7, ortak hacim yok |
| D61 | ağız globoid kamı en küçük kaburga-makara açıklığı | 0.018 | ±0.017 | 0.02 | 0.00 | mm | GEÇTİ | inspect.clearance (kesin yüzey), θ=0, EN_A_globoid_kam ile bütün EN_A_makara gövdeleri; en küçüğü EN_A_makara1, ortak hacim yok |
| D62 | çevrim boyunca izin listesi dışında kalan girişim sayısı | 0 | 0 | 0 | 0 | adet | GEÇTİ | motion.export 361 konum (1° adım), bütün gövde çiftleri kendi FCL + Manifold taramamla; izin listesi dışında ağ derinliği 0.01 mm üstünde 303 çift, 350 inspect.clearance ölçümü (5 çift 0.001 mm kirişli ağla); kesin derinliği 0.002 mm üstünde olan yok, en büyüğü 0.00023 mm. Eşiğin altında kalıp 0.002 mm'yi aşan iki çift raporda ayrıca yazıldı |
| D63 | birbirine değmeyen parçalardan oluşan gövde sayısı | 0 | 0 | 0 | 0 | adet | GEÇTİ | file.export GLB ağı (θ=0), 1488 gövdede köşeler 1 µm'ye yuvarlanıp birleştirildi, bağlantısız üçgen parçası 1'den çok olan gövde sayıldı (aynı betik r1 ağında 12 buluyor) |
| V0 | katı sayısı | 1488 | 0 | 1488 | 0 | adet | GEÇTİ | solidcraft-cli eval, gövde listesi sayıldı (body_count aynı); GLB ağında da 1488 gövde |
| V1 | toplam hacim | 505557647.5 | ±0.5% | 505663747.1 | 106099.6 | mm³ | GEÇTİ | solidcraft-cli eval, gövdelerin B-rep hacim toplamı (total.volume_mm3) |
| V2 | sınır kutusu X | -1095.96..1958.00 | ±0.50 | -1095.96..1958.00 | 0.00 / 0.00 | mm | GEÇTİ | eval, 1488 gövdenin bbox xmin en küçüğü ve xmax en büyüğü, J_ana=0 |
| V3 | sınır kutusu Y | -1107.99..885.99 | ±0.50 | -1108.00..886.00 | -0.01 / 0.01 | mm | GEÇTİ | eval, 1488 gövdenin bbox ymin en küçüğü ve ymax en büyüğü, J_ana=0 |
| V4 | sınır kutusu Z | -840.00..754.23 | ±0.50 | -840.00..754.23 | 0.00 / 0.00 | mm | GEÇTİ | eval, 1488 gövdenin bbox zmin en küçüğü ve zmax en büyüğü, J_ana=0 |
| V5 | katı geçerliliği | 1 | 0 | 1 | 0 | adet | GEÇTİ | eval: closed=true olan gövde 1488/1488, zaman çizelgesinde hata yok; 1488 gövde ağının hepsi Manifold'da kapalı katı (programda ayrı bir geçerlilik komutu yok) |

Sonuç: 69 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.

## D62 taraması nasıl yapıldı

- `motion.export` ile J_ana 0..360, 1° adımla 361 konum. Konumlar 90, 180 ve 270 derecede `joint.drive` sonrası `model.faces` ile (en büyük fark 8e-13 mm), 42 açıda `joint.list` ile (186 mafsal, en büyük fark 7e-9) karşılaştırıldı.
- 1488 gövdenin bütün çiftleri tarandı: sınır kutusu 9845 çiftte kesişti, 1 037 673 bağıl konum FCL ile denetlendi, 1355 çiftin yüzeyi değdi. Bir gövdenin ötekine tam gömülü olduğu çift bulunmadı.
- 18 çift Ek B kapsamında. Kalanların 303'ü 0.01 mm ağ eşiğini aştı (273 duran, 30 hareketli). Bunlar 350 `inspect.clearance` ölçümüyle kesin yüzeyde ölçüldü; hareketli çiftlerde birbirinden en az 5° uzak en çok 3 açı alındı.
- Kesin kesişim hesabı 5 çiftte sonuç vermedi. Bunlar 0.001 mm kirişli ağla ölçüldü.
- 303 çiftin en derini 0.00023 mm (`MT_segman_kami` / `AnaMil_govde`). 0.002 mm'yi aşan yok.
- Ek tarama: aradaki yarım dereceler (0.5..359.5, 360 konum) de tarandı. Eşiği aşan yeni çift çıkmadı.

## r1'de kalan yer

| çift | θ | r2 açıklık mm |
|---|---:|---:|
| MT_segman_parcasi / MT_kiskac_makara (MT:1/MT_kiskac:3) | 116 | 0.0097 |
| MT_segman_parcasi / MT_kiskac_makara (MT:1/MT_kiskac:2) | 336 | 0.0296 |
| MT_halka_rampa / MT_kiskac_makara (MT:1/MT_kiskac:6) | 302 | 0.0300 |
| MT_halka_rampa / MT_kiskac_makara (MT:1/MT_kiskac:7) | 211 | 0.0252 |

Açılar, çiftin ağda en yakın olduğu yerdir; açıklık `inspect.clearance` ile ölçüldü. Ortak hacim yok.

## Görülen başka sorunlar

1. **0,002 mm sınırını aşan, D62'ye girmeyen iki girişim.** İki çiftin ağ derinliği 0.01 mm eşiğinin altında kaldığı için şartname bunları kesin ölçüme göndermiyor. Eşik altındaki çiftleri ayrıca ölçtüğümde çıktılar:

   | çift | en kötü θ | ağ 2V/A mm | kesin 2V/A mm | ortak hacim mm³ | iç içe bölgenin Z boyu mm |
   |---|---:|---:|---:|---:|---:|
   | TT_makara (TT:1/TT_surgu:4) / SR_pim_pabucu | 248 | 0.0010 | 0.00257 | 0.0225 | 0.0038 |
   | BS_pim_pabuc / TT_makara | 60 | 0.0006 | 0.00204 | 0.0171 | 0.0031 |

   İlk çift 200°'den 248°'ye kadar giderek derinleşiyor, 249°'da ayrılıyor. Aynı aralıkta `J_SR_pim` durması gerekirken 12.5045'ten (θ=40) 12.5120'ye (θ=250) kayıyor. `J_BS_pim` de durakta benzer biçimde 0.007 mm kayıyor. Kayma D28 ve D52 toleransının içinde.
2. **V1 bağımsız kanıt değil.** Beklenen hacim r1'in üçgen ağından geliyor. Ölçülen B-rep hacmi %0.021 fazla; r2'nin kendi ağının toplamı 505559501.4. Şartnamenin 5. bölümü de V1'i yalnız aktarım denetimi sayıyor.
3. **MODEL_LOG eksikleri.** `IK_makara_plaka` hacmi r1'e göre 620.0 mm³ azalmış, r2 değişiklik listesinde yok. Modül tablosunun toplamı 1449 katı; 39 gövde "sahibi bulunamayan" diye ayrı kalmış.

## Ölçümün sınırları

- Eşik altı ek denetim: 243 hareketli çift (ağda değen ya da 0.03 mm'den yakın) ağda en derin ya da en yakın olduğu açıda, 1218 duran çift θ=0'da kesin yüzeyle tarandı. Yukarıdaki ikisi dışında 0.002 mm'yi aşan yok. Kesin hesabın sonuç vermediği 51 çift 0.001 mm kirişli ağla ölçüldü, en derini 0.0004 mm.
- D59..D61 yalnız θ=0'da ölçüldü, şartname öyle istiyor. Çevrimin başka açılarında yapılan 23 kesin globoid kam ölçümünde açıklık 0.0164 ile 0.0256 mm arasındaydı.
- V5: SolidCraft'ta ayrı bir gövde geçerlilik komutu bulamadım. Satır, `closed` alanına, hatasız zaman çizelgesine ve gövde ağlarının kapalı olmasına dayanıyor.
- D15: bardak kesiti 60 koni yüzüyle çizilmiş, ölçülen çap 89.576.

## Kullanılan araçlar

`eval`, `component.list`, `joint.drive`, `joint.list`, `model.faces`, `model.edges`, `inspect.clearance`, `motion.study`, `motion.export`, `file.export` (GLB); numpy, scipy, trimesh, python-fcl, manifold3d. Ölçüm betikleri doğrulama için ayrıca yazıldı; `kaynak/` klasöründeki denetim betiklerinin sonucu kullanılmadı.
