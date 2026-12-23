KARAR: REVISE (tur 1 / 3)

# REVIEW_R1 · pmc-1002 · r2

- Program: SolidCraft CLI 0.59.0, penceresiz (program kartı durumu: draft)
- Model: pmc-1002-r2.sc, SHA-256 `b484195a316425da08ca26aeff720f6d798a1cf415ff3f84ab95c71a701c20e6`. Ölçümler aynı özetli kopyada yapıldı, modele kaydedilmedi.
- Şartname: DESIGN_SPEC.md (r2, 2026-12-23)
- Tarih: 2026-12-24
- Hazırlayan: design-reviewer
- Ham değerler: [rechecked-r2.json](rechecked-r2.json)

Şartname tablosundaki 69 satırın hepsi geçti. Karşı test iki büyük bulgu verdi: üç sarma takipçisini kama geri bastıran hiçbir parça yok (RV1-1), dip son işlem yayı da makinenin belgeli hızında yetersiz (RV1-2). Modelde temas, iki yönlü kam bağlantısı yüzünden bozulmuyor; aynı parçalar üretilse makara kamdan ayrılır.

## Bulgular

| id | önem | bulgu | kanıt (ölçülen) | düzeltme |
|---|---|---|---|---|
| RV1-1 | büyük | `SR_KulPabuc`, `SR_KulA` ve `SR_KulB` takipçilerinin geri dönüş yayı ya da ikinci kam yüzü yok. | 300/dk hızda pabuç kızağı 2165 N aşağı kuvvet ister, ağırlığı 112 N. Kanat makaralarında temas kuvveti −1914 N'a iner. | Pabuç kızağına INST 98.1'deki yay çubuğu ve uzun yay; kanatlara yay ya da çift yüzlü kam. |
| RV1-2 | büyük | Dip son işlem yayları 300/dk hızda dayanım sınırını aşıyor. Hesapta kullanılan kütle ve strok da montaja uymuyor. | Ø5 telde 1278 MPa, sınır 870 MPa. HESAPLAR.md 1794 MPa ve "yetersiz" yazıyor. | Hesabı iki kızağa göre düzelt, teli kalınlaştır. Aynı zarfta Ø7 tel 466 MPa verir. |
| RV1-3 | küçük | Yay hesabı öteki yaylı takipçileri kapsamıyor. | Açma pimi, gövde kenar ısıtıcısı, kıskaç segmanı ve tampon yaylarının kuvveti HESAPLAR.md'de yok. | Tabloya bu yayları da ekle. |
| RV1-4 | küçük | Redüktör gövdesinin içi boş, çıkışı ana mile bağlayan parça çizilmemiş ve bu yazılmamış. | `AnaMil_govde` ile redüktör gövdesi arası 0.998 mm; içeride dişli ya da göbek yok. | Çıkış göbeğini çiz ya da redüktörü OLCULER.md'de satın alınan kapalı birim olarak yaz. |
| RV1-5 | küçük | `PMC-1002/Yerlesim.dxf` kaynak özet listesinde yok. | Listedeki 109 özet tutuyor; bu dosya listede geçmiyor. | Dosyayı `girdi/kaynak-dosyalar.csv` listesine ekle. |
| RV1-6 | küçük | Sarma çubukları her turda kendi ekseni etrafında biraz döner, bu dönme birikir. | 35 tur sonunda A çubuğu 2.14°, B çubuğu 3.16°. `SR_CubukB_rot_basi`, `SR_KanatB_pim` içine ağda 0.012 mm giriyor; ilk turda girişim yok. | Küresel uçlardan birini kardan mafsal yap ya da çubuğun kendi dönmesini kilitle. |
| RV1-7 | küçük | Tutucu makarası, durakta iki açma pabucuna D62 sınırının biraz üstünde giriyor. | Kesin 2V/A: `SR_pim_pabucu` 0.00257 mm (θ=248°), `BS_pim_pabuc` 0.00204 mm (θ=60°). Ağ derinliği 0.01 mm altında olduğundan D62 sayısına girmiyor. | Makara ile pabuç arasına 0.01 mm boşluk ver ya da çifti Ek B'ye yaz. |

### RV1-1 · Sarma takipçilerinde geri dönüş yok

- **İlgili:** R1, R3, R4; D27, D43, D44, D45 hareketleri.
- **Konum:** sarma istasyonu, `SR_CaprazMil` üzerindeki tek yüzlü kamlar (`SR_kam_pabuc`, `SR_kam_A`, `SR_kam_B`).
- **Beklenen:** makaranın kama bastığı kuvvet, 300 bardak/dk hızda çevrimin her açısında sıfırdan büyük.
- **Ölçülen:** aşağıdaki tablo. Kütleler model hacminden (7.8 g/cm³), ivmeler 1° adımlı konumlardan alındı.

| takipçi | kütle, kg | 300/dk en kötü an | temasın kaybolduğu açı | yaysız dayandığı hız |
|---|---:|---|---:|---:|
| pabuç kızağı | 11.42 | θ=14°, kızakta 2165 N açık | 46° | 66.5/dk |
| kanat A | 4.1 | θ=166°, makarada −1911 N | 89° | 46/dk |
| kanat B | 4.1 | θ=166°, makarada −1914 N | 89° | 46/dk |

- Pabuç bu sırada henüz mandrene değmiyor: θ=1-13° arasında üst konuma 8.2-0.9 mm yol var. Mandren tepkisi onu durdurmaz.
- Modeldeki bütün yay gövdelerini listeledim. Sarma istasyonunda yalnız çubukların içindeki `SR_CubukA_yay` ve `SR_CubukB_yay` var; ikisi de aşırı yük yayı, külbütörü geri çekmez.
- Bu istasyon için kullanılan INST 98.1 belgesindeki 503-716 çizimi (`PMC-1002/Servis/L63-01.png`) kızağın içinde yay çubuğunu (kalem 9) ve uzun yayı (kalem 31) gösteriyor. Modeldeki `SR_kizak_govde` dolu; bu iki parça yok.
- Eksik, HESAPLAR.md'nin "Bilinen farklar" ve "Kapsam dışı" bölümlerinde yazmıyor. "Kızakları kamda tutan yaylar" tablosu yalnız DI, DI1 ve DS kızaklarını içeriyor.
- **Düzeltme sorumlusu:** cad-modeler (yay, çubuk, kanat geri dönüşü); ölçü ve hesap için ana oturum (OLCULER.md, HESAPLAR.md).
- **Tekrar testi:** üç takipçide 0-360° boyunca 1° adımla temas kuvveti. 300/dk hızda hepsi sıfırdan büyük, yay gerilmesi 870 MPa'nın altında olmalı. Yeni parçalarla D62 taraması yinelenmeli.

### RV1-2 · Dip son işlem yayı yetersiz

- **İlgili:** R1, R4; D37, D38, D49 hareketleri.
- **Konum:** `DS_yay_arka`, `DS_yay_orta`, `DS_yay_on` (sağ ve sol), `DS_yay_takozu` ile `DS_k2_catal` arasında.
- **Beklenen:** 300/dk hızda (S1 belgesindeki azami üretim hızı) iki kızak da kamda kalmalı, gerilme HESAPLAR.md'deki 870 MPa sınırını aşmamalı.
- **Ölçülen:** yaylar iki kızağın arasında durduğu için kısalma 21.3 mm değil, göreli yol olan 12.9 mm. hesap.py iki kızağı 59 kg'lık tek kütle sayıyor. Doğru koşul, 42.14 kg'lık 1. kızak ve 17.46 kg'lık 2. kızak için ayrı ayrı yazılır.

| hız | iki yaydan gereken, N | önyük, N/yay | en büyük kuvvet, N/yay | gerilme, MPa (Ø5, 9 sarım) |
|---|---:|---:|---:|---:|
| 300/dk | 2840 | 1293 | 1545 | 1278 |
| 330/dk | 3437 | 1621 | 1873 | 1549 |

- Bu hesapla Ø5 tel yaklaşık 248/dk hıza kadar yeter; HESAPLAR.md 210/dk diyor. İki sonuç da 300/dk'nın altında.
- Belgelenen zarf (Ø38.1 × 175.5, SB 235.1) daha kalın teli alır. Tel çapı varsayım olduğundan belge değişmez.
  - Ø7, 9 sarım: 466 MPa (300/dk), 567 MPa (330/dk)
  - Ø7.5, 11 sarım: 381 MPa (300/dk), 465 MPa (330/dk)
- **Düzeltme sorumlusu:** ana oturum (hesap.py, HESAPLAR.md), ardından cad-modeler (tel çapı).
- **Tekrar testi:** iki kızağın temas kuvveti 300/dk hızda her açıda sıfırdan büyük, gerilme 870 MPa'nın altında; sıkışık boy en kısa yay boyundan küçük; D62 yeniden.

### Küçük bulguların sorumlusu ve tekrar testi

| id | ilgili | sorumlu | tekrar testi |
|---|---|---|---|
| RV1-3 | R4 | ana oturum | HESAPLAR.md'de her yaylı takipçi için gereken kuvvet, önyük ve gerilme |
| RV1-4 | R1, R3 | cad-modeler ya da ana oturum | redüktör çıkışı ile ana mil arasında temas, ya da OLCULER.md'de kapalı birim kaydı |
| RV1-5 | R7 | ana oturum | listedeki özet ile dosyanın özeti aynı |
| RV1-6 | R1, R6 | cad-modeler | 35 tur sonunda çubuklar başlangıç açısına 0.01° içinde döner |
| RV1-7 | R6, D62 | cad-modeler ya da ana oturum | aynı iki çiftte kesin ortak hacim sıfır, ya da Ek B satırı |

## Yeniden ölçüm tablosu

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | mandren ekseni yüksekliği Z | 266.70 | ±0.05 | 266.70 | 0.00 | mm | GEÇTİ | istasyon 4 mandreninin burnu (MT_burun_4) dış uç halka yüzünün alan merkezi Z; koni ekseni denetimi 266.69999999999965 |
| D2 | dip hazırlama zımba ekseni yüksekliği Z | 266.827 | ±0.02 | 266.83 | 0.00 | mm | GEÇTİ | DH_zimba_gomlek R 44.45 dış yüzünün ekseni, Z |
| D3 | transfer-mandren eksen uzaklığı | 556.60 | ±0.05 | 556.60 | 0.00 | mm | GEÇTİ | EN_T_mil ve EN_M_mil alt uç yüzlerinin alan merkezleri arası yatay uzaklık; silindir eksenleriyle 556.6000003325607 |
| D4 | mandren-ağız eksen uzaklığı | 620.20 | ±0.05 | 620.20 | 0.00 | mm | GEÇTİ | EN_M_mil ve EN_A_mil alt uç yüzlerinin alan merkezleri arası yatay uzaklık; silindir eksenleriyle 620.1999995022613 |
| D5 | ana mil çapı | 65.00 | ±0.05 | 65.00 | 0.00 | mm | GEÇTİ | AnaMil_govde uç yüzünün alanından çap (2·√(alan/π)); silindir yüzünden 65.0 |
| D6 | ana mil ekseni Z | -334.00 | ±0.05 | -334.00 | 0.00 | mm | GEÇTİ | AnaMil_govde uç yüzünün alan merkezi Z |
| D7 | kaide plakası kalınlığı | 31.75 | ±0.02 | 31.75 | 0.00 | mm | GEÇTİ | SA_kaide üst ve alt düzlem yüzleri arası uzaklık (model.faces) |
| D8 | kaide plakası boyu X | 2452.00 | ±0.05 | 2452.00 | 0.00 | mm | GEÇTİ | SA_kaide ±X yan düzlem yüzleri arası uzaklık (model.faces) |
| D9 | ayar ayakları arası X | 2489.20 | ±0.05 | 2489.20 | 0.00 | mm | GEÇTİ | ayar vidaları SA_ayar_00 ve SA_ayar_10 silindir eksenleri arası X; ayak tabanlarıyla 2489.2 |
| D10 | mandren adedi | 7 | 0 | 7 | 0 | adet | GEÇTİ | MT_mandren_* gövdeleri; ağırlık merkezlerinin taret ekseni çevresindeki ardışık açı aralıkları [51.429, 51.429, 51.429, 51.429, 51.429, 51.429, 51.429] |
| D11 | ağız kalıbı adedi | 7 | 0 | 7 | 0 | adet | GEÇTİ | AgizTareti oluşumundaki AT_kalip gövdeleri; açı aralıkları [51.429, 51.429, 51.429, 51.429, 51.429, 51.429, 51.429] |
| D12 | transfer tutucusu adedi | 5 | 0 | 5 | 0 | adet | GEÇTİ | TT_cene yerleşimleri (TT_cene_govde kopyaları); açı aralıkları [72.0, 72.0, 72.0, 72.0, 72.0] |
| D13 | transfer takipçisi sap çapı | 22.225 | ±0.02 | 22.23 | 0.00 | mm | GEÇTİ | EN_T_makara1 sapının uç yüz alanından çap; silindir yüzünden 22.224999999999653 |
| D14 | bitmiş bardak boyu | 111.30 | ±0.05 | 111.30 | 0.00 | mm | GEÇTİ | IS_A4_govde ağ köşelerinin koni ekseni (model.faces) doğrultusundaki yayılımı |
| D15 | bitmiş bardak ağız dış çapı | 89.60 | ±0.10 | 89.58 | -0.02 | mm | GEÇTİ | IS_A4_govde kesin sınır kutusu Z boyu (inspect.measure); ağdan 89.5764465332031 |
| D16 | itici segman kanalı-omuz uzaklığı | 48.18 | ±0.03 | 48.18 | 0.00 | mm | GEÇTİ | AT_itici_pimi: omuz düzlemi (alan 1270.262) ile segman kanalının uçtaki düzlemi arası, düzlem normali boyunca |
| D17 | mandren tareti endeks adımı | -51.4286 | ±0.01 | -51.43 | 0.00 | ° | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; MandrenTareti'nin gövde dönmesi θ=360 |
| D18 | ağız tareti endeks adımı | 51.4286 | ±0.01 | 51.43 | 0.00 | ° | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; AgizTareti'nin gövde dönmesi θ=360 |
| D19 | transfer tareti endeks adımı | 72.0000 | ±0.01 | 72.00 | 0.00 | ° | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; TransferTareti'nin gövde dönmesi θ=360 |
| D20 | mandren tareti durakta dönme | 0.00 | ±0.02 | 0.00 | 0.00 | ° | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; θ 0-200 arasındaki 201 konumun en büyük mutlak dönmesi (yalnız altı açıda 0.00014706013016195133) |
| D21 | ağız tareti durakta dönme | 0.00 | ±0.02 | 0.00 | 0.00 | ° | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; θ 0-200 arasındaki 201 konumun en büyük mutlak dönmesi (yalnız altı açıda 0.00014706013016472548) |
| D22 | transfer tareti durakta dönme | 0.00 | ±0.02 | 0.00 | 0.00 | ° | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; θ 0-200 arasındaki 201 konumun en büyük mutlak dönmesi (yalnız altı açıda 0.00020588418222345023) |
| D23 | istasyon milleri / ana mil oranı | 360.00 | ±0.01 | 360.00 | 0.00 | ° | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; sekiz istasyon milinin dönmesi, 360'tan en çok ayrılan: {'J_mil_DI': 360.0, 'J_mil_DI1': 360.0, 'J_mil_DH': 360.0, 'J_mil_DS': 360.0, 'J_mil_IK': 360.0, 'J_mil_OK': 360.0, 'J_mil_SK': 360.0, 'J_mil_YG': 360.0} |
| D24 | içe kıvırma kafası dönüşü, çevrim başına | 720.00 | ±0.05 | 720.00 | 0.00 | ° | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; IK_kafa'nın bağıl dönmesi, açılmış |
| D25 | dip son işlem iği dönüşü, çevrim başına | 1800.00 | ±0.05 | 1800.00 | 0.00 | ° | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; DS_ig'in bağıl dönmesi, açılmış |
| D26 | besleme kafası adımı | 90.00 | ±0.01 | 90.00 | 0.00 | ° | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; BS_kafa'nın dönmesi |
| D27 | sarma pabucu stroku | 18.00 | ±0.02 | 18.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_SR_pabuc: mutlak(θ=100 − θ=280); bütün çevrimde en büyük−en küçük 18.002367923314125 |
| D28 | sarma açma pimi stroku | 12.508 | ±0.02 | 12.51 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_SR_pim: mutlak(θ=150 − θ=0); bütün çevrimde en büyük−en küçük 12.513595488824327 |
| D29 | dip çekme stroku | 44.50 | ±0.02 | 44.50 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_DH_cekme: mutlak(θ=110 − θ=0); bütün çevrimde en büyük−en küçük 44.50008818201159 |
| D30 | dip kesme zımbası stroku | 13.60 | ±0.02 | 13.60 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_DH_zimba en büyük (θ=30) − en küçük (θ=210), 361 konum |
| D31 | 1. dip ısıtıcı stroku | 40.00 | ±0.03 | 40.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_di1: mutlak(θ=80 − θ=215); bütün çevrimde en büyük−en küçük 40.000341548664885 |
| D32 | 2. dip ısıtıcı stroku | 40.00 | ±0.03 | 40.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_di: mutlak(θ=80 − θ=215); bütün çevrimde en büyük−en küçük 40.0003415528825 |
| D33 | içe kıvırma arabası stroku | 32.00 | ±0.03 | 32.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_ik: mutlak(θ=93 − θ=242); bütün çevrimde en büyük−en küçük 32.00011354171921 |
| D34 | ön kıvırma stroku | 32.00 | ±0.03 | 32.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_AI_OK: mutlak(θ=97 − θ=232); bütün çevrimde en büyük−en küçük 32.00017919386827 |
| D35 | son kıvırma stroku | 32.00 | ±0.03 | 32.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_AI_SK: mutlak(θ=97 − θ=232); bütün çevrimde en büyük−en küçük 32.00017919021931 |
| D36 | tampon-yağlama stroku | 45.00 | ±0.03 | 45.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_AI_YG_kizak: mutlak(θ=80 − θ=0); bütün çevrimde en büyük−en küçük 45.000247350143695 |
| D37 | dip son işlem 1. kızak stroku | 21.30 | ±0.02 | 21.30 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_DS_k1: mutlak(θ=100 − θ=280); bütün çevrimde en büyük−en küçük 21.300336459576304 |
| D38 | dip son işlem 2. kızak göreli stroku | 12.90 | ±0.02 | 12.90 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; (J_DS_k2−J_DS_k1): mutlak(θ=100 − θ=280) |
| D39 | itici stroku | 10.00 | ±0.02 | 10.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_AT_itici_4: mutlak(θ=360 − θ=0); bütün çevrimde en büyük−en küçük 10.00045973808703 |
| D40 | mandren mili uzaması | 7.90 | ±0.05 | 7.90 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_MT_mil3: mutlak(θ=0 − θ=360); bütün çevrimde en büyük−en küçük 7.902798215443542 |
| D41 | dikiş kıskacı kapanma stroku | 15.00 | ±0.05 | 15.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_MT_kiskac2: mutlak(θ=0 − θ=180); bütün çevrimde en büyük−en küçük 15.000101109911213 |
| D42 | tutucu makarası açma stroku | 12.00 | ±0.05 | 12.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_TT_surgu_3: mutlak(θ=0 − θ=60); bütün çevrimde en büyük−en küçük 12.000078452301295 |
| D43 | yasa sapması: A sarma kanadı | 0.00 | ±0.05 | 0.00 | 0.00 | ° | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_SR_kanatA, 13 açı; en büyük fark θ=120 |
| D44 | yasa sapması: B sarma kanadı | 0.00 | ±0.05 | 0.00 | 0.00 | ° | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_SR_kanatB, 13 açı; en büyük fark θ=120 |
| D45 | yasa sapması: sarma pabucu | 0.00 | ±0.05 | 0.01 | 0.01 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_SR_pabuc, 13 açı; en büyük fark θ=240 |
| D46 | yasa sapması: dip çekme | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_DH_cekme, 13 açı; en büyük fark θ=180 |
| D47 | yasa sapması: 2. dip ısıtıcı | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_di, 13 açı; en büyük fark θ=210 |
| D48 | yasa sapması: içe kıvırma arabası | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_ik, 13 açı; en büyük fark θ=180 |
| D49 | yasa sapması: dip son 2. kızak | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_DS_k2, 13 açı; en büyük fark θ=210 |
| D50 | yasa sapması: ön kıvırma | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_AI_OK, 13 açı; en büyük fark θ=330 |
| D51 | yasa sapması: tampon | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_AI_YG_kizak, 13 açı; en büyük fark θ=150 |
| D52 | yasa sapması: besleme açma pimi | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_BS_pim, 13 açı; en büyük fark θ=240 |
| D53 | yasa sapması: mandren 4 mil uzaması | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_MT_mil3, 13 açı; en büyük fark θ=300 |
| D54 | yasa sapması: mandren 3 kıskacı | 0.00 | ±0.05 | 0.01 | 0.01 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_MT_kiskac2, 13 açı; en büyük fark θ=120 |
| D55 | yasa sapması: ağız kalıbı 5 iticisi | 0.00 | ±0.05 | 0.00 | 0.00 | mm | GEÇTİ | θ 0-360, 1° adımlı motion.export konumlarından; J_AT_itici_4, 13 açı; en büyük fark θ=330 |
| D56 | kıskaç çenesi ile mandreni arasındaki açı, en büyük | 0.00 | ±0.10 | 0.00 | 0.00 | ° | GEÇTİ | θ=0: 7 çenenin kesin ağırlık merkezi (inspect.measure) yönü ile en yakın mandrenin ağ ağırlık merkezi yönü farkı |
| D57 | eksantrik pim uzaklığı | 12.00 | ±0.02 | 12.00 | 0.00 | mm | GEÇTİ | 7 kopyada MT_eks_plaka ve MT_eks_pim silindir eksenleri arası yatay uzaklık, 12'den en çok ayrılan |
| D58 | eksantrik itme makarasının mil piminden ayrılması, en büyük | 0.00 | ±0.10 | 0.00 | 0.00 | mm | GEÇTİ | θ=0,90,180,270, 7 kopya: bilezik ekseninin MT_mil_pim iç uç düzlemine uzaklığı − 14; 361 konumda en büyük 2.786098658447145e-07 (θ=319) |
| D59 | transfer globoid kamı en küçük kaburga-makara açıklığı | 0.018 | ±0.017 | 0.01 | 0.00 | mm | GEÇTİ | θ=0: EN_T_globoid_kam ile 10 makaranın her biri inspect.clearance (tolerance 1e-7), en küçük: EN_T_makara1; girişim yok; 1 mm'den yakın: 4 |
| D60 | mandren globoid kamı en küçük kaburga-makara açıklığı | 0.018 | ±0.017 | 0.02 | 0.00 | mm | GEÇTİ | θ=0: EN_M_globoid_kam ile 7 makaranın her biri inspect.clearance (tolerance 1e-7), en küçük: EN_M_makara7; girişim yok; 1 mm'den yakın: 2 |
| D61 | ağız globoid kamı en küçük kaburga-makara açıklığı | 0.018 | ±0.017 | 0.02 | 0.00 | mm | GEÇTİ | θ=0: EN_A_globoid_kam ile 7 makaranın her biri inspect.clearance (tolerance 1e-7), en küçük: EN_A_makara1; girişim yok; 1 mm'den yakın: 2 |
| D62 | çevrim boyunca izin listesi dışında kalan girişim sayısı | 0 | 0 | 0 | 0 | adet | GEÇTİ | kendi taramam: 361 konum (1°), 9563 yakın çift, 1024445 çift-konum, FCL + Manifold ağ; derinliği 0.01 mm üstünde 319 çift, 16'sı Ek B'de; kalan 303 çift, ağda en derin oldukları açılarda (46 farklı açı) toplam 360 inspect.clearance ölçümüyle ölçüldü, en büyük kesin derinlik 0.00016676013445508913 mm; clearance'ın sonuç vermediği 5 sıkı geçme model.faces yarıçap ve eksenleriyle denetlendi (en büyük 0.000145 mm) |
| D63 | birbirine değmeyen parçalardan oluşan gövde sayısı | 0 | 0 | 0 | 0 | adet | GEÇTİ | GLB ağında 1 µm'ye yuvarlanıp birleştirilen köşelerle bağlantısız parça sayısı 1'den büyük gövdeler (1488 gövde) |
| V0 | katı sayısı | 1488 | 0 | 1488 | 0 | adet | GEÇTİ | eval çıktısındaki katı gövde sayısı; GLB ağındaki gövde sayısı 1488 |
| V1 | toplam hacim | 505557647.5 | ±0.5% | 505663747.1 | 106099.6 | mm³ | GEÇTİ | 1488 gövdenin eval hacimlerinin toplamı; ağ hacmi toplamı 505559500.1495875 |
| V2 | sınır kutusu X | -1095.96..1958.00 | ±0.50 | -1095.96..1958.00 | 0.00 / 0.00 | mm | GEÇTİ | gövde sınır kutularının (eval) birleşimi, θ=0; ağ köşelerinden [-1095.95654296875, 1958.0] |
| V3 | sınır kutusu Y | -1107.99..885.99 | ±0.50 | -1108.00..886.00 | -0.01 / 0.01 | mm | GEÇTİ | gövde sınır kutularının (eval) birleşimi, θ=0; ağ köşelerinden [-1107.9918212890625, 885.9917602539062] |
| V4 | sınır kutusu Z | -840.00..754.23 | ±0.50 | -840.00..754.23 | 0.00 / 0.00 | mm | GEÇTİ | gövde sınır kutularının (eval) birleşimi, θ=0; ağ köşelerinden [-840.0, 754.2278442382812] |
| V5 | katı geçerliliği | 1 | 0 | 1 | 0 | adet | GEÇTİ | eval: 1488 gövdenin hepsi closed=true, atlanan açık gövde 0 |

Sonuç: 69 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.

Kritik satırlarda ayrı referans seçildi: silindir eksenleri yerine uç yüzlerin alan merkezi, ayak ekseni yerine ayar cıvatası, mafsal değeri yerine gövde konumu, 1. mandren yerine 4. mandren.

D62 için ayrı bir tarama yazdım: 361 açı, 9563 yakın çift, 1 024 445 çift konumu. Ağda 0.01 mm'yi aşan 319 çiftin 16'sı Ek B'de. Kalan 303 çift, ağda en derin oldukları açılarda kesin yüzeyle ölçüldü (46 farklı açı, toplam 360 ölçüm). En büyük derinlik 0.000167 mm (`EN_A_globoid_kam` ile `AnaMil_govde`). Kesin ölçümün sonuç vermediği beş sıkı geçme, silindir yarıçapı ve ekseniyle denetlendi; eksen kaçıklığı en çok 0.000145 mm.

## Görünüşler

- [views/pmc-1002-r2-izo.png](views/pmc-1002-r2-izo.png): bütün makine
- [views/pmc-1002-r2-kesit-x0.png](views/pmc-1002-r2-kesit-x0.png): mandren tareti mili, globoid kam ve takipçi
- [views/pmc-1002-r2-kesit-x-236.png](views/pmc-1002-r2-kesit-x-236.png): sarma kızağı ve kanat çubuğu. Dolu kızak gövdesi (RV1-1) burada görülüyor.
- [views/pmc-1002-r2-kesit-y0.png](views/pmc-1002-r2-kesit-y0.png): mandren ve ağız taretleri, son kıvırma, redüktör. Boş redüktör gövdesi (RV1-4) burada görülüyor.
- [views/pmc-1002-r2-kesit-z267.png](views/pmc-1002-r2-kesit-z267.png): mandren ekseni düzlemi, bütün istasyonlar
- [views/pmc-1002-r2-kesit-z-334.png](views/pmc-1002-r2-kesit-z-334.png): ana mil düzlemi, kamlar ve zincirler

Altı görüntü de açılıp bakıldı. Kopuk ya da ters yönde duran parça görülmedi. y0 kesitinin sol üstündeki seyrek noktalar, kesilip atılan besleyicinin yerinde kalan çizim artığıdır.

## R1

**Kısmen karşılandı.** Tek girdi `J_ana`. Üç taret adım başına −51.428571°, 51.428571° ve 72.0° döner; sekiz istasyon mili çevrimde bir tur atar (D17-D26). Motor kasnağından istasyonlara kadar zincir, kayış ve dişliler, redüktörün içi dışında (RV1-4) birbirine bağlı. Montaj hareket olarak çalışıyor ve senkron. RV1-1 ve RV1-2 yüzünden bu hareket belgeli hızda parçaların kendisiyle sürdürülemez.

Modeli 35 tur (12600°) da sürdüm; hiç takılmadı. Bakılan 36 durakta üç taretin açı hatası 5e-13° altında. İkinci turda sabit istasyonlar ilk turdaki yolunu yineledi, taret kolları sıradaki kolun hareketini devraldı. 35 tur sonunda sarma çubukları (RV1-6) ve oranı tam tur olmayan dönen parçalar dışında her şey başlangıç konumunda.

## R2

**Karşılandı.** Mandren taretinde sıra: dip hazırlama −40.7°, ön ısıtma −92.4°, sarma −143.9°, dip ısıtma, içe kıvırma, dip son işlem, devir −349.6°. Ağız taretinde: tampon-yağlama, ön kıvırma 293.3°, son kıvırma 344.7°, boş durak, tahliye 88°. Sıra S1 planının 2. sayfasıyla aynı. 7, 7 ve 5 kollu taretlerin kolları eşit aralıklı (D10-D12).

## R3

**Kısmen karşılandı.** OLCULER.md 375 kaydı B, Ö, H ve V sınıflarına ayırıyor. B sınıfındaki başlıca değerleri INST 106.1, SB 229.1, SB 217.2, SB 194.1, SB 235.1 ve S1 belgelerinden denetledim; modelle tutuyor. Eksik olan, INST 98.1'de çizili sarma yayının modele girmemesi ve bunun yazılmaması (RV1-1).

## R4

**Kısmen karşılandı.** Hız, ivme, moment ve bardak geometrisi hesapları var. Kendi ivme hesabım tabloyla yaklaşık yüzde 5 içinde: pabuç 199.4 (tabloda 201.5), sarma pimi 442.8 (462.9), besleme pimi 349.5 (358.4) m/s². DI ve DI1 yayları için aynı 778 MPa çıktı. DS yayı hesabı yanlış ve sonucu açık bırakılmış (RV1-2), öteki yaylar hesaplanmamış (RV1-1, RV1-3).

## R5

**Karşılandı.** D27-D58 satırları geçti. Yasa satırlarında en büyük sapma 0.0078 (D54); mandren kıskacı, itici ve tutucu strokları nominalde.

## R6

**Karşılandı, iki küçük bulguyla (RV1-6, RV1-7).** D62 sıfır, D59-D61 boşlukları 0.013156, 0.018081 ve 0.018011 mm. r1 doğrulamasındaki kıskaç makarası girişimleri kapandı: `MT_segman_parcasi` ve `MT_halka_rampa` bu taramada makaraya hiç girmedi. r1'deki iki parçalı 12 gövde de kapandı; 1488 gövdenin hepsi tek kabuk.

## R7

**Karşılandı.** Çalışma ayrı klasörde, kaynak betikleri `kaynak/` altında. `girdi/kaynak-dosyalar.csv` içindeki 109 özetin hepsi kaynak dosyalarla aynı. `Yerlesim.dxf` listede yok, ama `PMC-1002-Kaynaklar.zip` içindeki kopyasıyla aynı (RV1-5).

## Karşı test

**Soru:** tablo geçtiği halde makine çalışmaz mı? Şartname hareketi ölçüyor, kuvveti ölçmüyor. Kam bağlantısı modelde iki yönlü olduğundan yayı olmayan bir takipçi de kamdan ayrılmaz. Bu yüzden önce teması, sonra teması tutan kuvveti ölçtüm.

1. **Temas (geçti).** Makara ile kam yüzü arası 3° adımla bütün çevrimde ölçüldü. İstasyon ve segman makaralarında en çok 0.064 mm, eksantrik makaralarında 0.024 mm, itici pimlerinde 0.027 mm. Bu değerler ağ kirişinden gelir. Kıskaç makaraları kıskaç kapalıyken 0.467-0.535 mm açık; bu aralık tasarımda var (`MT_halka_ara` 0.5).
2. **Kuvvet (kaldı).** Kütle, atalet ve 1° adımlı konumlardan makara kuvveti hesaplandı. Yay gövdeleri tek tek listelendi. Sonuç RV1-1 ve RV1-2.
3. **Açma pimleri (küçük).** `SR_AcmaPimi` ve `BS_pim_kizak` için kendi yayları yok; kalkıkken onları tutucu yayları geri iter. Ø2.286 telli iki yay 870 MPa sınırında 479 N verir. Tutucu sürgüsüyle birlikte 300/dk hızda sarma piminde 1072 N, besleme piminde 537 N gerekiyor. Sınır hızlar sırasıyla 203/dk ve 284/dk. Model parçaları dolu gövde olduğundan bu sonuç kütleye duyarlı; RV1-3 kapsamında hesaplanmalı.

Öteki denemeler:

- **İş parçaları (geçti).** Taslaklar transfer taretiyle, bardaklar mandren ve ağız taretiyle birlikte gidiyor. Kıskaç çenesi dikişin tam üstünde; kapalıyken gövdeye 0.405 mm, açıkken 15.27 mm uzak.
- **Endeks sırasında açıklık (geçti).** θ=200-360° arasında en yakın takım: DI 27.8, DI1 32.8, DH 26.9, IK 11.3, ön kıvırma 10.5, son kıvırma 8.2, tampon 37.4 mm. En dar yer dip son merdanesi ile gelen bardak: θ=340°'de 0.728 mm.
- **Tahrik zinciri (geçti).** Kasnak, kayış, zincir ve dişli çiftleri arasındaki boşluk 0-0.4 mm. Tek kesinti redüktörün içi (RV1-4).
- **Havada duran parça (geçti).** Bütün gövdeler en çok 1.05 mm aralıkla birbirine bağlı.
- **Çevrim sonu (geçti).** θ=360° yerleşimi θ=0° ile 0.02 mm içinde aynı; sonraki bardak kesintisiz başlıyor.
- **35 tur (küçük bulgu).** Taretler ve istasyonlar kaymıyor, sarma çubukları kayıyor: tur başına A 0.057°, B 0.089° (RV1-6).

## Ölçüm farkı

VERIFY_R2.md ve measured-r2.json, rechecked-r2.json yazıldıktan sonra açıldı. Sonradan rechecked-r2.json içinde yalnız D62 satırının açıklama metni düzeltildi (ölçüm sayısı açı sayısı diye yazılmıştı); hiçbir değer değişmedi. İki ölçümde de 69 satır geçti. Altmış dört satır 0.000001 içinde aynı. Kalan beş satır:

| id | bu inceleme | doğrulayıcı | neden |
|---|---:|---:|---|
| V1 | 505663747.1466624 | 505663747.1466607 | toplama sırasındaki yuvarlama |
| D14 | 111.299833 | 111.299784 | ben ağ köşelerini, doğrulayıcı kenar uçlarını izdüşürdü |
| D20 | 0.000413 | 0.000147 | ben 201 durak açısının, doğrulayıcı 6 açının en büyüğünü aldı |
| D21 | 0.000413 | 0.000147 | aynı |
| D22 | 0.000579 | 0.000206 | aynı |

D62 iki ölçümde de 0. En büyük derinlik bende 0.000167 mm, doğrulayıcıda 0.00023 mm (`MT_segman_kami` ile `AnaMil_govde`). Bu çift, kesin ölçümün sonuç vermediği beş sıkı geçmeden biri: ben silindir yarıçapını, doğrulayıcı ince ağı kullandı. Ek B sayısı bende 16, onda 18, çünkü iki hortum çifti 0.0049 mm ile 0.01 mm eşiğimin altında kaldı.

Doğrulayıcının bulduğu iki eşik altı girişimi kesin yüzeyle yineledim. Sonuç aynı: ortak hacim 0.022458 ve 0.017117 mm³. Neden, açma pimlerinin durakta kayması: `J_SR_pim` θ=40-250° arasında 12.5045'ten 12.5120 mm'ye çıkıyor. RV1-7 olarak yazıldı.

## Öneriler

Karara girmeyen notlar:

- Dip son merdanesinin bardağa girişindeki 0.73 mm açıklık dar; kızak birkaç derece geç ilerlerse rahatlar.
- Zincir ve kayış boyları tam diş değil (örneğin DH zinciri 43.35 bakla, OK-SK kayışı 133.45 diş). HESAPLAR.md bunu yazıyor. Gergi makarası eklenirse kapanır.
- Doğrulayıcının notu: `IK_makara_plaka` hacmi r1'e göre 620 mm³ azalmış, MODEL_LOG.md değişiklik listesinde yok. Hacmi ben ölçmedim; günlükte adının geçmediğini denetledim.
- STEP dosyası bu klasörde henüz yok. Onaydan sonra onaylanan modelin aynısından üretilmeli.
