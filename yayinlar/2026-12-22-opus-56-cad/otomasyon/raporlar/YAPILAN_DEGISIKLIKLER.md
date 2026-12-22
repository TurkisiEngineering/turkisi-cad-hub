# YAPILAN DEĞİŞİKLİKLER (hesap bulgularından modele)

`KUVVET_GUC.md` ilk tahrik düzenini denetler ve K1–K9 bulgularını verir. Bu dosya, bulguların modelde nasıl karşılandığını anlatır.
Ölçüler CAD'den okundu (sınır kutusu, θ = 0). Gerilme ve kuvvetler analitik hesaptır. Sınır değerler tipik değerdir, katalogdan doğrulanmadı.

| no | ilk bulgu | modelde yapılan | CAD ölçümü | yeni durum (analitik) |
|---|---|---|---|---|
| K1 | HTD5M 15 mm kayış yetersiz | HTD8M 36:72, 30 mm kayış | kasnak diş üstü Ø90,17 ve Ø181,91; eksen aralığı 178,29 mm; kayış eni 30 mm | sınırlayıcı kayarken 14,3 N/mm, sınır 16 (tipik değer, servis katsayısı uygulanmadı): yeterli. Küçük kasnakta sarım 150°, kavrayan 15 diş |
| K2 | redüktör mili Ø14 yetersiz | Ø20 mil | Ø20,00, boy 98 mm | gereken Ø14,9: yeterli |
| K3 | pres ve kaldırma kolu burcu 12 mm yetersiz | pres göbeği 30, kaldırma göbeği 20 mm | burç boyu 31 ve 22 mm | 13,1 ve 11,9 MPa, sınır 25: yeterli |
| K4 | H7/p6 geçme 1500 N ile preslenmez | **r3: burç POM-C, 20 +0,090 / +0,045, 5 mm kılavuzlu.** Model nominal ölçüde (Ø20 / Ø20), sıkılık modelde yok | burç Ø20, kılavuz Ø19,80 x 5 mm | en çok 1 371 N, pres 1 500 N: yeterli. Malzeme değerleri tahmin (`GUNCEL_HESAP.md` 8) |
| K5 | ara mil Ø20 sınırda | K1 ile kasnak kuvveti düştü | Ø20,00 | gereken Ø17,3: yeterli |
| K6 | tork sınırlayıcı ve fren yok | ara milde sürtünmeli sınırlayıcı (Ø70 disk, baskı plakası, disk yay, ayar somunu) | sürtünme diski Ø70 x 2,5 mm | hedef ayar 110 N·m (ana mil). Gereken sıkma 2,5–6,1 kN, µ değerine bağlı; disk yay stok ölçüsü seçilmedi (`GUNCEL_HESAP.md` 5). Fren yalnız satın alma notudur |
| K7 | pres aşırı yükü sınırlayıcıyla korunmuyor | r1: çekme çubuğuna yaylı kovan. **r2: r1 yayı 1 300 N ön yükü taşımıyordu, yerine Ø6 tel, Ø30 ortalama çap, 12 sarım kondu; kovan Ø37 deliğe büyütüldü** | yay dış çapı 36, boy 109,8 mm | ağızda sıkışmada yay 16,6 mm esner, makara 3 345 N, Hertz 1 018 MPa, pim 273 MPa: yeterli |
| K8 | z60 kaması 20 mm göbekte yetersiz | göbek 30 mm | kama boyu 31 mm | sınırlayıcı kayarken 81 MPa, sınır 100: yeterli |
| K9 | öteki kamlar tek başına sıkışırsa aşırı yüklenir | **r3: yedi kolda makara pimi Ø10 yerine Ø12** | pim ve makara deliği Ø12 | en elverişli açıda 211–293 MPa, sınır 300: yeterli. **Kısmen açık:** kol başına kaçma elemanı yok, iki kamda Hertz basıncı sınırın üstünde (`GUNCEL_HESAP.md` 11) |

## r2'de yapılanlar (bağımsız denetimin bulguları)

| no | bulgu | modelde yapılan | sonuç |
|---|---|---|---|
| D1 | pres koruma yayı ön yükü taşımıyordu | yeni yay ve büyütülmüş kovan (K7 satırı) | gerilme oranı 0,38 ön yükte, 0,44 sıkışmada; sınır 0,50 |
| D2 | z20 dişlinin, 36 diş kasnağın ve sınırlayıcı göbeğinin mil bağlantısı yoktu | iki DIN 6885 kama ve bir Ø6x25 pim | en yüksek 75 MPa yüzey basıncı, pimde 67 MPa kesme |
| D3 | tabla sıkışırsa Cenevre pimi ve helis dişli aşırı yüklenir | helis dişli göbeğine Ø2 pirinç kesme pimi | pim 14–19 N·m'de kırılır; Cenevre pimi 60 MPa, dişli 67 MPa'da kalır |
| D4 | uzun yaylarda burkulma | üç kılavuz pim uzatıldı | kaldırma, kaldırıcı ve burç yayları pimle kılavuzlu |
| D5 | platform yayının sarımları birbirine çok yakındı | sarım sayısı azaltıldı | `yaylar.py` tablosu |
| D6 | muhafaza panelleri, kirişler, dikmeler ve kapı bağlantısızdı | takozlar, köşebentler, menteşe kanatları ve vidalar | parça listesi 11 numaralı grup |
| D7 | koç içi disk yay paketi raporda vardı, modelde yoktu | tasarımdan çıkarıldı | çekme çubuğu yayı ince engelde de koç kuvvetini 8,3 kN ile sınırlar |

## r3'te yapılanlar (tasarım incelemesi turu 1)

| no | bulgu | modelde yapılan | sonuç |
|---|---|---|---|
| D8 | RV1-01: parça, kilidin tek yönde tuttuğu aralıkta yuvaya iniyor; yuva ağzında pah yok | 1 mm yuva pahı, konik yuvaya oturan mandal pimi | oynama en çok 0,44 mm, yakalama 1,05 mm |
| D9 | RV1-02: S5 probu eksik burcu ayırt edemiyor | prob ucu 2 mm aşağıda, yayla geri itilir; göstergeye sınır çizgileri | burçlu ve burçsuz parça arasında 2 mm fark |
| D10 | RV1-03: S2 pilotu merkezlemiyor, bastırmıyor | pilot Ø19,96 ve yaylı bastırma halkası | halka parçaya 1 mm yay yoluyla basar |
| D11 | RV1-04: burç zımba değene kadar tutulmuyor | burca 5 mm kılavuz ve pah; burç kanaldan parçaya düşer, zımba oturmasını sağlar | burç üstü Z 415, zımba omzu Z 415 |
| D12 | RV1-05: pres geçmeyi tamamlayamıyor | burç malzemesi ve toleransı değişti | K4 satırı |
| D13 | RV1-06: 45 mm parçada üç çarpışma | bıçak, oluk ağzı ve kule vidaları `workpiece_diameter` ifadesine bağlandı | `PARAMETRE_TESTI.md` |
| D14 | RV1-07: kaldırıcı ile oluk arasında parça desteksiz | oluğa düz ağız eklendi, tabla payı kavisli kesildi | ağırlık merkezi kaldırıcıdan ayrılırken parça oluğa 7,2 mm binmiş olur |
| D15 | RV1-08: yuva yük altında 0,30 mm iniyor | örs yükseltildi, aralık 0,08 mm | burç çıkıklığı en çok 0,08 mm |
| D16 | RV1-09: makara pimi sınırı aşıyor | Ø12 pim | K9 satırı |

r4'te bir düzeltme daha yapıldı:

| no | bulgu | modelde yapılan | sonuç |
|---|---|---|---|
| D17 | burç kolunun yay ayağı, Ø12 olan pim deliğine 0,5 mm giriyor (üreticinin tam statik kontrolü) | delik yay ayağından sonra yeniden açıldı | kol–pim çakışması 11,66 mm³'ten 0'a indi |

r5'te eksik bağlantı elemanları tamamlandı:

| no | bulgu | modelde yapılan | sonuç |
|---|---|---|---|
| D18 | S5 ibresi prob miline bağlı değil (bağımsız ölçüm) | Ø2,8 muylu, gösterge plakasına kulak ve 2 vida | aralık 0,034 mm'den 0'a indi |
| D19 | tahliye oluğu ve burç kanalı ayaklarına değmiyor (bağlantı taraması) | ayaklar uzatıldı; oluk kaynaklı, kanal 3 pimli | aralıklar 0,19 ve 0,5 mm'den 0'a indi |
| D20 | tabla, yatak kapağı, örs, robot kolu, motor, redüktör, kasnak ve ayaklarda vida yok (boş delik taraması) | 29 vida, 6 saplama | boş vida deliği kalmadı |

Bu elemanlar dönen tablaya yaklaşık 12 g, robot koluna 15 g, üst platforma 9 g ekler. Hareketli kütlelerin yanında küçüktür; tork hesabı bu yüzden yeniden yapılmadı.

r6'da bağımsız ölçümün bulguları giderildi:

| no | bulgu | modelde yapılan | sonuç |
|---|---|---|---|
| D21 | presin çekme çubuğu çatallara yalnız alnıyla değiyor, çekme taşıyamaz | M10 diş, 14 mm kavrama, Ø3 emniyet pimi | en büyük 3 070 N'da dişte 53 MPa, pim deliğinde 95 MPa (analitik, çentik etkisi hariç) |
| D22 | tabla ve gösterge vidalarında kısa kavrama | M6x25 ve M3x10 | 1,7 ve 2,3 çap |
| D23 | burç kanalı pim deliği duvarı yarıyor | önde Ø3 pimler, tabanda biten delikler | duvar en az 1 mm |
| D24 | kayış gergisi için 1,75 mm yol var | bir motor plakası vidası redüktör ayağından uzağa alındı | 8 mm yol |
| D25 | redüktör mili deliğine değmiyor; acil stop butonu yalnız yüzünden değiyor | delik Ø20; butona Ø22 gövde | aralık 0 |

## Kapama yayları (dokuz kam)

Yaylar `hesap/yaylar.py` ile boyutlandırıldı (basma yayı, EN 10270-1 SH, G = 81 500 N/mm²). Raporun "tek yay iki iş" düzeni kullanıldı: kavrama yayı kol ile gövde arasındadır.
SolidCraft montajında yay şekil değiştirmez. Bu yüzden her yay **çevrimdeki en sıkışık boyunda ve gövdeye sabit** çizildi. Kol geri çekildiğinde görüntüde yay ile tabla arasında stroka kadar boşluk görünür; gerçekte yay uzar.

| yay | tel x ort. çap x sarım | çizilen boy [mm] | ön yük / en çok [N] | τ / Rm | statik sonuç |
|---|---|---|---|---|---|
| Kavrama | 4,0 x 26 x 9,5 | 50,6 | 292 / 492 | 0,41 | uygun (< 0,50) |
| Kaldirma | 1,6 x 14 x 13,5 | 54,7 | 53 / 73 | 0,41 | uygun (< 0,50) |
| Pres | 3,2 x 22 x 12,0 | 52,6 | 237 / 336 | 0,44 | uygun (< 0,50) |
| Salinim | 2,8 x 20 x 13,0 | 53,6 | 164 / 233 | 0,40 | uygun (< 0,50) |
| Burc | 2,0 x 16 x 12,5 | 55,7 | 88 / 118 | 0,41 | uygun (< 0,50) |
| Kaldirici | 1,6 x 14 x 13,5 | 60,7 | 53 / 64 | 0,36 | uygun (< 0,50) |
| Platform | 2,8 x 20 x 14,0 | 55,5 | 204 / 259 | 0,44 | uygun (< 0,50) |
| Magazin | 2,5 x 22 x 15,0 | 53,0 | 100 / 130 | 0,32 | uygun (< 0,50) |
| Itici | 2,5 x 22 x 16,5 | 54,0 | 90 / 114 | 0,28 | uygun (< 0,50) |

Kavrama yayı ilk denemede 10,5 sarımdı; tel aralığı teğet kaldığı için çekirdek reddetti, 9,5 sarıma indirildi.

## Şartnameden sapmalar

- Kasnak dişleri sadeleştirilmiş trapez profildir, gerçek HTD8M yay profili değildir. Program kütüphanesinde HTD8M yok.
- Motor ve redüktör zarf modelidir (satın alınan ünite), içi yok.
- Yaylı parçaların teması çözülmez: S2 halkası, S5 probu ve mandal pimi serbest ve temas konumunda ayrı ayrı örneklendi (şartname Q6).

## Kütle tahminleri ile CAD kütleleri

**Bu bölümdeki torklar ilk yay düzeni içindir ve güvenli taraftadır.** Modeldeki düzende analitik tepe tork 61,0 N·m'dir (`GUNCEL_HESAP.md` 1).

CAD kütleleri son dosyadan okundu. Takım kütlesine kol payı elle eklendi (analitik tahmin). `guc.py` bir kopyada bu değerlerle yeniden çalıştırıldı.

| hareketli takım | raporda [kg] | CAD kütlesi + kol payı [kg] |
|---|---|---|
| robot (dikey hareket eden bütün parçalar) | 3,7 | 2,6 |
| üst platform | 2,7 | 2,4 |
| tahliye kaldırıcı | 0,8 | 0,7 |
| tahliye itici | 0,9 | 1,0 |
| döner tabla (parça ve burçlar hariç) | 7,0 (parçalar dahil) | 7,1; altı parça ve burçla 8,2 |

| sonuç | tahmini kütleyle | CAD kütlesiyle | sınıf |
|---|---|---|---|
| tepe ana mil torku | 75,8 N·m | 76,5 N·m (θ = 203°) | analitik hesap |
| RMS tork | 23,3 N·m | 23,5 N·m | analitik hesap |
| ana milde tepe / ortalama güç | 238 / 23 W | 240 / 23 W | analitik hesap |
| motor tepe torku | 1,93 N·m | 1,94 N·m | analitik hesap |

Fark % 1'in altında, motor ve sınırlayıcı seçimi değişmez. Tabla kütlesi yaklaşık % 17 fazla çıktı; tabla ana mil torkunda en çok 0,93 N·m pay aldığı için etkisi küçüktür. İş parçaları hariç makine r3'te 190,9 kg, r5'te 192,2 kg'dır (CAD, atanan malzemelerle).
