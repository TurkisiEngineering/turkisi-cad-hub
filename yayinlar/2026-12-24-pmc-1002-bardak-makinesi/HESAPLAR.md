# PMC-1002 modeli: mühendislik hesapları

Hesaplar üretim hızı 300 bardak/dk ve tasarım hızı 330 bardak/dk için yapıldı. Çevrim, ana milin bir turudur. `kaynak/hesap.py` aynı sayıları yeniden üretir.

Bu sayılar modelin kendi geometrisinden ve varsayılan malzemelerden çıkar. PMC'nin yayımladığı bir tork, kuvvet ya da güç değeri bulunamadı.

## Zaman

Durak 200°, endeks 160° alındı (V).

| büyüklük | 300/dk | 330/dk |
|---|---|---|
| çevrim | 0,2 s | 0,1818 s |
| durak | 0,1111 s | 0,101 s |
| endeks | 0,0889 s | 0,0808 s |

## Taret endeksleri

Hareket yasası değiştirilmiş sinüs: Cv = 1,7596, Ca = 5,528. Tork T = J·α. Makara kuvveti, bütün yükün tek makaraya geldiği varsayımıyla üst sınırdır; ivme tepesinde itici yanakta iki makara vardır.

**300 bardak/dk**

| taret | J, kg·m² | tepe hız, rad/s | tepe ivme, rad/s² | taret momenti, N·m | kam mili momenti, N·m | makara kuvveti, N | Hertz, MPa | basınç açısı orta / dış uç |
|---|---|---|---|---|---|---|---|---|
| transfer | 0,414 | 24,88 | 879,2 | 364,3 | 161,9 | 3639 | 647 | 42,4° / 49,1° |
| mandren | 4,7 | 17,77 | 628 | 2951,7 | 936,7 | 18577 | 832 | 26,3° / 31,7° |
| ağız | 1,703 | 17,77 | 628 | 1069,7 | 339,5 | 8405 | 674 | 34° / 41,6° |

**330 bardak/dk**

| taret | J, kg·m² | tepe hız, rad/s | tepe ivme, rad/s² | taret momenti, N·m | kam mili momenti, N·m | makara kuvveti, N | Hertz, MPa | basınç açısı orta / dış uç |
|---|---|---|---|---|---|---|---|---|
| transfer | 0,414 | 27,36 | 1063,8 | 440,8 | 195,9 | 4403 | 712 | 42,4° / 49,1° |
| mandren | 4,7 | 19,55 | 759,9 | 3571,6 | 1133,4 | 22478 | 915 | 26,3° / 31,7° |
| ağız | 1,703 | 19,55 | 759,9 | 1294,4 | 410,8 | 10170 | 742 | 34° / 41,6° |

Hertz sınırı 1568-1646 (Sandex, kam ≥50 HRC) MPa. Transfer kamının makara dış ucundaki basınç açısı 45° pratik sınırını aşar; orta yarıçapta aşmaz. Taretler küçük olduğu için kabul edildi, gerçek bir tasarımda makara boyu kısaltılmalı ya da endeks açısı büyütülmelidir.

## Ana mil

Yalnız taret ataletlerinden gelen tepe moment 1997,3 N·m (300/dk) ve 2416,7 N·m (330/dk). Ø65 milde burulma gerilmesi 37 ve 44,8 MPa. Tepe güç 62,74 ve 83,51 kW. Üç kamın tepelerinin aynı ana denk geldiği varsayıldı. Bu güç taretleri hızlandırırken alınır, yavaşlatırken geri verilir; ortalama güç ya da motor gücü değildir. Gerçek makinede volan ve ana mil ataleti bu gidiş gelişi karşılar. Sürtünme, işlem kuvvetleri ve istasyon kamları bu sayılarda yok.

## Atalet ve kütle

Taret kütleleri: mandren 211 kg, ağız 131,6 kg, transfer 58,5 kg. Modellenen parçaların toplamı 3593 kg. Hacimler modelin ağından, yoğunluklar varsayımdan (çelik 7,85, döküm 7,2, alüminyum 2,7 g/cm³).

## İstasyon hareketleri

| hareket | tepe hız, m/s (300) | tepe ivme, m/s² (300) | tepe hız, m/s (330) | tepe ivme, m/s² (330) |
|---|---|---|---|---|
| dip çekme zımbası | 1,57 | 98,4 | 1,72 | 119,1 |
| dip bandı ilerlemesi | 2,67 | 162,6 | 2,94 | 196,7 |
| 1. dip ısıtıcı | 1,49 | 99,2 | 1,64 | 120 |
| 2. dip ısıtıcı | 1,49 | 99,2 | 1,64 | 120 |
| içe kıvırma arabası | 1,01 | 57,3 | 1,11 | 69,3 |
| dip son işlem 1. kızak | 0,9 | 67,8 | 0,99 | 82,1 |
| dip son işlem 2. kızak (göreli) | 1,17 | 188,6 | 1,28 | 228,2 |
| sarma pabucu | 1,43 | 201,5 | 1,57 | 243,8 |
| tutucu pimi (sarma) | 1,8 | 462,9 | 1,98 | 560,1 |
| tutucu pimi (besleme) | 1,58 | 358,4 | 1,74 | 433,6 |
| kıskaç halka segmanı | 1 | 115,6 | 1,1 | 139,9 |
| mandren mili uzaması | 0,31 | 22,1 | 0,34 | 26,8 |
| tampon-yağlama | 1,9 | 143,3 | 2,09 | 173,4 |
| ön kıvırma | 0,89 | 44,1 | 0,98 | 53,4 |
| son kıvırma | 0,89 | 44,1 | 0,98 | 53,4 |
| gövde kenar ısıtıcısı | 0,99 | 123,8 | 1,08 | 149,8 |
| devirde bardak yolu | 3,98 | 239,4 | 4,38 | 289,7 |

## Makarayı kamda tutan yaylar

Tek yüzlü kamla sürülen her izleyici bir yayla geri getirilir. Kam yalnız itebilir; izleyiciyi kamdan ayıran atalet kuvvetini yay karşılar. İki yüzlü (eşlenik) kamla sürülen istasyonlarda (dip hazırlama, içe kıvırma, ön ve son kıvırma) yay gerekmez.

Hesap modelin kendisinden yapılır (`kaynak/kuvvet.py`): kütle ve atalet momentleri parçaların ağından, ivmeler SolidCraft'ın bir çevrimlik konumlarından gelir. Birlikte hareket eden kol, çubuk ve kızak tek eşdeğer kütleye indirgenir, yayın kendi kütlesinin üçte biri eklenir. Sarma kanatlarında kol açısı ve kızak yüksekliği iki ayrı giriştir; kuvvet sanal işle bulunur.

Yay hızı G·d⁴/(8·D³·n), G = 81 500 MPa. Kayma gerilmesi Wahl düzeltmelidir. Sınır 870 MPa: Cr-Si yay telinin çekme dayanımının (≈1930 MPa) 0,45 katı (V). Önyük, teması %10 payla koruyan en küçük değerdir, yay başına en az 50 N. Yay adetleri ve dış ölçüleri belgede olanlar OLCULER.md'de B sınıfındadır; tel çapları ve sarım sayıları hesaptan seçildi (H).

| izleyici | yay | adet | yay stroku, mm | eşdeğer kütle, kg |
|---|---|---|---|---|
| dip ısıtma kızağı | tel Ø5, dış Ø41, 7 etkin sarım | 2 | 40 | 14,48 |
| ön dip ısıtma kızağı | tel Ø5, dış Ø41, 7 etkin sarım | 2 | 40 | 14,32 |
| dip son işlem, iki kızak arası | tel Ø7, dış Ø38,1, 9 etkin sarım | 2 | 12,9 | 59,02 |
| sarma kanadı A | tel Ø7,5, dış Ø57, 14 etkin sarım | 1 | 85,41 | – |
| sarma kanadı B | tel Ø7,5, dış Ø57, 14 etkin sarım | 1 | 85,41 | – |
| kağıt pabucu kızağı (kanatlarla) | tel Ø4,5, dış Ø23,5, 13 etkin sarım | 3 | 18 | 10,29 |
| sarma açma pimi | tel Ø6, dış Ø39, 6 etkin sarım | 1 | 12,51 | 1,98 |
| besleme açma pimi | tel Ø3,5, dış Ø22,5, 6 etkin sarım | 2 | 12,52 | 1,53 |
| taslak ısıtıcısı 1 | tel Ø3,5, dış Ø28, 4 etkin sarım | 2 | 14 | 4,72 |
| taslak ısıtıcısı 2 | tel Ø3,5, dış Ø28, 4 etkin sarım | 2 | 14,01 | 4,88 |
| kıskaç segmanı | tel Ø3,6, dış Ø34,1, 4 etkin sarım | 1 | 15,5 | 1,9 |
| dikiş kıskacı | tel Ø5, dış Ø29,5, 9 etkin sarım | 1 | 15 | 6,43 |
| mandren mili (geri yayı) | tel Ø4, dış Ø44, 3,5 etkin sarım | 1 | 7,9 | 2,12 |
| ağız kalıbı iticisi | tel Ø3,5, dış Ø38, 4 etkin sarım | 1 | 10 | 0,48 |
| tampon-yağlama kolu | tel Ø5, dış Ø27, 8 etkin sarım | 1 | 16,04 | 21,85 |
| transfer tutucusu sürgüsü | tel Ø2,286, dış Ø15,875, 10 etkin sarım | 2 | 12 | 0,93 |

**300 bardak/dk**

| izleyici | gereken toplam kuvvet, N | θ, ° | yay hızı, N/mm | önyük, N/yay | en büyük kuvvet, N/yay | gerilme, MPa | sonuç |
|---|---|---|---|---|---|---|---|
| dip ısıtma kızağı | 1443 | 204 | 19,5 | 50 | 830 | 734 | yeterli |
| ön dip ısıtma kızağı | 1427 | 204 | 19,5 | 50 | 830 | 734 | yeterli |
| dip son işlem, iki kızak arası | 2873 | 169 | 90,4 | 463 | 1629 | 510 | yeterli |
| sarma kanadı A | 1511 | 166 | 19 | 484 | 2106 | 772 | yeterli |
| sarma kanadı B | 1512 | 166 | 19 | 534 | 2155 | 790 | yeterli |
| kağıt pabucu kızağı (kanatlarla) | 2015 | 15 | 46,9 | 50 | 893 | 654 | yeterli |
| sarma açma pimi | 903 | 33 | 61,2 | 247 | 1013 | 504 | yeterli |
| besleme açma pimi | 530 | 64 | 37,1 | 50 | 515 | 745 | yeterli |
| taslak ısıtıcısı 1 | 539 | 14 | 26 | 50 | 414 | 731 | yeterli |
| taslak ısıtıcısı 2 | 556 | 341 | 26 | 50 | 414 | 731 | yeterli |
| kıskaç segmanı | 194 | 112 | 15,1 | 86 | 319 | 624 | yeterli |
| dikiş kıskacı | 748 | 111 | 48,1 | 135 | 857 | 564 | yeterli |
| mandren mili (geri yayı) | 47 | 311 | 11,6 | 50 | 142 | 259 | yeterli |
| ağız kalıbı iticisi | 23 | 314 | 9,3 | 50 | 143 | 336 | yeterli |
| tampon-yağlama kolu | 971 | 120 | 74,7 | 50 | 1249 | 761 | yeterli |
| transfer tutucusu sürgüsü | 404 | 33 | 11,1 | 93 | 226 | 821 | yeterli |

**330 bardak/dk**

| izleyici | gereken toplam kuvvet, N | θ, ° | yay hızı, N/mm | önyük, N/yay | en büyük kuvvet, N/yay | gerilme, MPa | sonuç |
|---|---|---|---|---|---|---|---|
| dip ısıtma kızağı | 1746 | 204 | 19,5 | 199 | 979 | 866 | yeterli |
| ön dip ısıtma kızağı | 1727 | 204 | 19,5 | 189 | 969 | 857 | yeterli |
| dip son işlem, iki kızak arası | 3476 | 169 | 90,4 | 794 | 1959 | 614 | yeterli |
| sarma kanadı A | 1836 | 166 | 19 | 649 | 2270 | 832 | yeterli |
| sarma kanadı B | 1838 | 166 | 19 | 713 | 2334 | 856 | yeterli |
| kağıt pabucu kızağı (kanatlarla) | 2459 | 15 | 46,9 | 81 | 924 | 676 | yeterli |
| sarma açma pimi | 1097 | 33 | 61,2 | 460 | 1227 | 610 | yeterli |
| besleme açma pimi | 645 | 64 | 37,1 | 50 | 515 | 745 | yeterli |
| taslak ısıtıcısı 1 | 662 | 14 | 26 | 50 | 414 | 731 | yeterli |
| taslak ısıtıcısı 2 | 684 | 341 | 26 | 50 | 414 | 731 | yeterli |
| kıskaç segmanı | 238 | 112 | 15,1 | 115 | 348 | 680 | yeterli |
| dikiş kıskacı | 919 | 111 | 48,1 | 309 | 1031 | 678 | yeterli |
| mandren mili (geri yayı) | 57 | 311 | 11,6 | 50 | 142 | 259 | yeterli |
| ağız kalıbı iticisi | 28 | 314 | 9,3 | 50 | 143 | 336 | yeterli |
| tampon-yağlama kolu | 1175 | 120 | 74,7 | 131 | 1330 | 811 | yeterli |
| transfer tutucusu sürgüsü | 491 | 33 | 11,1 | 140 | 273 | 994 | yetersiz |

| izleyici | yayın yettiği en yüksek hız, bardak/dk |
|---|---|
| transfer tutucusu sürgüsü | 305 |
| dip ısıtma kızağı | 330 |
| ön dip ısıtma kızağı | 330 |
| sarma kanadı B | 335 |
| tampon-yağlama kolu | 340 |
| sarma kanadı A | 345 |
| kağıt pabucu kızağı (kanatlarla) | 370 |
| taslak ısıtıcısı 2 | 370 |
| dikiş kıskacı | 370 |
| taslak ısıtıcısı 1 | 375 |
| dip son işlem, iki kızak arası | 390 |
| sarma açma pimi | 390 |
| kıskaç segmanı | 415 |
| besleme açma pimi | 420 |
| mandren mili (geri yayı) | 700 |
| ağız kalıbı iticisi | 700 |

300 bardak/dk'da bütün yaylar yeterli. En düşük sınır transfer tutucusu sürgüsü: 305 bardak/dk. 330 bardak/dk'da yetmeyen: transfer tutucusu sürgüsü. Transfer tutucusunun yayı servis bülteninde ölçülü verildiği için değiştirilmedi.

Bu bir ön hesaptır: sürtünme, yay titreşimi ve kağıdı bastırma kuvveti yok. Model kızakları dolu gövde olduğundan gerçek parçadan ağırdır, bu da sonucu güvenli yana iter. Hareket denetimi bu hesaptan bağımsızdır, çünkü modelde teması kam bağlantısı sağlar.

## Bardak ve taslak

Yarı koniklik 6,04°. Taslak iç yarıçapı 275,93 mm, dış yarıçapı 404,34 mm, açısı 37,88° ve 1,348° dikiş bindirmesi. Dip diski kesim çapı 73,4 mm. Silme hacim 421,5 ml. Dip kesme kuvveti üst tahmini 6,86 kN; 0,45 mm kartonun deney verisinden, dip kartonu 0,30 mm olduğundan gerçek kuvvet daha düşüktür.

## Yöntem kaynakları

- Endeks hareketi ve kam momenti: Sandex indeksleyici kataloğu formülleri.
- Hertz çizgi teması: 190,7·√(Q·Σρ/l), Sandex ve NTN.
- Hız, ivme, basınç açısı, Hertz katsayısı, taslak açınımı ve yerleşim, modeli yapmayan bir denetçi tarafından ayrı bir yolla yeniden hesaplandı. Bulduğu farklar düzeltildi: dip son 2. kızak yasası, atalet yoğunlukları ve eksen taşıması, segman kamı eğriliği, itici ve pim strokları, yay kuvveti. O denetim deneme ataletleriyle yapılmıştı; buradaki moment, kuvvet ve güç sayıları modelin gerçek kütleleriyle hesaplandı. Yay tablosu, ikinci revizyonun bağımsız tasarım incelemesi beş izleyicide geri getirme yayı olmadığını gösterince yeniden yazıldı.

## Bilinen ve modelde bırakılan farklar

Bağımsız denetim aşağıdakileri de buldu. Yerleşimi ve zamanlamayı bozmadıkları için model değiştirilmedi.

| konu | modelde | bağımsız okuma ya da hesap |
|---|---|---|
| mandren tareti gövde yarıçapı, mm | 150 | 141 (S1 planı) |
| ağız tareti gövde yarıçapı, mm | 145 | 154 (S1 planı) |
| ağız kalıbı flanşı, mm | 120 | 133 |
| içe kıvırma ray aralığı, mm | 155,5 | ≈166 (US5556364A Şekil 10) |
| dip kıvrımı payı, mm | 9,6 (≈420° kıvrım) | 360° için ≈7,9 yeter |
| besleyici kayışı, diş | 68,2 | tam diş olmalı; öteki zincir ve kayışlar da yuvarlanmadı |
| dip hazırlama kamı basınç açısı | 31,6° | 30° pratik sınırın az üstünde |
| DS karton sabitleri | 276,0 / 404,4 / 37,86° / 69,8 | 275,93 / 404,34 / 37,88° / 69,75 (yuvarlama) |
| endeks takipçi çapları | mandren 2½ in, ağız 2¼ in (fotoğraf ölçeği) | SB 082.1 2 in ve 1½ in yazıyor, ama makine modeli belirtmiyor |
| DXF'teki istasyon kolları | S1'e göre | projedeki eski DXF kolları S1'den 2,5° sapıyor; S1 esas alındı |

## Kapsam dışında kalanlar

- Zincir ve kayış boyları standart diş sayısına yuvarlanmadı; gergi makaraları modelde yok.
- Isıtıcıların ısı hesabı, kağıt gerilmesi ve yapışma süresi hesaplanmadı.
- Yatak ömrü ve titreşim hesaplanmadı.
- Redüktör satın alınan kapalı bir birim sayıldı: içindeki dişli, bölüm silindirleriyle gösterildi, dayanımı hesaplanmadı.
