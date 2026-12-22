# YAPILAN DEĞİŞİKLİKLER (hesap bulgularından modele)

`KUVVET_GUC.md` ilk tahrik düzenini denetler ve K1–K9 bulgularını verir. Bu dosya, bulguların modelde nasıl karşılandığını anlatır.
Ölçüler CAD'den okundu (sınır kutusu, θ = 0). Gerilme ve kuvvetler analitik hesaptır. Sınır değerler tipik değerdir, katalogdan doğrulanmadı.

| no | ilk bulgu | modelde yapılan | CAD ölçümü | yeni durum (analitik) |
|---|---|---|---|---|
| K1 | HTD5M 15 mm kayış yetersiz | HTD8M 36:72, 30 mm kayış | kasnak diş üstü Ø90,17 ve Ø181,91; eksen aralığı 178,29 mm; kayış eni 30 mm | sınırlayıcı kayarken 14,3 N/mm, sınır 16: yeterli |
| K2 | redüktör mili Ø14 yetersiz | Ø20 mil | Ø20,00, boy 98 mm | gereken Ø14,9: yeterli |
| K3 | pres ve kaldırma kolu burcu 12 mm yetersiz | pres göbeği 30, kaldırma göbeği 20 mm | burç boyu 31 ve 22 mm | 13,1 ve 11,9 MPa, sınır 25: yeterli |
| K4 | H7/p6 geçme 1500 N ile preslenmez | model nominal ölçüde (Ø20 / Ø20), geçme modelde yok | iş parçası ve burç Ø20 | **AÇIK:** imalatta H7/m6 ve 2–6 µm sıkılığa eşleştirme gerekir. p6 kalırsa 2 756–4 133 N gerekir, bu pres yetmez |
| K5 | ara mil Ø20 sınırda | K1 ile kasnak kuvveti düştü | Ø20,00 | gereken Ø17,3: yeterli |
| K6 | tork sınırlayıcı ve fren yok | ara milde sürtünmeli sınırlayıcı (Ø70 disk, baskı plakası, disk yay, ayar somunu) | sürtünme diski Ø70 x 2,5 mm | ayar 110 N·m (ana mil). Frenli motor satın alma notudur, modelde fren ayrı parça değil |
| K7 | pres aşırı yükü sınırlayıcıyla korunmuyor | çekme çubuğuna ön yüklü yaylı kovan (`Kalip_yayi`) | yay dış çapı 31,0, boy 109,8 mm | burç ağızda sıkışırsa makara 3 070 N, Hertz 977 MPa: yeterli |
| K8 | z60 kaması 20 mm göbekte yetersiz | göbek 30 mm | kama boyu 31 mm | sınırlayıcı kayarken 81 MPa, sınır 100: yeterli |
| K9 | öteki kamlar tek başına sıkışırsa aşırı yüklenir | yapılmadı | - | **AÇIK:** makara pimi 364–507 MPa (sınır 300). Bu kollara yaylı kaçma ya da kesme pimi gerekir |

## Kapama yayları (dokuz kam)

Yaylar `hesap/yaylar.py` ile boyutlandırıldı (basma yayı, EN 10270-1 SH, G = 81 500 N/mm²). Raporun "tek yay iki iş" düzeni kullanıldı: kavrama yayı kol ile gövde arasındadır.
SolidCraft montajında yay şekil değiştirmez. Bu yüzden her yay **çevrimdeki en sıkışık boyunda ve gövdeye sabit** çizildi. Kol geri çekildiğinde görüntüde yay ile tabla arasında stroka kadar boşluk görünür; gerçekte yay uzar.

| yay | tel x ort. çap x sarım | çizilen boy [mm] | ön yük / en çok [N] | τ / Rm | sonuç |
|---|---|---|---|---|---|
| Kavrama | 4,0 x 26 x 9,5 | 50,6 | 292 / 492 | 0,41 | uygun (< 0,50) |
| Kaldirma | 1,6 x 14 x 13,5 | 54,7 | 53 / 73 | 0,41 | uygun (< 0,50) |
| Pres | 3,2 x 22 x 12,0 | 52,6 | 237 / 336 | 0,44 | uygun (< 0,50) |
| Salinim | 2,8 x 20 x 13,0 | 53,6 | 164 / 233 | 0,40 | uygun (< 0,50) |
| Burc | 2,0 x 16 x 12,5 | 55,7 | 88 / 118 | 0,41 | uygun (< 0,50) |
| Kaldirici | 1,6 x 14 x 13,5 | 60,7 | 53 / 64 | 0,36 | uygun (< 0,50) |
| Platform | 2,8 x 20 x 16,5 | 55,5 | 204 / 251 | 0,43 | uygun (< 0,50) |
| Magazin | 2,5 x 22 x 15,0 | 53,0 | 100 / 130 | 0,32 | uygun (< 0,50) |
| Itici | 2,5 x 22 x 16,5 | 54,0 | 90 / 114 | 0,28 | uygun (< 0,50) |

Kavrama yayı ilk denemede 10,5 sarımdı; tel aralığı teğet kaldığı için çekirdek reddetti, 9,5 sarıma indirildi.

## Şartnameden sapmalar

- Muhafaza panelleri 3, 4 ve 5 mm (ölçülen 3,0 / 4,0 / 4,9). Şartname bölüm 6 hepsi için 5 mm yazar.
- Kasnak dişleri sadeleştirilmiş trapez profildir, gerçek HTD8M yay profili değildir. Program kütüphanesinde HTD8M yok.
- Motor ve redüktör zarf modelidir (satın alınan ünite), içi yok.
- Bilyalı mandalın bilyası geri çekilmiş konumda sabit çizildi. Son dosyada θ = 0, 20, 40 ve 75°'de çakışma yok. Gerçekte bilya duruşta 1,2 mm dışarı çıkıp yuvaya oturur; bu hareket modellenmedi.

## Kütle tahminleri ile CAD kütleleri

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

Fark % 1'in altında, motor ve sınırlayıcı seçimi değişmez. Tabla kütlesi yaklaşık % 17 fazla çıktı; tabla ana mil torkunda en çok 0,93 N·m pay aldığı için etkisi küçüktür. İş parçaları hariç makine 190,9 kg'dır (CAD, atanan malzemelerle).
