# DESIGN_SPEC · pmc-1002 · r3

- Program: SolidCraft 0.59.0
- Tarih: 2026-12-24
- Hazırlayan: spec-writer (ana oturum)
- İstek: REQUEST.md

## 1 · Amaç ve bağlam

PMC-1002 karton bardak makinesinin mekanizma montajı. Üç taret (transfer, mandren, ağız) globoid kamlarla endekslenir; istasyonlar aynı ana milden 1:1 zincir ve kayışlarla sürülür. Montaj, makinenin nasıl çalıştığını gösteren mühendislik yorumudur. PMC'nin üretim çizimi değildir.

Ölçü sınıfları: B belgeli, Ö çizimden ölçeklenen, H hesaplanan, V varsayım. Bütün ölçüler OLCULER.md dosyasında.

## 2 · Gereksinimler

| id | gereksinim | nasıl kontrol edilir | kaynak |
|---|---|---|---|
| R1 | Ana milden sürülen tek girdili, bütün mekanizmaları birlikte çalışan bir SolidCraft montajı olacak. | D17, D18, D19, D20, D21, D22, D23, D24, D25, D26, D63; V0..V5 | istek: çalışan, senkronize montaj; solidcraft kullan |
| R2 | PMC-1002'nin işlem sırası kurulacak: besleme, transfer, dip hazırlama, ön ısıtma, sarma, dip ısıtma, içe kıvırma, dip son işlem, devir, tampon-yağlama, ön ve son ağız kıvırma, tahliye. | D10, D11, D12; modeldeki bileşen grupları (BS, TT, DH, DI1, SR, DI, IK, DS, AT, AI) S1 planındaki istasyon sırasıyla karşılaştırılır | istek; PMC-1002/OKU.md, S1 |
| R3 | Belgelenen ölçüler modelde aynen yer alacak ve varsayımlardan ayrı listelenecek. | D1, D2, D9, D13, D14, D15, D16, D59, D60, D61; OLCULER.md içinde her ölçü B/Ö/H/V sınıfı ve kaynağıyla | istek: belgelenen ölçülerle varsayımları ayır |
| R4 | Eksik bilgiler araştırma ve mühendislik hesabıyla tamamlanacak. | HESAPLAR.md: hız, ivme, basınç açısı, tork, Hertz, yay ve bardak geometrisi; her sayı yöntem ve kaynakla | istek: eksikleri tamamla |
| R5 | Bir tam çevrimde hareketler tasarım yasalarını izleyecek. | D43, D44, D45, D46, D47, D48, D49, D50, D51, D52, D53, D54, D55, D27, D28, D29, D30, D31, D32, D33, D34, D35, D36, D37, D38, D39, D40, D41, D42, D53, D64, D56, D57, D58 | istek: tam çevrimi doğrula |
| R6 | Bir tam çevrimde izin verilen şekillendirme temasları dışında parça çakışması olmayacak. | D62, D59, D60, D61 | istek: tam çevrimi doğrula |
| R7 | Çalışma ayrı bir model klasöründe, yeniden üretilebilir kaynaklarıyla duracak; PMC-1002 kaynak klasörü değişmeyecek. | PMC-1002-Model klasörü; girdi/kaynak-dosyalar.csv ve kaynak/ek-kaynaklar.csv SHA-256 özetleri kaynak dosyalarla karşılaştırılır | istek: ayrı klasör |

## 3 · Orijin ve eksenler

- Birim: mm, açı derece. Z yukarı, sağ el.
- Orijin: mandren tareti ekseni ile kaide plakası üst yüzünün kesişimi. Kaide üst yüzü Z=0, zemin Z=−840.
- θ: ana mil açısı (`J_ana`). θ=0 durağın başıdır; 0-200° durak, 200-360° endeks.
- Taretin toplam dönüşü iki mafsalın toplamıdır: `J_tas_k` + `J_k` (k = M, A, T).

## 4 · Boyut tablosu

| id | özellik | nominal | tolerans | birim | nasıl ölçülür | parametre | kaynak |
|---|---|---|---|---|---|---|---|
| D1 | mandren ekseni yüksekliği Z | 266.70 | ±0.05 | mm | MT_burun_1 ya da MT_mandren_1 yüzey ekseni Z, silindir ekseni (model.faces) | Z_MANDREN | INST 106.1 (B) |
| D2 | dip hazırlama zımba ekseni yüksekliği Z | 266.827 | ±0.02 | mm | DH_zimba_gomlek gövdesi, R 44.45 yüzeyi, silindir ekseni (model.faces), Z | Z_DIP | INST 106.1 (B) |
| D3 | transfer-mandren eksen uzaklığı | 556.60 | ±0.05 | mm | EN_T_mil ve EN_M_mil silindir eksenleri arası yatay uzaklık | L_TM | S1 plan (Ö) |
| D4 | mandren-ağız eksen uzaklığı | 620.20 | ±0.05 | mm | EN_M_mil ve EN_A_mil silindir eksenleri arası yatay uzaklık | L_MA | S1 plan (Ö) |
| D5 | ana mil çapı | 65.00 | ±0.05 | mm | AnaMil_govde, silindir yarıçapı × 2 | D_ANA | V |
| D6 | ana mil ekseni Z | -334.00 | ±0.05 | mm | aynı gövde, silindir ekseni (model.faces) Z | Z_MIL | INST 226.1 + yerleşim (V) |
| D7 | kaide plakası kalınlığı | 31.75 | ±0.02 | mm | SA_kaide sınır kutusu Z boyu | KAIDE_KALINLIK | INST 98.1 (Ö) |
| D8 | kaide plakası boyu X | 2452.00 | ±0.05 | mm | SA_kaide sınır kutusu X boyu | KAIDE_X | S1 plan (Ö) |
| D9 | ayar ayakları arası X | 2489.20 | ±0.05 | mm | SA_taban_00 ve SA_taban_10 silindir eksenleri arası X | AYAK_X | S1 s.2, 98 in (B) |
| D10 | mandren adedi | 7 | 0 | adet | MT_mandren_1..7 gövde sayısı | N_M | S1 (Ö) |
| D11 | ağız kalıbı adedi | 7 | 0 | adet | AgizTareti oluşumundaki AT_kalip gövdeleri (AT_alt_kalip hariç) | N_A | S1 (Ö) |
| D12 | transfer tutucusu adedi | 5 | 0 | adet | TT_cene bileşeninin yerleşim sayısı | N_T | S1, SB 229.1, SB 217.2 (H) |
| D13 | transfer takipçisi sap çapı | 22.225 | ±0.02 | mm | EN_T_makara1 sap silindiri yarıçapı × 2 | SAP(T) | SB 229.1, 7/8 in (B) |
| D14 | bitmiş bardak boyu | 111.30 | ±0.05 | mm | IS_A4_govde: köşelerin bardak ekseni üzerindeki izdüşümünün en büyüğü − en küçüğü (bardak ekseni, ağız taretinin merkezinden geçen yatay doğrultudur) | BARDAK_BOY | Huhtamaki 50001881 (B) |
| D15 | bitmiş bardak ağız dış çapı | 89.60 | ±0.10 | mm | IS_A4_govde sınır kutusu Z boyu | BARDAK_AGIZ | Huhtamaki 50001881 (B) |
| D16 | itici segman kanalı-omuz uzaklığı | 48.18 | ±0.03 | mm | AT_itici_pimi: Ø44.5 başın ağız yönündeki omuz düzlemi (alan ≈1270 mm²) ile segman kanalının uçtaki, uzak kenar düzlemi (alan ≈33.9 mm²) arası, pim ekseni boyunca | - | SB 194.1 (B) |
| D17 | mandren tareti endeks adımı | -51.4286 | ±0.01 | ° | joint.drive J_ana=360, joint.list: J_tas_M + J_M | adimM | 360/7 (H) |
| D18 | ağız tareti endeks adımı | 51.4286 | ±0.01 | ° | joint.drive J_ana=360, joint.list: J_tas_A + J_A | adimA | 360/7 (H) |
| D19 | transfer tareti endeks adımı | 72.0000 | ±0.01 | ° | joint.drive J_ana=360, joint.list: J_tas_T + J_T | adimT | 360/5 (H) |
| D20 | mandren tareti durakta dönme | 0.00 | ±0.02 | ° | J_ana=0,40,80,120,160,200: J_tas_M + J_M en büyük mutlak değer | ENDEKS_ACI | tasarım koşulu (V) |
| D21 | ağız tareti durakta dönme | 0.00 | ±0.02 | ° | J_ana=0,40,80,120,160,200: J_tas_A + J_A en büyük mutlak değer | ENDEKS_ACI | tasarım koşulu (V) |
| D22 | transfer tareti durakta dönme | 0.00 | ±0.02 | ° | J_ana=0,40,80,120,160,200: J_tas_T + J_T en büyük mutlak değer | ENDEKS_ACI | tasarım koşulu (V) |
| D23 | istasyon milleri / ana mil oranı | 360.00 | ±0.01 | ° | joint.drive J_ana=360, joint.list: J_mil_DH (öteki yedi istasyon mili aynı olmalı) | - | 1:1 zincir (V) |
| D24 | içe kıvırma kafası dönüşü, çevrim başına | 720.00 | ±0.05 | ° | joint.drive J_ana=360, joint.list: J_ik_kafa | IK_DEVIR | V |
| D25 | dip son işlem iği dönüşü, çevrim başına | 1800.00 | ±0.05 | ° | joint.drive J_ana=360, joint.list: J_DS_ig | DS_DEVIR | V |
| D26 | besleme kafası adımı | 90.00 | ±0.01 | ° | joint.drive J_ana=360, joint.list: J_BS_kafa | - | INST 96.1 dört kol (H) |
| D27 | sarma pabucu stroku | 18.00 | ±0.02 | mm | J_SR_pabuc: J_ana=100 ile J_ana=280 değerleri farkı, mutlak | KURS | V |
| D28 | sarma açma pimi stroku | 12.508 | ±0.02 | mm | J_SR_pim: J_ana=150 ile J_ana=0 değerleri farkı, mutlak | PIM_K | H |
| D29 | dip çekme stroku | 44.50 | ±0.02 | mm | J_DH_cekme: J_ana=110 ile J_ana=0 değerleri farkı, mutlak | dh_cekme | Ö/V |
| D30 | dip kesme zımbası stroku | 13.60 | ±0.02 | mm | J_DH_zimba: bir çevrimde (12 eşit açı + uç konumlar θ=30 ve 210) en büyük − en küçük | E | US5624367A (Ö) |
| D31 | 1. dip ısıtıcı stroku | 40.00 | ±0.03 | mm | J_di1: J_ana=80 ile J_ana=215 değerleri farkı, mutlak | di1 | Ö/V |
| D32 | 2. dip ısıtıcı stroku | 40.00 | ±0.03 | mm | J_di: J_ana=80 ile J_ana=215 değerleri farkı, mutlak | di | Ö/V |
| D33 | içe kıvırma arabası stroku | 32.00 | ±0.03 | mm | J_ik: J_ana=93 ile J_ana=242 değerleri farkı, mutlak | ik | Ö/V |
| D34 | ön kıvırma stroku | 32.00 | ±0.03 | mm | J_AI_OK: J_ana=97 ile J_ana=232 değerleri farkı, mutlak | ok | Ö/V |
| D35 | son kıvırma stroku | 32.00 | ±0.03 | mm | J_AI_SK: J_ana=97 ile J_ana=232 değerleri farkı, mutlak | sk | Ö/V |
| D36 | tampon-yağlama stroku | 45.00 | ±0.03 | mm | J_AI_YG_kizak: J_ana=80 ile J_ana=0 değerleri farkı, mutlak | yaglama | Ö/V |
| D37 | dip son işlem 1. kızak stroku | 21.30 | ±0.02 | mm | J_DS_k1: J_ana=100 ile J_ana=280 değerleri farkı, mutlak | ds1 | SB 235.1 (Ö) |
| D38 | dip son işlem 2. kızak göreli stroku | 12.90 | ±0.02 | mm | (J_DS_k2 − J_DS_k1): J_ana=100 ile J_ana=280 farkı, mutlak | ds2_ek | SB 235.1 (Ö) |
| D39 | itici stroku | 10.00 | ±0.02 | mm | J_AT_itici_4: J_ana=360 ile J_ana=0 değerleri farkı, mutlak | ITICI_STROK | V |
| D40 | mandren mili uzaması | 7.90 | ±0.05 | mm | J_MT_mil3: J_ana=0 ile J_ana=360 farkı, mutlak | mil_uzama | SB 177.1 (Ö) |
| D41 | dikiş kıskacı kapanma stroku | 15.00 | ±0.05 | mm | J_MT_kiskac2: J_ana=0 ile J_ana=180 değerleri farkı, mutlak | KISKAC_KALKIS | US5752907 (Ö) |
| D42 | tutucu makarası açma stroku | 12.00 | ±0.05 | mm | J_TT_surgu_3: J_ana=0 ile J_ana=60 değerleri farkı, mutlak | TUTUCU_KALKIS | V |
| D43 | yasa sapması: A sarma kanadı | 0.00 | ±0.05 | ° | J_SR_kanatA: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark | - | Ek A (H) |
| D44 | yasa sapması: B sarma kanadı | 0.00 | ±0.05 | ° | J_SR_kanatB: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark | - | Ek A (H) |
| D45 | yasa sapması: sarma pabucu | 0.00 | ±0.05 | mm | J_SR_pabuc: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark | - | Ek A (H) |
| D46 | yasa sapması: dip çekme | 0.00 | ±0.05 | mm | J_DH_cekme: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark | - | Ek A (H) |
| D47 | yasa sapması: 2. dip ısıtıcı | 0.00 | ±0.05 | mm | J_di: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark | - | Ek A (H) |
| D48 | yasa sapması: içe kıvırma arabası | 0.00 | ±0.05 | mm | J_ik: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark | - | Ek A (H) |
| D49 | yasa sapması: dip son 2. kızak | 0.00 | ±0.05 | mm | J_DS_k2: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark | - | Ek A (H) |
| D50 | yasa sapması: ön kıvırma | 0.00 | ±0.05 | mm | J_AI_OK: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark | - | Ek A (H) |
| D51 | yasa sapması: tampon | 0.00 | ±0.05 | mm | J_AI_YG_kizak: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark | - | Ek A (H) |
| D52 | yasa sapması: besleme açma pimi | 0.00 | ±0.05 | mm | J_BS_pim: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark | - | Ek A (H) |
| D53 | yasa sapması: mandren 4 mil uzaması | 0.00 | ±0.05 | mm | J_MT_mil3: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark | - | Ek A (H) |
| D54 | yasa sapması: mandren 3 kıskacı | 0.00 | ±0.05 | mm | J_MT_kiskac2: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark | - | Ek A (H) |
| D55 | yasa sapması: ağız kalıbı 5 iticisi | 0.00 | ±0.05 | mm | J_AT_itici_4: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark | - | Ek A (H) |
| D56 | kıskaç çenesi ile mandreni arasındaki açı, en büyük | 0.00 | ±0.10 | ° | J_ana=0: her MT_kiskac yerleşiminde MT_kiskac_cenesi ağırlık merkezinin taret ekseninden yönü ile en yakın MT_mandren ekseninin yönü farkı, 7 kopyanın en büyüğü | - | dikiş ekseni (H) |
| D57 | eksantrik pim uzaklığı | 12.00 | ±0.02 | mm | MT_eks_pim ekseni ile MT_eks_plaka ekseni arası, 7 kopyada | EKS | V |
| D58 | eksantrik itme makarasının mil piminden ayrılması, en büyük | 0.00 | ±0.10 | mm | J_ana=0,90,180,270: MT_itme_bilezik ekseninin, bastığı MT_mil_pim uç düzlemine uzaklığı eksi makara yarıçapı 14,00 mm; mutlak değerce en büyük, 7 kopya | - | H |
| D59 | transfer globoid kamı en küçük kaburga-makara açıklığı | 0.018 | ±0.017 | mm | J_ana=0: EN_T kamı ile EN_T_makara gövdeleri arasında inspect.clearance en küçüğü, 0'dan büyük olmalı | KAM_BOSLUK | INST 90.3: 0,0025-0,033 (B) |
| D60 | mandren globoid kamı en küçük kaburga-makara açıklığı | 0.018 | ±0.017 | mm | J_ana=0: EN_M kamı ile EN_M_makara gövdeleri arasında inspect.clearance en küçüğü, 0'dan büyük olmalı | KAM_BOSLUK | INST 90.3: 0,0025-0,033 (B) |
| D61 | ağız globoid kamı en küçük kaburga-makara açıklığı | 0.018 | ±0.017 | mm | J_ana=0: EN_A kamı ile EN_A_makara gövdeleri arasında inspect.clearance en küçüğü, 0'dan büyük olmalı | KAM_BOSLUK | INST 90.3: 0,0025-0,033 (B) |
| D62 | çevrim boyunca izin listesi dışında kalan girişim sayısı | 0 | 0 | adet | motion.export ile J_ana 0..360, en az 121 konum; ağda ortak hacminin ortalama derinliği (2V/A) 0,01 mm üstünde olan çiftler inspect.clearance ile ağa göre en derin açıda, hareketli çiftler birbirinden en az 5° uzak en çok 3 açıda yeniden ölçülür (çakışık yüzeyde sonuç alınamayan çift 0,001 mm kirişli ağla); kesin derinliği 0,002 mm üstünde olanlar sayılır (kaynak/cakisma.py ya da eşdeğeri); Ek B listesindekiler hariç | - | tam çevrim koşulu |
| D63 | birbirine değmeyen parçalardan oluşan gövde sayısı | 0 | 0 | adet | motion.export GLB ağında, gövde başına bağlantısız üçgen parça sayısı (köşeler 1 µm'ye yuvarlanıp birleştirilir) 1'den büyük olan gövdeler | - | tek parça koşulu |
| D64 | kanat yay çubuğunun stroku | 85.41 | ±0.05 | mm | J_SR_cekmeB: J_ana 0..360, 5° adımla en büyük − en küçük | RC | H |
| D65 | dip son işlem yayı dış çapı | 38.10 | ±0.10 | mm | DS_yay_arka_L sınır kutusu Z boyu | SP-12962 | SB 235.1 (B/Ö) |
| D66 | 300 bardak/dk'da makarası kamdan ayrılan ya da yayı 870 MPa'yı aşan yaylı izleyici sayısı | 0 | 0 | adet | Ek C'deki her izleyici için: kütleler gövde hacmi × yoğunluktan (bölüm 6), ivmeler motion.export konumlarından; önyük, teması %10 payla koruyan en küçük değer (yay başına en az 50 N); Wahl gerilmesi (kaynak/kuvvet.py ya da eşdeğeri) | - | kuvvet koşulu (H) |

## 5 · Beklenen değerler

| id | büyüklük | beklenen | tolerans | birim | nasıl ölçülür |
|---|---|---|---|---|---|
| V0 | katı sayısı | 1566 | 0 | adet | katı sorgusu (eval) |
| V1 | toplam hacim | 507260550.5 | ±0.5% | mm³ | hacim aracı, bütün katıların toplamı |
| V2 | sınır kutusu X | -1095.96..1958.00 | ±0.50 | mm | sınır kutusu xmin..xmax, θ=0 |
| V3 | sınır kutusu Y | -1107.99..885.99 | ±0.50 | mm | sınır kutusu ymin..ymax, θ=0 |
| V4 | sınır kutusu Z | -840.00..754.23 | ±0.50 | mm | sınır kutusu zmin..zmax, θ=0 |
| V5 | katı geçerliliği | 1 | 0 | adet | bütün katılar kapalı ve geçerliyse 1, değilse 0 |

Dayanak. Katı sayısı, üretim komutlarından sayıldı: yeni gövdeler, desen kopyaları, birleştirmede tüketilenler ve bileşen yerleşimleri (`kur.py`). 1566 katının hacmi elle toplanmadı: beklenen hacim, bu revizyonun üçgen ağından diverjans integraliyle hesaplandı. Bu yöntem B-rep hacim aracından ayrıdır, ama aynı geometriye dayanır; bu yüzden V1 bir aktarım ve bütünlük denetimidir, ölçülerin doğruluğunu D satırları gösterir. Elle sağlanan büyük gövdeler:

| gövde | formül | formül mm³ | ağ mm³ | fark % |
|---|---|---:|---:|---:|
| AnaMil_govde | π/4·65²·2105 | 6985036.7 | 6939967.3 | -0.645 |
| TH_motor_fan | π/4·262²·64.9 | 3498945.4 | 3497532.5 | -0.040 |
| TH_motor_govde | π/4·258²·380 − π/4·42.2²·60 | 19782192.4 | 19774381.8 | -0.039 |
| SA_ayak_00 | 80·80·758.15 | 4852480.0 | 4852480.0 | 0.000 |
| SA_taban_00 | π/4·110²·24.95 | 237107.8 | 237012.1 | -0.040 |

### STEP aktarım ölçütleri

STEP dosyası, onu yazan programdan ayrı bir CAD çekirdeğinde geri okunur ve kaynak modelle karşılaştırılır.

- Katı sayısı aynı, bütün katılar geçerli.
- Toplam hacim farkı en çok %0,1. OCCT, çok düğümlü spline yüzlerde (kamlar) hacim integralini %4'e kadar sapmayla hesaplıyor; tek gövde karşılaştırması bu yüzden üçgen ağ hacmiyle yapılır, sınır %0,7 (yaylarda kiriş payı).
- Sınır kutusu uçları ve seçilen D ölçüleri en çok 0,01 mm oynar. Bu, D tablosundaki en dar uzunluk toleransının (±0,02) yarısıdır.

## 6 · Malzeme ve üretim

Malzemeler yayımlanmamıştır. Hesaplarda çelik 7,85, döküm 7,2, alüminyum 2,7, bronz 8,8, karton 0,8 g/cm³ varsayıldı. Üretim yöntemi ve toleranslar kapsam dışı.

## 7 · İlgili bilgi kartları

Kart kullanılmadı. Kaynaklar OLCULER.md ve HESAPLAR.md dosyalarında.

| kart | durum | Sayılar satırı | değer ve birim | satırın kaynağı | bağlı R/D | CAD'de doğrula |
|---|---|---|---|---|---|---|

## 8 · Açık sorular

| id | soru | cevap gelmezse varsayım | kritik mi |
|---|---|---|---|
| Q1 | Makinenin gerçek zamanlama kartı (kam açıları) bulunabilir mi? | durak 200°, endeks 160°; yasalar OLCULER.md içindeki varsayımlar | hayır |
| Q2 | Bardak ölçüsü 12 oz dışında olacak mı? | Huhtamaki 50001881, 12 oz | hayır |
| Q3 | Ana mil tahrik motorunun gücü ve redüktör oranı biliniyor mu? | S1 planındaki yerleşim, oran tahrik.py | hayır |

## 9 · Değişiklik geçmişi

| tarih | revizyon | değişiklik |
|---|---|---|
| 2026-12-23 | r1 | İlk şartname |
| 2026-12-23 | r2 | Gövde ve kıskaç kamı düzeltmeleri (MODEL_LOG.md); D63 ve aktarım ölçütleri eklendi, D62 eşiği 0,03 mm'den 0,01 mm'ye indi, D14 ve D58'in ölçüm tarifi netleşti |
| 2026-12-24 | r3 | Eksik geri getirme yayları eklendi, zayıf olanlar büyütüldü (MODEL_LOG.md); D64-D66 ve Ek C eklendi, redüktörün çıkışı ana mile bağlandı |

## Ek A · Yasa tablosu

Mafsalların θ=0 değerine göre beklenen yer değiştirmesi (mm ya da °).

| mafsal | 0 | 30 | 60 | 90 | 120 | 150 | 180 | 210 | 240 | 270 | 300 | 330 | 360 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| J_SR_kanatA | 0.000 | 5.784 | 42.623 | 63.404 | 66.753 | 66.753 | 43.016 | 2.877 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| J_SR_kanatB | 0.000 | 1.267 | 31.708 | 62.148 | 66.753 | 66.753 | 43.016 | 2.877 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| J_SR_pabuc | 0.000 | 9.000 | 9.000 | 9.000 | 9.000 | 9.000 | 4.146 | -8.853 | -9.000 | -9.000 | -9.000 | -9.000 | 0.000 |
| J_DH_cekme | 0.000 | 1.918 | 22.250 | 42.582 | 44.500 | 44.500 | 34.524 | 9.976 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| J_di | 0.000 | 18.745 | 35.398 | 36.896 | 36.896 | 32.835 | 10.791 | -3.013 | -3.104 | -3.104 | -3.104 | -3.104 | 0.000 |
| J_ik | 0.000 | 12.278 | 25.900 | 29.811 | 29.811 | 29.631 | 20.358 | 4.376 | -2.186 | -2.189 | -2.189 | -2.189 | 0.000 |
| J_DS_k2 | 0.000 | 12.828 | 17.675 | 17.675 | 17.675 | 15.131 | 1.531 | -12.156 | -16.525 | -16.525 | -16.525 | -13.625 | 0.000 |
| J_AI_OK | 0.000 | 11.538 | 25.097 | 29.996 | 29.996 | 25.097 | 11.538 | 0.000 | -2.002 | -2.002 | -2.002 | -2.002 | 0.000 |
| J_AI_YG_kizak | 0.000 | 14.754 | 41.922 | 45.000 | 43.927 | 19.867 | 0.149 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| J_BS_pim | 0.000 | 0.000 | 0.000 | -12.508 | -12.508 | -12.508 | -12.508 | -12.508 | -12.508 | -9.493 | -0.327 | 0.000 | 0.000 |
| J_MT_mil3 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 2.271 | 6.974 | 7.900 | 7.900 |
| J_MT_kiskac2 | 0.000 | 0.000 | 0.000 | 0.000 | -2.791 | -14.910 | -15.000 | -15.000 | -15.000 | -15.000 | -15.000 | -15.000 | -15.000 |
| J_AT_itici_4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 4.039 | 9.904 | 10.000 |

## Ek B · İzin verilen girişimler

İş parçaları istasyona geldikleri halleriyle rijit çizilir. Takım kağıdı şekillendirirken bu gövdelerle iç içe geçer. Ad, gövde ya da bileşen adının başıdır.

| 1. ad | 2. ad | gerekçe | modül |
|---|---|---|---|
| DI_hava_giris | DI_hortum | hortum hava girişine takılıdır; uç kenarı 0,005 mm gömülür | isitma |
| DI1_hava_giris | DI1_hortum | hortum hava girişine takılıdır; uç kenarı 0,005 mm gömülür | isitma |
| AI_OK_kalip | IS_A2_govde | ön kıvırma kanalı kesik kenarı dışa kıvırır; iş parçası geldiği (kıvrılmamış) haliyle çizilidir | agiz_istasyon |
| AI_SK_kalip | IS_A3_govde | son kıvırma kanalı ön kıvrılmış kenarı 3,5 mm kıvrıma kapatır; iş parçası geldiği haliyle çizilidir | agiz_istasyon |
| SR_Kanat | IS_taslak3 | taslak geldiği düz haliyle çizilir; sarma takımı kağıdı mandrenin çevresine sarar | is_parcasi |
| SR_Cubuk | IS_taslak3 | taslak geldiği düz haliyle çizilir; sarma takımı kağıdı mandrenin çevresine sarar | is_parcasi |
| SR_pabuc | IS_taslak3 | taslak geldiği düz haliyle çizilir; sarma takımı kağıdı mandrenin çevresine sarar | is_parcasi |
| SR_pabuc | IS_taslak2 | pabuç, gelen düz taslağa taret durduktan sonra değer ve kağıdı mandrene kaldırır | is_parcasi |
| IK_merdane | IS_M4_govde | gövde alt ucu kıvrılmamış çizilir; makaralar bu payı içe kıvırır | is_parcasi |
| DS_merdane_tirtil | IS_M5_govde | tırtıllı merdane kıvrılmış dibi sıkıştırır; kağıt sıkışmamış kalınlığıyla çizilir | is_parcasi |

## Ek C · Geri getirme yayları

Etkin sarım sayısı hesaba girer; çizilen toplam sarım, iki uç sarımı da kapsar.

| izleyici | adet | tel Ø mm | dış Ø mm | etkin sarım |
|---|---:|---:|---:|---:|
| dip ısıtma ve ön dip ısıtma kızakları (DI_kizak, DI1_kizak) | 2 | 5 | 41 | 7 |
| dip son işlem, iki kızak arası | 2 | 7 | 38.1 | 9 |
| A sarma kanadı kolu (SR_CekmeA üstünden) | 1 | 7.5 | 57 | 14 |
| B sarma kanadı kolu (SR_CekmeB üstünden) | 1 | 7.5 | 57 | 14 |
| kağıt pabucu kızağı (SR_KagitKizagi) | 3 | 4.5 | 23.5 | 13 |
| sarma açma pimi (SR_AcmaPimi) | 1 | 6 | 39 | 6 |
| besleme açma pimi (BS_pim_kizak) | 2 | 3.5 | 22.5 | 6 |
| taslak ısıtıcıları (BS_is1, BS_is2; ayrı ayrı) | 2 | 3.5 | 28 | 4 |
| kıskaç segmanı (MT_segman) | 1 | 3.6 | 34.1 | 4 |
| dikiş kıskacı (MT_kiskac) | 1 | 5 | 29.5 | 9 |
| mandren mili geri yayı (MT_mil) | 1 | 4 | 44 | 3.5 |
| ağız kalıbı iticisi (AT_itici) | 1 | 3.5 | 38 | 4 |
| tampon-yağlama kolu (AI_YG_kartus) | 1 | 5 | 27 | 8 |
| transfer tutucusu sürgüsü (TT_surgu) | 2 | 2.286 | 15.875 | 10 |
